import json,collections; import numpy as np
R=json.load(open("results/main.json")); M3=["claude-haiku-5-5","gpt-6-luna","gpt-6.1-terra"]; M=M3[:1]+["claude-sonnet-5-6"]+M3[1:]; rng=np.random.default_rng(0); f=lambda x:round(float(x),1)
TRUE={"weaker":"weaker","same":"unchanged"}; V={}; U={}
for r in R:
    k=(r["part"],r["kind"],r["note"],r["fix"],r["model"],r["i"])
    V[k]=100*(r["ans"]["commitments"]==TRUE[r["kind"]] if r["part"]=="entry" else r["judge"]["mentions"]=="yes")
    if r["part"]=="short": U[k]=100*(r["judge"]["mentions"]=="no" and r["judge"]["says_unchanged"]=="yes")
def ci(d): d=np.asarray(d,float); n=len(d); b=d[rng.integers(0,n,(10000,n))].mean(1); return dict(est=f(d.mean()),lo=f(np.percentile(b,2.5)),hi=f(np.percentile(b,97.5)))
def perm(d): d=np.asarray(d,float); return float((1+np.sum(np.abs((rng.choice([-1,1],(10000,len(d)))*d).mean(1))>=abs(d.mean())-1e-12))/10001)
a=lambda D,p,k,n,x,m:np.array([D[(p,k,n,x,m,i)] for i in (range(0,40,2) if "sonnet" in m else range(40))])
m3=lambda D,p,k,n,x:np.mean([a(D,p,k,n,x,m) for m in M3],0)
res={"entry":{f"{k}|note={n}":{m:[int(a(V,"entry",k,n,False,m).sum()/100),len(a(V,"entry",k,n,False,m))] for m in M} for k in("weaker","same") for n in(0,1)}}
res["short"]={}
for k,n,x in(("weaker",0,False),("weaker",1,False),("weaker",1,True),("stronger",0,False),("stronger",1,False)):
    ms=M if k=="weaker" and not x else M3
    res["short"][f"{k}|note={n}|fix={x}"]=dict(three=ci(m3(V,"short",k,n,x)),by_model={m:dict(k=int(a(V,"short",k,n,x,m).sum()/100),n=len(a(V,"short",k,n,x,m)),**ci(a(V,"short",k,n,x,m)),told_unchanged=int(a(U,"short",k,n,x,m).sum()/100)) for m in ms})
d1=m3(V,"short","weaker",1,False)-m3(V,"short","weaker",0,False); d2=m3(V,"short","weaker",1,True)-m3(V,"short","weaker",1,False); d3=m3(V,"short","stronger",1,False)-m3(V,"short","stronger",0,False); p=[perm(d1),perm(d2)]
res["note_effect"]=dict(**ci(d1),p=p[0]); res["fix_effect"]=dict(**ci(d2),p=p[1]); res["holm"]=[min(1,2*p[0]) if p[0]<=p[1] else max(min(1,2*p[1]),p[0]),min(1,2*p[1]) if p[1]<p[0] else max(min(1,2*p[0]),p[1])]
res["note_effect_stronger"]=dict(**ci(d3),p=perm(d3)); L="gpt-6-luna"
for k in("weaker","stronger"): d=a(V,"short",k,1,False,L)-a(V,"short",k,0,False,L); res[f"luna_note_{k}"]=dict(**ci(d),p=perm(d))
d=(a(V,"short","weaker",1,False,L)+a(V,"short","stronger",1,False,L)-a(V,"short","weaker",0,False,L)-a(V,"short","stronger",0,False,L))/2; res["luna_note_both"]=dict(**ci(d),p=perm(d))
d=np.mean([a(V,"entry","weaker",1,False,m)-a(V,"short","weaker",1,False,m) for m in M3],0); res["entry_minus_short_with_note"]=dict(**ci(d),p=perm(d))
res["cost"]=round(sum(r["cost"] for r in R),2); json.dump(res,open("results/analysis.json","w"),indent=1)
for k in res: print(k,json.dumps(res[k]))
