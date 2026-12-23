"""Refresh bilingual learning shortcuts on the maintained static pages.
Run from this repo using python scripts/learning_links.py [--check].
"""
from pathlib import Path
import re
import sys
from collections import Counter

root = Path(__file__).resolve().parents[1] / 'public'
check = '--check' in sys.argv
totals = Counter()
standalone = []
expected = {'math-studio/', 'math-labs/inquiry/', 'records/', 'zh/records/', 'teacher/', 'zh/teacher/'}

for f in root.rglob('index.html'):
    path = f.relative_to(root).as_posix()[:-10]
    raw = f.read_bytes()
    if b'<nav class="kc-nav"' not in raw:
        standalone.append(path)
        continue
    zh = path.startswith('zh/')
    locale = 'zh/' if zh else ''
    def T(en, cn):
        return cn if zh else en
    base = '/senior-math/' + locale
    learning = base + 'teaching/senior-math/my-learning/'
    records = base + 'records/'
    old = raw.decode('utf8')
    s = old
    nav = re.search(r'<nav class="kc-nav"[^>]*>.*?</nav>', s, re.S)[0]
    if 'data-retry-shortcut' not in nav:
        link = '<a href="' + records + '">' + T('Learning records', '學習紀錄') + '</a>'
        assert nav.count(link) == 1, f
        new = ('<a href="' + learning + '#retry" data-retry-shortcut>' + T('Retry mistakes', '重做錯題') +
               '</a><a href="' + records + '">' + T('Backup &amp; restore', '備份與還原') + '</a>')
        s = s.replace(nav, nav.replace(link, new), 1)
    if path == locale:
        for url, name, detail in [
            (learning, T('Resume learning and retry mistakes', '繼續學習與重做錯題'),
             T('Revisit missed questions, check corrections or resume your last task.', '重做錯題、查看訂正，或者接續上次練習。')),
            (records, T('Backup and restore', '備份與還原'),
             T('Save a copy of your senior maths records or review a backup before importing it.', '下載高中數學紀錄，或在匯入備份前先預覽內容。'))]:
            target = learning + '#retry' if url == learning else records
            pat = r'(<a class="kc-entry" href=")' + re.escape(url) + r'(?:#retry)?("><div><strong>).*?</strong><span>.*?</span>'
            s, n = re.subn(pat, lambda m: m[1]+target+m[2]+name+'</strong><span>'+detail+'</span>', s)
            assert n == 1, f
    if path == locale + 'teaching/senior-math/my-learning/':
        if 'retry-anchor.js' not in s:
            s = s.replace('</head>', '<script defer src="/senior-math/directory/retry-anchor.js"></script></head>',1)
        if 'id="retry"' not in s:
            s, n = re.subn(r'<section class="senior-card">(<h2>[^<]+</h2><ul data-learning-list="wrong"></ul>)</section>',
                lambda m: '<section class="senior-card" id="retry" style="scroll-margin-top:var(--reader-header-offset,7rem)">'+m[1]+
                '<p><a href="'+base+'teaching/senior-math/">'+T('Choose a chapter to practise', '選擇章節開始練習')+' →</a></p></section>',s)
            assert n == 1, f
    assert s.count('data-retry-shortcut') == 1 and learning+'#retry' in s, f
    if old != s:
        if check:
            raise AssertionError(f'Outdated navigation: {f}')
        assert raw == f.read_bytes(), f'Concurrent edit at {f}'
        f.write_bytes(s.encode('utf8'))
        totals['updated'] += 1
    totals[locale or 'en/'] += 1

assert set(standalone) == expected, standalone
assert totals['en/'] == totals['zh/'] and totals['en/'] >= 2106, totals
print(dict(totals), sorted(standalone))
