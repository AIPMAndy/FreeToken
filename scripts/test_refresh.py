import json
from refresh import run, MODELS
rows=[dict(id='qiniu-conatus',expires='2027-01-31',source='terms',portal='banner')]
def sample(id):
    return dict(id=id,pricing=dict(prompt='0',completion='0'))
data={'terms':'2027 年 1 月 31 日 23:59','banner':'2026 年 12 月 31 日 23:59',MODELS:json.dumps(dict(data=[sample('org/model:free')]*2))}
first=run(rows,{},'2027-01-01',data.__getitem__)
assert first['qiniu']['conflict'] and not first['expired'] and not first['reviewRequired']
assert first['candidates']==['org/model:free']
data[MODELS]=json.dumps(dict(data=[sample('org/new:free')]))
second=run(rows,first,'2027-02-01',data.__getitem__)
assert second['expired']==['qiniu-conatus']
assert second['history'][0]['changes']['candidates']==dict(added=['org/new:free'],removed=['org/model:free'])
failed=run(rows,second,'2027-02-02',{}.__getitem__)
assert len(failed['errors'])==2 and failed['candidates']==second['candidates'] and failed['qiniuAt']==second['qiniuAt']
data['terms']='2027 年 2 月 28 日 23:59'
assert run(rows,second,'2027-02-03',data.__getitem__)['reviewRequired']
print('PASS dedup, discovery, expiry, conflict, changed terms and outage')
