"""Senior lessons, reviews and independent skill workshops."""
from compile import bilingual as b, exercise, formula, lines, pair as t, question, records, slide, value
from pathlib import Path
import re

TOTALS = (129,1761)
LEVELS = {'foundation':'foundation','standard':'standard','transfer':'extension'}
LABEL = {'foundation':t('基礎','Foundation'),'standard':t('鞏固','Practice'),'extension':t('遷移','Transfer'),
         'example':t('例題','Example'),'diagnostic':t('診斷','Diagnose')}


def load_data():
    source = 'teaching/senior-math/'
    for kind in ['lesson','skill']:
        yield from ((kind,p,path) for p,path,_,_ in records(source+kind+'s','data-jae-data'))


def bank_for(item,p):
    bank = []
    for i,q in enumerate(p['questions']+p.get('diagnostics',[]),1):
        role = 'diagnostic' if q in p.get('diagnostics',[]) else q['kind']
        result = question(item,q,i,role,LEVELS[q['level']])
        if role=='diagnostic':
            if not result['answer']['en'].startswith(q['answer']+':'):
                result['answer'] = lines(q['answer']+'.',result['answer'],sep=' ')
            misconceptions=[lines(x['id'],x['misconception'],sep=' · ') for x in q['choices'] if x.get('misconception')]
            if misconceptions:
                result['misconceptions'] = misconceptions
        bank.append(result)
    return bank


def read_cases():
    cases={}
    for line in Path(__file__).with_name('comparisons.tsv').read_text(encoding='utf8').splitlines():
        if not line or line.startswith('#'):
            continue
        code,z1,e1,z2,e2,z3,e3,z4,e4,key,z5,e5=line.split('\t')
        assert code not in cases
        cases[code]=t(z1,e1),t(z2,e2),t(z3,e3),t(z4,e4),1-int(key),t(z5,e5)
    assert len(cases)==TOTALS[0]
    return cases


CASES=read_cases()


def model(p):
    code = p['id']
    if code in ('quadratics-inequalities','c1-2-3','quadratics-roots','review-c1-2'):
        yield slide(t('兩根足夠嗎？','Do two roots suffice?'),
                    t('固定兩個相異實根，讓 a 由正轉負。哪一段在橫軸上方？','Keep two distinct roots fixed. Change a from positive to negative. Where is the graph above the axis?'),
                    t('兩根之間，兩因式異號。兩根以外，兩因式同號。','The two factors have opposite signs between the roots and like signs outside.'),
                    t('乘上負數後，正負區間對調。a = 0 時恆為零。','A negative multiplier swaps the signs. At a = 0 the product vanishes everywhere.'),
                    notes=t('先畫符號表，再用圖像檢查。標出嚴格不等式排除的兩個端點。',
                            'Construct a sign chart and check it against the graph. Mark both excluded endpoints for a strict inequality.'),
                    interaction='roots')
        yield slide(t('兩根重合','When roots coincide'),
                    t('比較 $(x-1)^2\\ge 0$ 與 $(x-1)^2>0$。','Compare $(x-1)^2\\ge 0$ and $(x-1)^2>0$.'),
                    t('平方恆非負，第一式在整條實數線成立。','A square is nonnegative everywhere, so the first set is the real line.'),
                    t('第二式只排除 1。圖像在該點接觸橫軸，兩側不變號。','The second excludes only 1. The graph touches the axis without crossing.'),
                    notes=t('變式：平方項前加負號。兩式依次只剩 1 及無解。','Negate the square. The first set becomes a singleton and the second is empty.'))
    elif code in ('quadratics-intervals','quadratics-vertex'):
        yield slide(t('頂點在哪裏？','Locate the vertex'),
                    t('移動 h。圖像的最低點一定在區間 [−1,1] 內嗎？','Vary h. Must the lowest point lie in [−1,1]?'),
                    t('頂點是 (h,−1)。只有 h 在區間內才可取到 −1。','The vertex is (h,−1). The interval allows −1 only if it contains h.'),
                    t('否則選距 h 最近的端點。','Otherwise choose the endpoint nearest to h.'),
                    notes=t('把區間改為開區間，問最小值是否仍可取得。','Open the interval. Can the lower bound still be attained?'),
                    interaction='graph')


    elif code in ('c1-5-4','c1-5-6','trig-transformations','trig-equations'):
        yield slide(t('每隔多久重複？','How often does it repeat?'),
                    t('先固定 b = 1，改變振幅。再把 b 改為 2。對比相鄰兩個最高點的橫距。',
                      'With b = 1 vary the amplitude. Then set b = 2. Compare the spacing of consecutive peaks.'),
                    t('振幅非零時，橫距由 2π 減至 π。','With nonzero amplitude, the spacing falls from 2π to π.'),
                    notes=t('比較振幅為零時為何不能用最高點間距。','Ask why measuring between peaks fails at zero amplitude.'),interaction='trig')
    elif code in ('c2-10-3','probability-models','review-c2-10'):
        yield slide(t('兩批樣本','Two samples'),t('固定成功概率。先試 10 次，再增加 100 次。相對頻率一定更近理論值嗎？','Fix the success probability. Try 10 trials and add 100. Must the relative frequency get closer?'),
                    t('有限樣本仍會有波動，個別一步沒有保證。','Finite samples fluctuate. No single update guarantees improvement.'),
                    notes=t('使用示範中的實際頻數，分開記錄次數和比例。','Record the actual counts and proportions separately.'),interaction='probability')
    elif code in ('c2-9-2','review-c2-9','probability-moments'):
        yield slide(t('改動一筆數據','Change one observation'),t('只把最大值再調高，平均數、中位數和方差會怎樣改變？','Raise only the largest observation. How do mean, median and variance change?'),
                    t('平均數和方差增加，中間兩項不變。','The mean and variance rise. The middle two values stay the same.'),
                    notes=t('先記原始數值，再比較前後差距。','Record the starting values before comparing the changes.'),interaction='stats')
    elif code in ('c1-3-2','s2-5-3','review-s2-5','calculus-extrema','calculus-inflection','calculus-rules','calculus-tangent',
                  'c1-4-2','c1-4-4','sup-inverse-functions','sup-integrals','sup-absolute-inequalities'):
        expr,param={
            'c1-3-2':('x^2',-1),'s2-5-3':('x^2-4*x+1',2),'review-s2-5':('x^3',0),
            'calculus-extrema':('x^3-3*x',-1),'calculus-inflection':('x^4',0),
            'calculus-rules':('(x+1)^2',-1),'calculus-tangent':('x^2',2),'c1-4-2':('2^x',0),
            'c1-4-4':('ln(x)/ln(0.5)',1),'sup-inverse-functions':('x^2',1),'sup-integrals':('x',0),
            'sup-absolute-inequalities':('abs(x-2)',2)
        }[code]
        yield slide(t('同一高度','Same height'),t('選取一點。附近是否還有另一個輸入，給出同一個函數值？','Choose a point. Is there another nearby input with the same function value?'),
                    t('沿水平方向檢查其他交點，再以代數核對。','Look along the horizontal line for other intersections. Verify algebraically.'),
                    notes=t('比較局部與整個定義域。有限視窗不足以證明單調性。','Compare local and global behaviour. A finite plot alone cannot prove monotonicity.'),
                    interaction=dict(type='graph',expr=expr,params=[],probe=True,x=param))


