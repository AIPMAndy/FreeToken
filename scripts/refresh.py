"""Read public evidence only. Never promote discovered models or advance checked."""
import json, re, subprocess, sys, tempfile, os
from datetime import datetime, timezone, timedelta
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
MODELS = 'https://openrouter.ai/api/v1/models'

def fetch(url):
    return subprocess.check_output(['curl','--proto','=https','--proto-redir','=https','--max-time','25','--max-filesize','12000000','--retry','1','-fsSL',url],timeout=58).decode()

def models(raw):
    ids = sorted({m['id'] for m in json.loads(raw)['data']
                  if re.fullmatch(r'[a-zA-Z0-9._/-]+:free',m['id'])
                  and all(float(m['pricing'][k]) == 0 for k in ('prompt','completion'))})
    if not ids:
        raise ValueError('no candidates')
    return ids

def policy(terms,banner):
    def end(s):
        text = re.sub(r'\s+', '', re.sub('<[^>]+>', '', s))
        dates = set(re.findall(r'(20\d\d)年(\d+)月(\d+)日23:59',text))
        if len(dates)!=1:
            raise ValueError('ambiguous deadline')
        return datetime(*map(int,dates.pop())).date().isoformat()
    final = end(terms)
    old = end(banner)
    return dict(terms=final,banner=old,conflict=old!=final)

def run(rows,prev,now,get=fetch):
    q = next(x for x in rows if x['id']=='qiniu-conatus')
    out = dict(prev,run=now,errors=[],sources=[MODELS,q['source'],q['portal']])
    changes = {}
    for key,read in [('candidates',lambda: models(get(MODELS))),
                     ('qiniu',lambda: policy(get(q['source']),get(q['portal']))),
                     ('expired',lambda: sorted(x['id'] for x in rows if x.get('expires','9999')<now[:10]))]:
        try:
            value = read()
        except Exception as e:
            out['errors'].append(key+': '+type(e).__name__)
            continue
        out[key] = value
        out[key+'At'] = now
        before = prev.get(key)
        if before != value:
            changes[key] = dict(added=sorted(set(value)-set(before or [])),removed=sorted(set(before or [])-set(value))) if isinstance(value,list) else dict(before=before,after=value)
    out['reviewRequired'] = out.get('qiniu',{}).get('terms') != q['expires']
    out['history'] = ([dict(at=now,changes=changes,errors=out['errors'])]+prev.get('history',[]))[:60]
    return out

if __name__=='__main__':
    dst = Path(sys.argv[1]) if len(sys.argv)>1 else BASE/'data/updates.json'
    rows = json.loads((BASE/'data/providers.json').read_text())['providers']
    now = datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')
    result = run(rows,json.loads(dst.read_text()) if dst.exists() else {},now)
    with tempfile.NamedTemporaryFile(mode='w',dir=dst.parent,delete=False) as f:
        json.dump(result,f,ensure_ascii=False,indent=2)
    os.chmod(f.name,0o644)
    os.replace(f.name,dst)
    print(now,len(result.get('candidates',[])),result.get('qiniu'),result['errors'])
    sys.exit(bool(result['errors']))
