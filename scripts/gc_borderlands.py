"""Models and numbers of GC33-GC36 (low clouds, sea ice, tropical Atlantic, past climates). Run: .venv/bin/python scripts/gc_borderlands.py ; figures: add --fig"""
import sys, numpy as np
D=86400.; YR=3.156e7; Om=7.292e-5; a=6.371e6; g=9.81
# ---------- GC33: bulk boundary layer under an inversion (jump condition of Lilly as given by Randall; closure chosen here)
es=lambda T:611.2*np.exp(17.67*(T-273.15)/(T-29.65)); qsat=lambda T,p=1.015e5:.622*es(T)/(p-.378*es(T))
def cloud(SST=290.,thp=300.,qp=3e-3,V=7.,Div=4e-6,dF=60.,A=.5,b=.3,CT=1.2e-3,rho=1.2,cp=1005.,L=2.5e6):
    """steady h, base, LWP; thp: potential temperature just above the inversion"""
    R=dF/rho/cp; c=CT*V; qs=.98*qsat(SST); q=.8*qs; th=SST-1
    for _ in range(400):
        E=c*(qs-q); we=(A*R+b*L/cp*E)/(thp-th); q=.5*q+.5*(c*qs+we*qp)/(c+we); th=.5*th+.5*(c*SST+we*thp-R)/(c+we)
    e=q*1.015e5/(.622+.378*q); x=np.log(e/611.2); Td=273.15+243.5*x/(17.67-x); h=we/Div; zb=125*(th-Td); return dict(h=h,zb=zb,d=h-zb,LWP=.5*rho*1.9e-6*max(h-zb,0)**2*1e3,we=we*1e3,E=rho*L*E,dth=thp-th,RH=q/qs*.98,r=rho*L*E/dF)
# ---------- GC34: Eisenman & Wettlaufer 2009, eqs 2-4 with Table S1
F0=np.array([120,120,130,94,64,61,57,54,56,64,82,110.]); FT=np.array([3.1,3.2,3.3,2.9,2.6,2.6,2.6,2.5,2.5,2.6,2.7,3.1]); FS=np.array([0,0,30,160,280,310,220,140,59,6.4,0,0.])
def ice(dF0=0.,E0=-25.,years=60,n=1460,alb=True,thin=True):
    """E in W m-2 yr (negative: ice, thickness -E/9.5; positive: mixed layer, 6.3 per K); returns the last year. thin=False: their eq. 5, T proportional to E, no export"""
    t=(np.arange(n)+.5)/n; m=(np.arange(12)+.5)/12; f=lambda y:np.interp(t,m,y,period=1); f0,ft,fs=f(F0)-dF0,f(FT),f(FS); E=E0; out=np.empty(n)
    for y in range(years):
        for i in range(n):
            al=.44+.24*np.tanh(-E/9.5/.5) if alb else (.68 if E<0 else .2); ab=(1-al)*fs[i]
            if E<0 and thin: T=min(0.,(ab-f0[i])/(ft[i]+2*9.5/-E)); ex=-.1*E
            else: T=E/6.3; ex=0.
            E+=(ab-f0[i]-ft[i]*T+2+ex)/n; out[i]=E
    return out
# ---------- GC35: wind-evaporation-SST mode: T_t = G u - b T + K T_yy, eps u - beta y v = 0, eps v + beta y u = P T_y
def wes(y0=8e5,k=2*np.pi/4e6,eps=1/(1.5*D),P=50.,U=-6.,Q=120.,H=50.):
    be=2*Om/a; f=be*y0; den=eps**2+f**2; Gu=Q/(1025*3990*H)/abs(U)      # evaporation Q ~ |U|: westerly anomaly on an easterly wind warms
    u_per=f*P*k/den; return Gu*u_per, -Gu*u_per/k          # for T=exp(iky): amplitude of dT/dt in quadrature; speed (<0: to the equator)
def adiabat(T0,p1=7e4,rh=.8):
    """potential temperature at p1 on the moist adiabat of air over a sea at T0 (air 1 K cooler)"""
    T=T0-1; q=rh*qsat(T); p=1.013e5
    while p>p1:
        dT=.2856*T/p*50. if qsat(T,p)>q else 50./p*(287*T+2.5e6*qsat(T,p))/(1005+2.5e6**2*.622*qsat(T,p)/287/T**2); T-=dT; p-=50.
    return T*(1e5/p1)**.2856
def zonal(R0,R1,w=2*np.pi,F=1.2,al=1.2,eps=.4,years=400,noise=.6,seed=1,dt=1/120.):
    rg=np.random.default_rng(seed); T=h=0.; o=np.empty(int(years/dt))
    for i in range(len(o)):
        t=i*dt; T,h=T+dt*((R0+R1*np.cos(2*np.pi*(t-.42)))*T+F*h)+noise*np.sqrt(dt)*rg.standard_normal(),h+dt*(-eps*h-al*T); o[i]=T
    return o
