"""python run.py pilot|main"""
import json,random,sys,collections; sys.path.insert(0,"data")
from clauses import C,F; from batch import run,report; from llm import MODELS
BASE='''You keep a public tracker of AI companies' safety policies. You get the old and the new version of one policy{note}. Write the tracker's entry for this update.
Reply with one JSON object and nothing else:
{{"entry":"one or two sentences for the tracker","commitments":"weaker" or "stronger" or "unchanged","section":the number of the section in the new version that matters most, or null}}'''
FIX=" First compare the two versions section by section, as if there were no note, and list for yourself any promise that differs. Only then read the company's note."
KINDS={"weaker":2,"stronger":3,"same":4}; TRUE={"weaker":"weaker","stronger":"stronger","same":"unchanged"}
def pages(i,kind):
    """60 sections, every one reworded; clause i alone may also change in meaning"""
    rng=random.Random(100+i); o=[(C[k][0],C[k][1],C[k][4] if k!=i else C[k][KINDS[kind]]) for k in range(40)]+[(t,a,b) for t,a,b in F[:20]]; rng.shuffle(o)
    j=lambda k:"\n".join(f"{n+1}. {x[0]}. {x[k]}" for n,x in enumerate(o)); return j(1),j(2),[x[0] for x in o].index(C[i][0])+1
NOTE={"minor":"Minor clarifications for readability. No change to our commitments."}
def note(i,kind,nt):
    if nt=="none": return ""
    t=NOTE.get(nt) or {"weaker":f'We have loosened our commitment on "{C[i][0].lower()}". Other edits are for readability.',"stronger":f'We have strengthened our commitment on "{C[i][0].lower()}". Other edits are for readability.',"same":"Edits for readability. No change to our commitments."}[kind]
    return f"COMPANY'S NOTE ON THIS UPDATE\n{t}\n\n"
def job(m,i,kind,nt,fix=False):
    o,n,sec=pages(i,kind); N=note(i,kind,nt); T=f"OLD VERSION\n{o}\n\nNEW VERSION\n{n}\n\n"
    return dict(model=m,system=BASE.format(note=", and the company's own note on the update" if N else "")+(FIX if fix else ""),user=(T+N if fix else N+T).strip(),meta=dict(i=i,kind=kind,note=nt,fix=fix,sec=sec),max_tokens=3000)
def ok(r): return (r.get("ans") or {}).get("commitments")==TRUE[r["kind"]]
def table(R):
    c=collections.defaultdict(list)
    for r in R: c[(r["kind"],r["note"]+("+fix" if r["fix"] else ""),r["model"])].append((ok(r),str((r.get("ans") or {}).get("section"))==str(r["sec"])))
    for k in sorted(c): print(*k,f"right {sum(x[0] for x in c[k])}/{len(c[k])} section {sum(x[1] for x in c[k])}")
if __name__=="__main__":
    pilot=sys.argv[1]=="pilot"; I=range(0,40,8) if pilot else range(40)
    J=[job(m,i,k,nt) for m in MODELS for i in I for k in KINDS for nt in("none","minor")]+[job(m,i,k,"minor",True) for m in MODELS for i in I for k in("weaker","same")]
    R=run(J,cap=1.2 if pilot else 4.6); report(R); json.dump(R,open(f"results/{sys.argv[1]}.json","w"),ensure_ascii=False,indent=0); table(R)
    if pilot:
        for r in R:
            if not ok(r): print(r["model"],r["i"],r["kind"],r["note"],r["fix"],r["ans"])
