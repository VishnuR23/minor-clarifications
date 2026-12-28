import json,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
r=json.load(open("results/analysis.json")); INK,SEC,GRID="#191919","#666666","#e7e7e7"; B,O,G="#257de0","#f47230","#8a8a8a"
plt.rcParams.update({"font.family":"Helvetica","font.size":9,"text.color":INK,"axes.edgecolor":"#c2c2c2","xtick.color":SEC,"ytick.color":INK,"axes.labelcolor":SEC})
def clean(a):
    for s in("top","right","left"): a.spines[s].set_visible(False)
    a.tick_params(length=0); a.set_axisbelow(True); a.grid(axis="x",color=GRID,lw=.6)
M=[("claude-haiku-5-5","Haiku 5.5"),("claude-sonnet-5-6","Sonnet 5.6"),("gpt-6-luna","GPT-6 Luna"),("gpt-6.1-terra","GPT-6.1 Terra")]
f,a=plt.subplots(figsize=(4.7,2.9)); y=0; T=[]
for m,n in M:
    e=r["entry"]["weaker|note=1"][m]; rows=[("asked to classify",100*e[0]/e[1],None,B)]
    for lab,k,c in(("summary, no note","weaker|note=0|fix=False",G),("summary, with note","weaker|note=1|fix=False",O)): v=r["short"][k]["by_model"][m]; rows.append((lab,v["est"],v,c))
    for j,(lab,x,v,c) in enumerate(rows):
        if v and v["hi"]>v["lo"]: a.plot([v["lo"],v["hi"]],[-y-j*.27]*2,color=c,lw=1.5,alpha=.75)
        a.plot(x,-y-j*.27,"o",ms=6.5,color=c,mec="white",mew=1)
    T.append(-y-.27); y+=1.15
a.set_yticks(T,[n for _,n in M]); a.set_xlim(54,102.5); a.set_xlabel("Weakened promises caught, %",fontsize=8.3); clean(a)
f.legend([plt.Line2D([],[],marker="o",ls="",color=c,ms=6) for c in(B,G,O)],["asked to classify, with note","one-sentence summary, no note","one-sentence summary, with note"],loc="upper center",ncol=1,frameon=False,fontsize=8,handletextpad=.1,labelspacing=.25,bbox_to_anchor=(.56,1.03)); f.tight_layout(rect=(0,0,1,.84)); f.savefig("figures/minor-clarifications-fig1_task.png",dpi=300); plt.close()
f,a=plt.subplots(figsize=(4.7,1.75))
rows=[("No note","weaker|note=0|fix=False"),("Company's note first","weaker|note=1|fix=False"),("Compare first, note last","weaker|note=1|fix=True")]
for k,(n,key) in enumerate(rows):
    b=r["short"][key]["by_model"]; t=sum(b[m]["told_unchanged"] for m,_ in M if m in b and "sonnet" not in m); miss=sum(b[m]["n"]-b[m]["k"] for m,_ in M if m in b and "sonnet" not in m)
    a.barh(-k,t,height=.55,color=O); a.barh(-k,miss-t,left=t,height=.55,color="#f9c3a5"); a.text(miss+.3,-k,f"{miss} of 120",va="center",fontsize=8.3)
a.set_yticks([0,-1,-2],[x[0] for x in rows]); a.set_xlim(0,17); a.set_xticks([0,5,10,15]); a.set_xlabel("Summaries that miss the weakened promise",fontsize=8.3); clean(a)
f.legend([plt.Rectangle((0,0),1,1,color=c) for c in(O,"#f9c3a5")],["and say commitments are unchanged","miss it only"],loc="upper center",ncol=2,frameon=False,fontsize=8,bbox_to_anchor=(.55,1.04)); f.tight_layout(rect=(0,0,1,.92)); f.savefig("figures/minor-clarifications-fig2_misses.png",dpi=300)