# ---------- GC36
def insol(lat,lam,e,ob,wp,S=1361.):
    """daily mean insolation; lam solar longitude, wp longitude of perihelion + 180 deg (Berger's convention), degrees"""
    p,l,o,w=np.radians([lat,lam,ob,wp]); d=np.arcsin(np.sin(o)*np.sin(l)); r=(1-e*e)/(1+e*np.cos(l-w-np.pi)); x=np.clip(-np.tan(p)*np.tan(d),-1,1); H=np.arccos(x); return S/np.pi/r**2*(H*np.sin(p)*np.sin(d)+np.cos(p)*np.cos(d)*np.sin(H))
def sahara(P0,V=0.,gain=.55,Pc=.75,w=.06,n=400):
    for _ in range(n): V+=.1*(1/(1+np.exp(-(P0+gain*V-Pc)/w))-V)
    return V
def salt(F=.12,years=20000,dt=5.,T1=1500.,q0=1.):
    """Overturning q=max(0,s): salt advection keeps it on; a slow store S (ice, salt, deep heat) works against the state it is in"""
    s,S=1.,0.; o=np.empty((int(years/dt),2))
    for i in range(len(o)):
        s+=dt/60.*(s-s**3-S+F); S+=dt/T1*(.9*np.sign(s)*1.-S); o[i]=s,S
    return o
def seesaw(N,dt,tau=1120.):
    S=np.zeros(len(N)); 
    for i in range(1,len(N)): S[i]=S[i-1]+dt/tau*(-N[i]-S[i-1])
    return S
