"""GC12: the energy flux equator, double ITCZ, and remote forcing in a diffusive atmosphere."""
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, os
from scipy.linalg import solve_banded
a=6.371e6; d2r=np.pi/180; BLUE,ORG,GRN,RED,INK="#2a78d6","#eb6834","#1baf7a","#d63c32","#222"
plt.rcParams.update({"axes.spines.top":False,"axes.spines.right":False,"axes.grid":True,"grid.color":"#e3e2df","axes.titleweight":"bold","font.size":9.5,"legend.frameon":False,"figure.facecolor":"#fcfcfb","axes.facecolor":"#fcfcfb"})
PW=2*np.pi*a/1e15                       # W/m along a parallel -> PW at the equator
# --- (1) numbers of Schneider et al. 2014
NEI0=18.; F0=-0.3
d=-F0/PW/(a*NEI0)/d2r; print(f"EFE from F0=-0.3 PW, NEI=18: {d:.1f} deg;  slope {1/PW/(a*NEI0)/d2r:.1f} deg per PW")
for n in (15,18,21):
    print(n,[round(-f/PW/(a*n)/d2r,1) for f in (-.1,-.3,-.5)])
# --- (2) cubic: F(y)=F0+NEI0*y+ (1/6) N2 y^3
def roots(F0pw,n0,n2,lim=20):
    y=np.linspace(-lim,lim,80001)*d2r*a; F=F0pw/PW+n0*y+n2*y**3/6; s=np.where(np.diff(np.sign(F))!=0)[0]
    return [(y[i]/a/d2r, 'div' if F[i+1]>F[i] else 'conv') for i in s]
N2=6*8e-13*1.0
for n0 in (18,5,-10): print("NEI0",n0,[(round(q[0],1),q[1]) for q in roots(-.3 if n0>0 else -.05,n0,N2*20)])
# --- (3) diffusive energy balance on the sphere: d/dx[D(1-x^2)dh/dx] - B h = -forcing, x=sin(lat)
def ebm(D,B,force,n=2000):
    xe=np.linspace(-1,1,n+1); x=.5*(xe[1:]+xe[:-1]); dx=xe[1]-xe[0]; k=D*(1-xe**2)/dx**2
    ab=np.zeros((3,n)); ab[1]=-(k[1:]+k[:-1])-B; ab[0,1:]=k[1:-1]; ab[2,:-1]=k[1:-1]
    f=force(np.arcsin(x)/d2r); h=solve_banded((1,1),ab,-f); F=-D*(1-xe**2)*np.gradient(np.interp(xe,x,h),xe)
    F=np.zeros(n+1); F[1:-1]=-D*(1-xe[1:-1]**2)*(h[1:]-h[:-1])/dx
    bal=np.abs(np.diff(F)/dx+B*h-f).max(); return x,h,xe,F*2*np.pi*a**2/1e15,f,bal
def heat(lat,A=10.):                    # heat the north 40-90, cool the south, zero global mean
    g=np.where(np.abs(lat)>40,np.sign(lat),0.)*A; return g
AREA=2*np.pi*a**2/1e15
for D in (.3,.6,1.2):
    for B in (0.,1.,2.):
        x,h,xe,F,f,bal=ebm(D,B if B>0 else 1e-6,heat); tot=AREA*(1-np.sin(40*d2r))*10
        i=len(xe)//2; print(f"D={D} B={B}: imposed {tot:.2f} PW each cap; across equator {F[i]:+.2f} PW ({abs(F[i])/tot:.0%}); EFE shift {-F[i]/PW/(a*18)/d2r:+.1f} deg; residual {bal:.1e}")
# --- figure
fig,ax=plt.subplots(1,3,figsize=(13.2,4)); lat=np.linspace(-25,25,501); y=lat*d2r*a
A=ax[0]
for F0p,c,l in ((0,INK,"symmetric"),(-.3,BLUE,"south heated less: today"),(-.8,ORG,"north heated more")):
    F=(F0p/PW+18*y-1.0e-13*0*y**3)*PW; A.plot(lat,F,color=c,lw=2.2,label=f"$F_0$ = {F0p:g} PW"); A.plot(-F0p/PW/(a*18)/d2r,0,'o',color=c,ms=7)
A.axhline(0,color=INK,lw=.8); A.set(xlim=(-15,18),ylim=(-1.6,1.6),xlabel="latitude (°)",ylabel="northward energy flux (PW)",title="(a) where the flux changes sign"); A.legend(loc="upper left")
A=ax[1]
for n0,F0p,c in ((18,-.3,BLUE),(-10,-.05,RED)):
    F=(F0p/PW+n0*y+N2*20*y**3/6)*PW; A.plot(lat,F,color=c,lw=2.2,label=f"equatorial input {n0} W m⁻²")
    for r,k in roots(F0p,n0,N2*20): A.plot(r,0,'o',color=c,ms=8,mfc=c if k=='div' else '#fcfcfb',mew=2)
A.axhline(0,color=INK,lw=.8); A.set(xlim=(-15,15),ylim=(-2.2,2.2),xlabel="latitude (°)",title="(b) one rain belt or two"); A.legend(loc="upper left")
A=ax[2]
for B,c in ((1e-6,INK),(1.,BLUE),(2.,GRN)):
    x,h,xe,F,f,_=ebm(.6,B,heat); A.plot(np.arcsin(xe)/d2r,F,color=c,lw=2.2,label=f"feedback {B:.0f} W m⁻² K⁻¹")
A.axvspan(40,90,color=ORG,alpha=.13,lw=0); A.axvspan(-90,-40,color=BLUE,alpha=.13,lw=0); A.text(66,-.86,"+10 W m⁻²",ha="center",color=ORG); A.text(-66,-.86,"−10 W m⁻²",ha="center",color=BLUE)
A.set(xlim=(-90,90),xlabel="latitude (°)",ylim=(-.95,.3),ylabel="change of energy flux (PW)",title="(c) heating far away"); A.legend(loc="upper center",fontsize=8.5)
fig.tight_layout(); fig.savefig("Assets/figures/fig_gc12_itcz.png",dpi=210)
