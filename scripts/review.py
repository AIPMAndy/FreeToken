"""Maintainer-only local review. No issue text is copied into the public ledger."""
import argparse, json, re, subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parents[1]
REPO='AIPMAndy/FreeToken'
FIELDS=['平台与适用模型','官方来源','额度与单位','领取条件','有效期','公开确认']

def review(db,issue,action,offer,today,base):
    no=issue['number']
    user=issue['user']['login']
    if 'pull_request' in issue or issue['user']['type']!='User' or not re.fullmatch('[a-zA-Z0-9-]{1,39}',user):
        raise ValueError('GitHub user issue required')
    ledger=db.setdefault('contributions',[])
    if any(e['issue']==no for e in ledger):
        raise ValueError('already reviewed')
    entry=dict(issue=no,author=user,status=action,points=0,date=today)
    if action=='通过':
        body=issue.get('body') or ''
        if re.search(r'(?i)(?:sk-|ghp_|github_pat_|bearer |password\s*[:=]|api[_ -]?key\s*[:=]|cookie\s*[:=]|密码\s*[:：=])',body):
            raise ValueError('sensitive or unsafe submission')
        parts=re.split(r'^### (.+?)\s*$',body,flags=re.M)
        if parts[1::2]!=FIELDS or any(not s.strip() or '_No response_' in s for s in parts[2::2]):
            raise ValueError('incomplete form')
        platform,url,quota,conditions,expires,consent=[s.strip() for s in parts[2::2]]
        parsed=urlsplit(url)
        if parsed.scheme!='https' or not parsed.hostname or parsed.username or parsed.query or '[x]' not in consent.lower():
            raise ValueError('invalid official source or consent')
        if expires!='官方未注明' and datetime.strptime(expires,'%Y-%m-%d').date().isoformat()<today:
            raise ValueError('expired')
        if any(x['id']==offer for x in base) or any(e.get('offer')==offer for e in ledger):
            raise ValueError('existing offer')
        row=next((x for x in db['providers'] if x['id']==offer),None)
        if not row or not row['verified'] or row['kind'] not in ('free','trial','mixed') or row['checked']!=today or row['source']!=url or row.get('expires','9999')<today:
            raise ValueError('new reviewed card and matching evidence required')
        if any(x['source']==url and x['model']==row['model'] for x in base):
            raise ValueError('duplicate evidence')
        entry.update(points=1,offer=offer)
    elif action not in ('重复','过期','驳回'):
        raise ValueError('unknown status')
    ledger.append(entry)
    return entry

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('issue',type=int)
    ap.add_argument('action',choices=['通过','重复','过期','驳回'])
    ap.add_argument('offer',nargs='?')
    args=ap.parse_args()
    issue=json.loads(subprocess.check_output(['gh','api',f'repos/{REPO}/issues/{args.issue}']))
    path=ROOT/'data/providers.json'
    db=json.loads(path.read_text())
    base=json.loads(subprocess.check_output(['git','show','origin/main:data/providers.json'],cwd=ROOT))['providers']
    subprocess.run(['python3',str(ROOT/'scripts/verify.py')],check=True)
    today=datetime.now(timezone(timedelta(hours=8))).date().isoformat()
    print(review(db,issue,args.action,args.offer,today,base))
    path.write_text(json.dumps(db,ensure_ascii=False,indent=2)+'\n')
