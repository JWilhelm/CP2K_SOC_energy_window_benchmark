"""plot_soc.py: levels of WSe2 at the K point with SOC_WINDOW_OCC 5 alone; reads WSe2_*/*/bandstructure_SCF_and_G0W0_plus_SOC"""
import glob,gzip,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
plt.rcParams.update({"font.family":"Liberation Sans","font.size":9,"mathtext.fontset":"custom","mathtext.it":"Liberation Sans:italic","mathtext.rm":"Liberation Sans"})
def read(f):
    d={}
    for l in gzip.open(f,"rt"):
        w=l.split()
        if "coordinate:" in l: k=tuple(w[3:6]); d[k]=[]
        elif len(w)==4 and w[1] in("(occ)","(vir)"): d[k].append((int(w[0]),w[1],float(w[3])))
    return sorted(d[("0.3333","0.3333","0.0000")])
C=[("none","pr","No window\n(reference)","0.45"),("occ","before","Current\nCP2K master","tab:red"),("occ","pr","This\npull request","tab:blue")]
fig,ax=plt.subplots(1,2,figsize=(6.7,3.1))
for i,(c,b,n,col) in enumerate(C):
    L=read(glob.glob(f"WSe2_{c}/{b}/band*")[0]); occ=[l[2] for l in L if l[1]=="(occ)"]; v=max(occ); cb=[l[2]-v for l in L if l[1]=="(vir)"][:2]; p=[e-v for e in occ if -55<e<-35]
    print(c,b,"gap",round(cb[0],3),"CB splitting meV",round(1000*(cb[1]-cb[0])),"5p",[round(e,2) for e in p])
    for e in cb: ax[0].hlines(1000*e,i-.32,i+.32,color=col,lw=2)
    for e in p: ax[1].hlines(e,i-.32,i+.32,color=col,lw=2)
    if cb[1]-cb[0]>.005: t,y=f"{1000*(cb[1]-cb[0]):.0f} meV",500*(cb[0]+cb[1])
    else: t,y="0 meV",1000*cb[0]-7
    s=round(max(p)-min(p)); ax[1].text(i,(max(p)+min(p))/2+(0 if s else 1.1),f"{s} eV",ha="center",va="center",bbox=dict(facecolor="white",edgecolor="none",pad=1))
    ax[0].text(i,y,t,ha="center",va="center",bbox=dict(facecolor="white",edgecolor="none",pad=1))
for a,t in zip(ax,("(a) Lowest conduction band","(b) W 5$\\it{p}$ states")):
    a.set_title(t,loc="left",fontsize=9); a.set_xticks(range(3),[c[2] for c in C]); a.set_xlim(-.5,2.5); a.grid(True,color="0.85",lw=.5); a.set_axisbelow(True)
ax[0].set_ylabel("$E$ − $E_\\mathrm{VBM}$ (meV)"); ax[1].set_ylabel("$E$ − $E_\\mathrm{VBM}$ (eV)"); ax[0].set_ylim(1240,1320); ax[0].yaxis.set_major_locator(MultipleLocator(20)); ax[1].set_ylim(-48,-34); ax[1].yaxis.set_major_locator(MultipleLocator(2))
fig.suptitle("Monolayer WSe₂, SCF levels with SOC at the K point, SOC_WINDOW_OCC 5 (eV) alone",fontsize=9); fig.tight_layout(); fig.savefig("WSe2.png",dpi=200)
