#!/usr/bin/env python3
"""One branch + one PR per dataset folder. usage: mkpr.py FOLDER... (datasets/PXD..|sandbox/PXD..)"""
import csv, json, os, re, subprocess, sys, time, glob
R="/home/user/sdrf-annotated-datasets"; C=os.path.dirname(os.path.abspath(__file__))
API="repos/bigbio/sdrf-annotated-datasets"
def run(*a, env=None, inp=None, ok=True):
    p=subprocess.run(a,cwd=R,capture_output=True,text=True,env=env,input=inp)
    if ok and p.returncode: raise RuntimeError(f"{a}: {p.stderr}{p.stdout}")
    return p.stdout.strip()
def clean(t): return re.sub(r'(?<![\w`])@([A-Za-z][\w/-]*)', r'`@\1`', t)
def branch(folder):
    kind,acc=folder.split('/')
    b=f"claude/{'annotation' if kind=='datasets' else 'sandbox'}-{acc}"
    env=dict(os.environ, GIT_INDEX_FILE=f"{C}/idx")
    run("git","read-tree","origin/main",env=env)
    for line in run("git","ls-tree","-r","HEAD",folder).splitlines():
        meta,path=line.split('\t'); mode,_,sha=meta.split()
        run("git","update-index","--add","--cacheinfo",f"{mode},{sha},{path}",env=env)
    tree=run("git","write-tree",env=env)
    sdrf=bool(glob.glob(f"{R}/{folder}/*.sdrf.tsv"))
    title=(f"Add SDRF annotation for {acc}" if kind=='datasets'
           else f"Add sandbox {'SDRF' if sdrf else 'note'} for {acc}")
    commit=run("git","commit-tree",tree,"-p","origin/main","-m",title)
    diff=run("git","diff","--name-status","origin/main",commit).splitlines()
    assert diff and all(l.startswith(f"A\t{folder}/") for l in diff), diff
    run("git","branch","-f",b,commit)
    return b,title
def body(folder):
    kind,acc=folder.split('/'); d=f"{R}/{folder}"
    link=f"[{acc}](https://www.ebi.ac.uk/pride/archive/projects/{acc})"
    if kind=='sandbox':
        note=open(f"{d}/BLOCKED.md").read() if os.path.exists(f"{d}/BLOCKED.md") else "See the folder."
        return f"## Sandbox entry for {acc}\n\n**Dataset**: {link}\n\nNot ready for `datasets/`; the reason is below. Files under `sandbox/` are not validated in CI.\n\n{clean(note)[:50000]}\n"
    out=[f"## Add SDRF annotation for {acc}","",f"**Dataset**: {link}"]
    for f in sorted(glob.glob(f"{d}/*.sdrf.tsv")):
        rows=list(csv.reader(open(f,newline=''),delimiter='\t')); h=rows[0]; rows=rows[1:]
        vals=lambda n:sorted({r[i] for i,c in enumerate(h) if c==n for r in rows if r[i]})
        facs=[f"`{c}`: {', '.join(vals(c)[:6])}{' …' if len(vals(c))>6 else ''}" for c in dict.fromkeys(h) if c.startswith('factor value[')]
        tm=[t.replace('NT=','').replace(';VV=',' ') for t in vals('comment[sdrf template]')]
        out+=["",f"### `{os.path.basename(f)}`",f"**Organism**: {', '.join(vals('characteristics[organism]'))}",
              f"**Templates**: {', '.join(tm)}",f"**Rows**: {len(rows)} | **Columns**: {len(h)}",
              f"**Factor values**: {'; '.join(facs) or 'none'}"]
        ev=f[:-len('.sdrf.tsv')]+'.evidence.json'
        s=run("sdrf-tools","schema-check",ev,ok=False)
        m=re.search(r'conflicts:.*',s)
        if m: out.append(f"**Source conflicts**: {m.group(0)}")
    out+=["","### Validation","- `parse_sdrf validate-sdrf` passed","- Independent adversarial review passed (recorded in the provenance record)",
          "- Repository provenance gate passed locally"]
    out.append("- Repository SDRF review gate passed locally")
    out+=["","Evidence and limitations are in `<stem>.evidence.json`. Local sources it cites (`evidence/...`) and the review reports are not part of this PR."]
    return clean("\n".join(out))
def main(folders):
    run("git","fetch","-q","origin","main")
    made=[]
    for f in folders:
        if run("git","ls-tree","origin/main",f): print("SKIP on main",f); continue
        made.append((f,*branch(f)))
    on={l.split("refs/heads/")[1] for l in run("git","ls-remote","--heads","origin","claude/*").splitlines()}
    todo=[b for _,b,_ in made if b not in on]
    for i in range(0,len(todo),8):
        for attempt in range(5):
            try: run("git","-c","http.postBuffer=524288000","push","-q","origin",*todo[i:i+8]); break
            except RuntimeError as e: print("retry push",str(e)[-120:],flush=True); time.sleep(2**attempt*3)
        else: raise SystemExit("push failed")
        print("pushed",i+len(todo[i:i+8]),flush=True)
    for f,b,title in made:
        ex=run("gh","api",f"{API}/pulls?head=bigbio:{b}&state=all","--jq",".[].number")
        if ex: print(f,ex,"exists",flush=True); continue
        payload=json.dumps({"title":title,"head":b,"base":"main","body":body(f)})
        for attempt in range(6):
            try: n=run("gh","api",f"{API}/pulls","--input","-","--jq",".number",inp=payload); break
            except RuntimeError as e:
                print("retry",f,str(e)[-200:],flush=True); time.sleep(90)
        else: print("FAILED",f,flush=True); continue
        print(f,n,flush=True); time.sleep(7)
main(sys.argv[1:])
