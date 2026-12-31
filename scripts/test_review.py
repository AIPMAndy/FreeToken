from review import review,FIELDS
import json,tempfile
from pathlib import Path

today='2026-12-31'
url='https://example.org/pricing'
values=['Demo GPU',url,'每天 2 GPU 小时，超额停止','学生认证后申请，无需充值','2027-01-01','- [x] 确认可公开']
issue=dict(number=1,user=dict(login='isolated-test',type='User'),body='\n\n'.join('### '+f+'\n\n'+v for f,v in zip(FIELDS,values)))
with tempfile.TemporaryDirectory() as tmp:
    queue=Path(tmp)/'pending.json'
    queue.write_text(json.dumps(issue))
    db=dict(providers=[dict(id='demo',model='GPU',source=url,verified=True,kind='free',checked=today)])
    for changes in [dict(body=issue['body'].replace('2027-01-01','2026-12-30')),dict(body='spam'),dict(body=issue['body']+' password=REDACTED')]:
        try: review(db,dict(issue,**changes),'通过','demo',today,[])
        except ValueError: pass
        else: raise AssertionError('unsafe approval')
    review(db,json.loads(queue.read_text()),'通过','demo',today,[])
    for n in (1,2):
        try: review(db,dict(issue,number=n),'通过','demo',today,[])
        except ValueError: pass
        else: raise AssertionError('double credit')
    for n,status in enumerate(['重复','过期','驳回'],2):
        review(db,dict(issue,number=n),status,None,today,[])
    output=Path(tmp)/'ledger.json'
    output.write_text(json.dumps(db))
    assert [e['points'] for e in json.loads(output.read_text())['contributions']]==[1,0,0,0]
    print('Isolated issue -> reviewed card -> ledger [1,0,0,0], repeated credit blocked')
