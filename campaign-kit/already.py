#!/usr/bin/env python3
"""already.py ACC... : is ACC (or a repository alias) already annotated on main, in sandbox or in an open PR?"""
import json,re,subprocess,sys,os,glob
C=os.path.dirname(os.path.abspath(__file__)); R='/home/user/sdrf-annotated-datasets'
def sh(*a): return subprocess.run(a,capture_output=True,text=True,check=True,cwd=R).stdout
sh('git','fetch','-q','origin','main')
paths=sh('git','ls-tree','-r','--name-only','origin/main','--','datasets','sandbox').split()
main={}
for p in paths:
    for a in re.findall(r'(?:PXD|MSV)\d{6,}',p): main.setdefault(a,p)
prs=[];page=1
while True:
    d=json.loads(sh('gh','api',f'repos/bigbio/sdrf-annotated-datasets/pulls?state=open&per_page=100&page={page}'))
    prs+=d; page+=1
    if len(d)<100: break
ours=set()
for l in (open(f'{C}/openprs.tsv') if os.path.exists(f'{C}/openprs.tsv') else []): ours.add(int(l.split('\t')[0]))
pr={}
cache_f=f'{C}/prfiles_cache.json'; cache=json.load(open(cache_f)) if os.path.exists(cache_f) else {}
for p in prs:
    if p['number'] in ours: continue
    if True:
        text=p['title']+' '+p['head']['ref']
        k=f"{p['number']}:{p['head']['sha']}"
        if k not in cache:
            files=[];pg=1
            while True:
                d=json.loads(sh('gh','api',f"repos/bigbio/sdrf-annotated-datasets/pulls/{p['number']}/files?per_page=100&page={pg}"))
                files+=[x['filename'] for x in d]; pg+=1
                if len(d)<100: break
            cache[k]=' '.join(files)
        text+=' '+cache[k]
    for a in re.findall(r'(?:PXD|MSV)\d{6,}',text): pr.setdefault(a,set()).add(p['number'])
json.dump(cache,open(f'{cache_f}.{os.getpid()}','w')); os.replace(f'{cache_f}.{os.getpid()}',cache_f)
alias={}
for f in glob.glob(f'{C}/b4/search_*.json'):
    for x in json.load(open(f))['results']:
        al=set(x.get('all_accessions') or [x['accession']])
        for a in al: alias.setdefault(a,set()).update(al)
# claims in issue 8722: active CLAIMs (24h, minus RELEASE) posted before ours win
import datetime
com=[];pg=1
while True:
    d=json.loads(sh('gh','api',f'repos/bigbio/sdrf-annotated-datasets/issues/8722/comments?per_page=100&page={pg}'))
    com+=d; pg+=1
    if len(d)<100: break
mine={int(x) for x in open(f'{C}/myclaims.txt').read().split()} if os.path.exists(f'{C}/myclaims.txt') else set()
now=datetime.datetime.now(datetime.timezone.utc); claims={}
for c in com:
    fresh=now-datetime.datetime.fromisoformat(c['created_at'].replace('Z','+00:00'))<datetime.timedelta(hours=24)
    for l in c['body'].splitlines():
        w=l.replace(',',' ').split()
        if not w or w[0] not in('CLAIM','RELEASE'): continue
        for a in w[1:]:
            if w[0]=='RELEASE': claims.pop(a,None)
            elif fresh: claims.setdefault(a,c['id'])
claimed={a for a,i in claims.items() if i not in mine}
args=sys.argv[1:]
for a in args:
    hit=[f'{b}: main {main[b]}' if b in main else f'{b}: open PR {sorted(pr[b])}' for b in sorted({a}|alias.get(a,set())) if b in main or b in pr]
    hit+=[f'{b}: claimed by another in issue 8722' for b in sorted({a}|alias.get(a,set())) if b in claimed]
    print(a, 'ALREADY '+'; '.join(hit) if hit else 'free')