def deck(p,bank):
    teacher = p['teacher']
    default = teacher['anticipated'][0]
    skill = 'diagnostics' in p
    yield slide(p['title'],p['objectives'][0],*p['objectives'][1:],notes=lines(*teacher['board'][:3]))
    for q in bank:
        if q['role']=='diagnostic':
            yield exercise(q,LABEL[q['role']],lines(*q.get('misconceptions',[])) if q.get('misconceptions') else None)
    if skill:
        inquiry = p['inquiry']
        yield slide(t('預測與驗證','Predict and check'),inquiry['prediction'],inquiry['explanation'],notes=lines(*teacher['remediation']))
    for concept in p['concepts']:
        body = concept['body']
        if concept.get('derivation'):
            steps = []
            for item in concept['derivation']:
                if item['body']==body:
                    if item.get('math'):
                        steps.append(formula(item['math']))
                else:
                    steps.append(value(item))
            yield slide(concept['title'],concept['motivation'],body,*steps,notes=lines(*concept['representations']))
            yield slide(t('適用範圍','Conditions'),formula(concept.get('formula')) or body,
                        *concept['conditions'],concept['counterexample'],notes=lines(*teacher['followups'][:2]))
        else:
            yield slide(concept['title'],body,formula(concept.get('formula')),notes=default)
    task,first,second,claim,key,reason=CASES[p['id']]
    yield slide(t('一題兩種思路','Two approaches'),task,first,second,
                notes=lines(t('先遮去兩個解法，聽取學生的第一步，再比較兩個論證的依據。',
                              'Hide both approaches first. Ask for a first step and compare the justification in each approach.'),first,second))
    yield from model(p)
    examples=[q for q in bank if q['role']=='example']
    for q in examples:
        yield exercise(q,LABEL['example'])
    choices=[t('成立','True'),t('不成立','False')]
    feedback=[t('答對了。','Correct.'),t('再檢查條件。','Recheck the conditions.')]
    yield slide(t('改變條件','Change one condition'),lines(task,claim),reason,
                notes=lines(choices[key],reason,*p['misconceptions']),
                interaction=dict(type='quiz',choices=choices,correct=key,
                                 feedback=[lines(feedback[int(i!=key)],reason,sep=' ') for i in (0,1)]))
    practice = [q for q in bank if q['role'] not in ('example','diagnostic')]
    for q in practice[:-1]:
        yield exercise(q,LABEL[q['level']])
    if skill:
        yield slide(t('變式','Change the conditions'),p['inquiry']['transfer'],notes=lines(*teacher['exit']))
    yield exercise(practice[-1],t('離堂題','Exit check'),lines(practice[-1]['hints'][0],*teacher['rubric'][:2]))


def lessons():
    items = list(load_data())
    chapters = {p['id']:p['chapterId'] for kind,p,_ in items if kind=='lesson'}
    def chapter(p):
        return p['chapterId'] if p.get('chapterId') else chapters[p['parentLessonIds'][0]]
    def sort_key(row):
        kind,p,_=row
        return (kind,re.sub(r'\d+',lambda m:m[0].zfill(3),chapter(p)),p['id'].startswith('review'), p['id'])
    for kind,p,path in sorted(items,key=sort_key):
        item = dict(id=p['id'],chapter=chapter(p),kind=kind,title=b(p['title']),path=path,
                    count=len(p['questions'])+len(p.get('diagnostics',[])), summary=b(p['summary']))
        if kind=='skill':
            item['parents']=p['parentLessonIds']
        bank=bank_for(item,p)
        yield dict(item,questions=bank,slides=list(deck(p,bank)))