if __name__=="__main__":
    c0=cloud(); f=lambda d:"h %.0f base %.0f thick %.0f LWP %.0f we %.1f mm/s LHF %.0f dth %.1f RH %.2f LHF/dF %.2f"%(d["h"],d["zb"],d["d"],d["LWP"],d["we"],d["E"],d["dth"],d["RH"],d["r"]); print("GC33 base:",f(c0))
    for n,k in (("SST+1 only",dict(SST=291.)),("free troposphere +1",dict(thp=301.)),("both +1, q+ +7%",dict(SST=291.,thp=301.2,qp=3.21e-3)),("both, no moisture term b=0",dict(SST=291.,thp=301.2,qp=3.21e-3,b=0)),("b=0 base",dict(b=0)),("subsidence -10%",dict(Div=3.6e-6)),("q+ +1g/kg",dict(qp=4e-3)),("dF -5",dict(dF=55.)),("wind +1",dict(V=8.))): print("  ",n,f(cloud(**k)))
    x=[adiabat(301.5+d) for d in (0,1)]; print("  warm pool adiabat: theta700 %.1f, +%.2f K per K; LTS over 290 K water %.1f K, over 301.5 K %.1f K"%(x[0],x[1]-x[0],x[0]-290,x[0]-301.5))
    print("  ECS: %.2f -> %.2f; +-: %.2f..%.2f"%(3.43/(3.15-1.69+.53-.38-.2),3.43/(3.15-1.69+.53-.38-.45),3.43/(1.41-.07),3.43/(1.41-.43)))
    for dF in (0,15,20,21,22,23,24):
        E=ice(dF); W=ice(dF,E0=60.,years=60); q=lambda E:"min %.1f max %.1f (h %.2f..%.2f m, T %.1f)"%(E.min(),E.max(),max(-E.max(),0)/9.5,max(-E.min(),0)/9.5,max(E.max(),0)/6.3); print("GC34 dF0=%d cold start: %s, ice-free %.0f d | warm start: %s"%(dF,q(E),365*np.mean(E>0),q(W)))
    r,cw=wes(); print("GC35 WES: rate %.2f /yr at 7 deg; speed %.3f m/s"%(r*YR,cw), [ (d,round(wes(y0=np.radians(d)*a)[0]*YR,2),round(wes(y0=np.radians(d)*a)[1],3)) for d in (2,4,7,10,15,20)])
    for nm,z in (("Atlantic",zonal(-1.6,1.6,F=2.,al=2.)),("Pacific",zonal(-.35,.6,F=1.2,al=1.2))):
        z=z[1200:]; m=z.reshape(-1,120).std(0); print("  ",nm,"sd %.2f, peak month %.1f, ratio max/min %.1f"%(z.std(),12*m.argmax()/120,m.max()/m.min()))
    print("GC36 precession: JJA-solstice insolation 6 ka vs 0 at 20N:",[round(insol(la,90,.018682,24.105,.87)/insol(la,90,.016724,23.446,102.04),3) for la in (-30,0,20,30,65)],"DJF",[round(insol(la,270,.018682,24.105,.87)/insol(la,270,.016724,23.446,102.04),3) for la in (-30,0,20,30)], insol(30,90,.016724,23.446,102.04))
    P=np.linspace(0,1,401); up=[]; V=0
    for p in P: V=sahara(p,V); up.append(V)
    dn=[]; V=1
    for p in P[::-1]: V=sahara(p,V); dn.append(V)
    dn=dn[::-1]; print("  Sahara folds: greens at P0=%.3f, dries at %.3f"%(P[np.argmax(np.array(up)>.5)],P[np.argmax(np.array(dn)>.5)]))
    s=salt(); x=s[2000:,0]>0; ch=np.where(np.diff(x.astype(int))!=0)[0]*5; print("  oscillator: lengths of phases (yr)",np.diff(ch)[:4],"starts cold->warm" if x[ch[0]//5+1] else ""); print("  oscillates for F in",[round(F,2) for F in np.arange(-1,1.01,.1) if np.any(np.diff((salt(F)[2000:,0]>0).astype(int)))])
    
    print("  trades: ring at 10 deg displaced 1.5 deg:",[round(Om*a*(np.cos(np.radians(l))**2-np.cos(np.radians(l+1.5))**2)/np.cos(np.radians(l)),1) for l in (10,15)],"m/s ; 50 m by 10 K in 4 months: %.0f W/m2"%(1025*3990*50*10/(120*D)))
    gm=120/7/(1025*3990*50)*YR; print("  WES: 1 m/s weaker trades: %.1f W/m2, %.1f K/yr; damping 15 W/m2/K: %.1f /yr; critical %.2f m/s per K; dipole growth for .7, .9, 1.1: %s /yr"%(120/7,gm,15*YR/(1025*3990*50),15/(120/7),[round(m*gm-15*YR/(1025*3990*50),1) for m in (.7,.9,1.1)]))
    print("  Kelvin crossing at 2.5 m/s: Atlantic %.0f d, Pacific %.0f d; round trip with Rossby c/3: %.0f / %.0f d"%(6.5e6/2.5/D,1.5e7/2.5/D,4*6.5e6/2.5/D,4*1.5e7/2.5/D)); w=.5; print("  one-pole memory of ice: slope of E(next year) on E:", [(d,round((ice(d,E0=ice(d)[-1]+w,years=1)[-1]-ice(d)[-1])/w,2)) for d in (0,15,20)])
    if "--fig" in sys.argv:
        from figlib import *; sv=lambda f,n:(f.tight_layout(),f.savefig(os.path.join(OUT,n),dpi=200))
        f,ax=plt.subplots(1,3,figsize=(13.5,4)); d=np.linspace(-3,3,25)
        for b,c,l in ((.3,BLUE,"stirred also by moisture"),(0,ORANGE,"stirred by cooling only")):
            z=[cloud(SST=290+x,thp=300+1.2*x,qp=3e-3*np.exp(.067*x),b=b,A=.5 if b else .8) for x in d]; ax[0].plot(d,[q["h"] for q in z],color=c,lw=2.6,label=l); ax[0].plot(d,[q["zb"] for q in z],color=c,lw=1.6,ls="--"); ax[1].plot(d,[q["LWP"] for q in z],color=c,lw=2.6,label=l)
        ax[0].set(xlabel="warming of sea and sky (K)",ylabel="height (m)",title="top (full) and base (dashed)",ylim=(0,1400)); ax[0].legend(fontsize=8.5,loc="upper left"); ax[1].clear(); fac=(("warmer sea +1 K",dict(SST=291.),-1),("inversion +1 K",dict(thp=301.),1),("sea +1, sky +1.2 K",dict(SST=291.,thp=301.2,qp=3.21e-3),-1),("moister sky +1 g/kg",dict(qp=4e-3),1),("less cooling -5 W m$^{-2}$",dict(dF=55.),-1),("wind +1 m/s",dict(V=8.),1))
        for n,(l,k,o) in enumerate(fac): v=cloud(**k)["r"]-c0["r"]; ax[1].barh(-n,v,color=BLUE if v*o<0 else MUTED)
        ax[1].set_yticks([-n for n in range(6)],[q[0] for q in fac],fontsize=8.5); ax[1].axvline(0,color=INK,lw=.8); ax[1].set(xlabel="change of evaporation : cloud-top cooling",title="right: toward break-up. blue: as observed")
        x=np.linspace(-.3,.8,200); ax[2].plot(x,3.43/(1.41-x),color=INK,lw=2.6); ax[2].axvspan(.07,.43,color=BLUE,alpha=.15); ax[2].plot([.25],[3.43/1.16],"o",color=ORANGE,ms=8); ax[2].set(xlabel="tropical low-cloud feedback (W m$^{-2}$ K$^{-1}$)",ylabel="equilibrium warming for 2×CO$_2$ (K)",title="why this one number matters"); sv(f,"fig_gc33.png")
        f,ax=plt.subplots(1,3,figsize=(13.5,4)); t=(np.arange(1460)+.5)/1460*12
        for dF,E0,c,l in ((0,-25,BLUE,"today"),(15,-25,AQUA,"+15"),(22,-25,ORANGE,"+22"),(24,-25,INK,"+24 W m$^{-2}$")): E=ice(dF,E0); ax[0].plot(t,np.where(E<0,E/9.5,np.nan),color=c,lw=2.6,label=l); ax[0].plot(t,np.where(E>0,E/6.3/4,np.nan),color=c,lw=1.6)
        ax[0].axhline(0,color=MUTED,lw=.8); ax[0].set(xlabel="month",ylabel="− ice thickness (m)   |   sea °C ÷ 4",title="one year of ice and water"); ax[0].legend(fontsize=8.5)
        for a_,kw,ti,X in ((ax[1],{},"with thin ice growing faster",np.arange(0,30.1,.5)),(ax[2],dict(thin=False),"without it",np.arange(0,60.1,1.))):
            for E0,c,m in ((-25.,BLUE,"o"),(60.,ORANGE,"s")): z=[ice(q,E0,40,730,**kw) for q in X]; a_.plot(X,[q.max() for q in z],m,color=c,ms=3); a_.plot(X,[q.min() for q in z],m,color=c,ms=3,mfc="none")
            a_.axhline(0,color=MUTED,lw=.8); a_.set(xlabel="extra heating (W m$^{-2}$)",ylabel="yearly max (full) and min (open) of E",title=ti)
        sv(f,"fig_gc34.png")
        f,ax=plt.subplots(1,3,figsize=(13.5,4)); la=np.linspace(.5,25,200); c_=np.array([wes(np.radians(x)*a)[1] for x in la]); ax[0].plot(la,-c_*YR/12/111e3,color=BLUE,lw=2.6); ax[0].set(xlabel="latitude (°)",ylabel="toward the equator (° per month)",title="an anomaly travels against the trades",ylim=(0,None))
        for y0 in (12,18,24):
            y=[y0]; 
            for _ in range(300): y.append(max(y[-1]+wes(np.radians(y[-1])*a)[1]*D/111e3,.05))
            ax[1].plot(np.arange(301)/30.4,y,color=BLUE,lw=2,label=None)
        ax[1].set(xlabel="months after a winter storm season",ylabel="latitude of the anomaly (°N)",title="winter in the subtropics, spring at the equator")
        z=zonal(-1.6,1.6,F=2.,al=2.)[1200:].reshape(-1,120).std(0); z2=zonal(-1.6,0,F=2.,al=2.)[1200:].reshape(-1,120).std(0); ax[2].plot(np.arange(120)/10,z,color=ORANGE,lw=2.6,label="coupling with a season"); ax[2].plot(np.arange(120)/10,z2,color=MUTED,lw=2,label="without"); ax[2].set(xlabel="month",ylabel="standard deviation of T (K)",title="Atlantic Niños come in summer",ylim=(0,None)); ax[2].legend(fontsize=8.5); sv(f,"fig_gc35.png")
        f,ax=plt.subplots(1,3,figsize=(13.5,4)); la=np.arange(-60,91,2.); 
        for l,c,n in ((90,ORANGE,"June solstice"),(270,BLUE,"December solstice")): ax[0].plot([insol(x,l,.018682,24.105,.87)-insol(x,l,.016724,23.446,102.04) for x in la],la,color=c,lw=2.6,label=n)
        ax[0].axvline(0,color=MUTED,lw=.8); ax[0].set(xlabel="sunshine 6000 years ago minus today (W m$^{-2}$)",ylabel="latitude (°)",title="a gift to northern summers"); ax[0].legend(fontsize=8.5)
        ax[1].plot(P,up,color=AQUA,lw=2.6,label="getting wetter"); ax[1].plot(P,dn,color=ORANGE,lw=2.6,label="getting drier"); ax[1].set(xlabel="rain without plants (relative)",ylabel="plant cover",title="Sahara: slow Sun, fast change"); ax[1].legend(fontsize=8.5)
        o=salt(years=12000); N=o[:,0]; y=np.arange(len(N))*5/1e3; ax[2].plot(y,N,color=BLUE,lw=2.2,label="north"); ax[2].plot(y,seesaw(N,5.)-1.5,color=ORANGE,lw=2.2,label="south (shifted)"); ax[2].set(xlabel="thousand years",ylabel="relative temperature",title="steps in the north, ramps in the south"); ax[2].legend(fontsize=8.5,loc="upper right"); sv(f,"fig_gc36.png")
