"""Picture the stop rests on (step 1): C3 dip-slope basins, chi-z at theta 0.45, A >= 1e4 and A >= 1e5."""
import json
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from common import load, hillshade, block_mean
CELL=10.0; R0,R1,C0,C1=3400,4200,2500,3300; TH=0.45
d=np.load("../out/chi_flow.npz"); f,rec,A=d["f"],d["rec"],d["A"]
e=np.load("../out/chi2_fields.npz"); basin,outs,keep=e["basin"],e["outs"],e["keep"]
z=load()[R0:R1,C0:C1]; h,w=z.shape; zf=z.ravel()
rr,cc=np.divmod(np.arange(h*w),w); dist=np.hypot(rr-rr[rec],cc-cc[rec])*CELL
dip=[int(k) for k in keep if outs[k]%w+C0<2900]          # outlet west of the crest
order=np.argsort(f.ravel(),kind="stable"); outset=set(outs.tolist())
X=np.zeros(h*w)
for i in order:
    if basin[i]>=0 and i not in outset: X[i]=X[rec[i]]+(1.0/A[i])**TH*dist[i]
big=sorted(dip,key=lambda k:-A[outs[k]])[:5]
cm=plt.get_cmap("tab10"); col={k:cm(n%10) for n,k in enumerate(dip)}
fig=plt.figure(figsize=(18,10.5))
gs=fig.add_gridspec(2,6,width_ratios=[2.2,1,1,1,1,1])
ax=fig.add_subplot(gs[:,0])
zz=block_mean(load()[3600:4000,2800:3200],2)
ax.imshow(hillshade(zz,20.0),cmap="gray",extent=[2800,3200,4000,3600],vmin=0,vmax=1)
for k in dip:
    for amin,ms in ((1e4,0.6),(1e5,2.0)):
        m=(basin==k)&(A>=amin)&(rr+R0>=3600)
        ax.plot(cc[m]+C0,rr[m]+R0,"s",ms=ms,color=col[k],ls="none")
    if k in big: ax.text(outs[k]%w+C0-2,min(max(outs[k]//w+R0,3608),3995),f"{k}",color=col[k],fontsize=11,fontweight="bold",ha="right")
ax.set_xlim(2760,3200); ax.set_title("C3, 20 m hillshade (DEM cols/rows), dip-slope streams\nthin = channels A>=1e4 m2, thick = A>=1e5 m2; numbers = 5 largest basins")
stats={}
for j,k in enumerate(big):
    for row,amin in enumerate((1e4,1e5)):
        a=fig.add_subplot(gs[row,j+1]); m=(basin==k)&(A>=amin)
        a.plot(X[m],zf[m],".",ms=2,color=col[k])
        p=np.polyfit(X[m],zf[m],1); xs=np.array([0,X[m].max()]); a.plot(xs,np.polyval(p,xs),"k--",lw=0.8)
        pr=np.polyval(p,X[m]); r2=1-np.sum((zf[m]-pr)**2)/np.sum((zf[m]-zf[m].mean())**2)
        rms=float(np.sqrt(np.mean((zf[m]-pr)**2))); stats[f"{k}_{int(amin)}"]=dict(n=int(m.sum()),r2=round(float(r2),3),rms_m=round(rms,1))
        a.set_title(f"basin {k} ({A[outs[k]]/1e6:.2f} km2)\nA>={amin:.0e} m2, rms off line {rms:.0f} m",fontsize=9)
        a.set_xlabel(f"chi (m), theta {TH}",fontsize=8); a.tick_params(labelsize=7)
        if j==0: a.set_ylabel("elevation (m)")
fig.suptitle("Test 15 step 1: chi-z of C3's dip-slope streams (base level 330 m). Dashed = one straight line per basin. "
             "Top (A>=1e4, includes gully heads): branches split. Bottom (A>=1e5, channels): mostly straight",fontsize=11)
fig.tight_layout(); fig.savefig("../out/chi_step1.png",dpi=85)
json.dump(dict(dip_basins=dip,big=big,stats=stats),open("../out/result_chi_stats.json","w"),indent=1)
print(dip,big); print(stats)
