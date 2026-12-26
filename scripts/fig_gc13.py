"""GC13: threshold for a monsoon circulation, angular-momentum winds, land/ocean lag, MSE of Indian air."""
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
Om,a,d2r=7.292e-5,6.371e6,np.pi/180; BLUE,ORG,GRN,RED,INK="#2a78d6","#eb6834","#1baf7a","#d63c32","#222"
plt.rcParams.update({"axes.spines.top":False,"axes.spines.right":False,"axes.grid":True,"grid.color":"#e3e2df","axes.titleweight":"bold","font.size":9.5,"legend.frameon":False,"figure.facecolor":"#fcfcfb","axes.facecolor":"#fcfcfb"})
lat=np.linspace(-.5,45,9101); ph=lat*d2r; s,c=np.sin(ph),np.cos(ph); cpdT=1004.*100   # surface - tropopause 100 K
def rce(dth,p0,w=15.,th0=350.):
    """theta_e bump dth (K) at p0; upper wind in gradient balance; returns th,u,M/(Om a^2),zeta_abs/2Om"""
    b=np.where(np.abs(lat-p0)<w,np.cos(np.pi/2*(lat-p0)/w)**2,0); th=th0+dth*b; G=-cpdT*np.gradient(np.log(th),ph)
    with np.errstate(all="ignore"): disc=(Om*a*c)**2+G/np.tan(ph)
    u=-Om*a*c+np.sqrt(np.where(disc>0,disc,np.nan)); M=(Om*a*c+u)*c/(Om*a); z=-np.gradient(M,ph)/c/2
    return th,u,M,z
def crit(p0,w=15.):
    lo,hi=0.,40.
    for _ in range(40):
        m=.5*(lo+hi); _,_,_,z=rce(m,p0,w); k=(lat>max(.8,p0-w))&(lat<p0+w); bad=np.isnan(z[k]).any() or z[k].min()<0
        lo,hi=(lo,m) if bad else (m,hi)
    return .5*(lo+hi)
print("critical theta_e bump (K), width 15:",{p:round(crit(p),2) for p in (16,20,25,30)}, " width 10 at 20:",round(crit(20,10),2)," at 25:",round(crit(25,10),2))
def uam(p,p0): return Om*a*(np.cos(p0*d2r)**2-np.cos(p*d2r)**2)/np.cos(p*d2r)
print("AM-conserving wind:",{p0:(round(uam(0,p0)),round(uam(-p0,p0)),round(uam(-20,p0)),round(uam(-30,p0))) for p0 in (0,7,10,15,20,25)},"(eq, mirror lat, 20S, 30S)")
yr=365.25*86400; w=2*np.pi/yr
def lag(H,B): C=4.19e6*H if H>0 else 0; x=w*(C+1.0e7)/B; return np.degrees(np.arctan(x))/360*365.25,1/np.hypot(1,x)
for B in (10,20): print("B",B,{H:(round(lag(H,B)[0]),round(lag(H,B)[1],2)) for H in (0.5,10,50)})
cp,L,g=1004.,2.5e6,9.81
def es(T): return 611.2*np.exp(17.67*T/(T+243.5))
def air(T,rh,p=1e5): e=rh*es(T); q=.622*e/(p-.378*e); return q*1e3,(cp*(T+273.15)+L*q)/1e3
for n,T,rh in (("desert heat, May",42,.12),("before onset, humid coast",34,.60),("monsoon, July",29,.85),("equatorial ocean",28,.80),("southern winter ocean 20S",22,.75)): print(n,T,rh,[round(v,1) for v in air(T,rh)])
fig,ax=plt.subplots(1,4,figsize=(15.2,3.9))
A=ax[0]; k=crit(20)
for m,cc,l in ((.5,BLUE,"half critical"),(1,INK,"critical"),(1.6,RED,"1.6 × critical")):
    th,u,M,z=rce(m*k,20); A.plot(lat,M,color=cc,lw=2.2,label=f"{l}: {m*k:.1f} K")
A.set(xlim=(0,40),ylim=(.6,1.05),xlabel="latitude (°)",ylabel="angular momentum / Ωa²",title="(a) when must air overturn?"); A.legend(loc="lower left",fontsize=8.5)
A=ax[1]; L2=np.linspace(-35,30,300)
for p0,cc in ((0,INK),(10,BLUE),(20,ORG)):
    q=L2<=p0+1e-9; A.plot(L2[q],uam(L2[q],p0),color=cc,lw=2.2,label=f"rising at {p0}°"); A.plot(p0,0,'o',color=cc)
A.axhline(0,color=INK,lw=.7); A.set(xlabel="latitude (°)",ylabel="wind aloft (m s⁻¹)",title="(b) easterlies over the equator",ylim=(-70,140)); A.legend(loc="upper right",fontsize=8.5)
A=ax[2]; t=np.linspace(0,365,366); A.plot(t,np.cos(w*(t-172)*86400),color="#999",lw=1.8,ls="--",label="sunshine")
for H,cc,l in ((.5,ORG,"0.5 m of water (land)"),(10,GRN,"10 m"),(50,BLUE,"50 m (ocean)")): lg,am=lag(H,20); A.plot(t,am*np.cos(w*(t-172-lg)*86400),color=cc,lw=2.2,label=l)
A.set(xlabel="day of year",ylabel="response (scaled)",title="(c) heat capacity sets the delay",ylim=(-1.1,1.9)); A.legend(loc="upper left",fontsize=8.2,ncol=2)
A=ax[3]; T=np.linspace(15,46,60); RH=np.linspace(.05,1,60); TT,Q=np.meshgrid(T,np.linspace(2,25,60)); h=(cp*(TT+273.15)+L*Q/1e3)/1e3
cs=A.contour(TT,Q,h,levels=range(310,371,10),colors="#999",linewidths=1); A.clabel(cs,fmt="%d",fontsize=8); A.plot(T,[air(x,1.)[0] for x in T],color=INK,lw=1.6)
for n,TC,rh,cc,dx,dy,ha in (("inland, May",42,.12,RED,0,1.1,"center"),("July",29,.85,BLUE,.9,.5,"left"),("20° S, July",22,.75,GRN,.7,-1.4,"left")): q,_=air(TC,rh); A.plot(TC,q,'o',color=cc,ms=8); A.text(TC+dx,q+dy,n,color=cc,ha=ha,weight="bold")
A.set(xlabel="temperature (°C)",ylabel="vapour (g/kg)",ylim=(2,25),title="(d) moist static energy (kJ/kg)")
fig.tight_layout(); fig.savefig("Assets/figures/fig_gc13_monsoon.png",dpi=210)
