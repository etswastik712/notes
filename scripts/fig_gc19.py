"""GC19: gas transfer velocity, equilibration times, and what limits the ocean's uptake (mixed layer + diffusive interior, full carbonate chemistry)."""
from figlib import *
from gc_seawater import *
TA=2300.; YR=365.25
print("k at <U2>=7.5^2..: ",[(u,round(kgas(1.27*u*u,20.),2)) for u in (4,7,10,15)],"m/day (Rayleigh winds <U2>=1.27<U>2)")
h=60.; k=kgas(1.27*49,20.); d=dic_eq(420.,TA,20.); p,ph,c=pco2(d,TA,20.); Rv=revelle(d,TA,20.); CO2=c; print("DIC %.0f CO2 %.1f pH %.2f Revelle %.1f; gas time h/k %.0f d; CO2 time h/k*DIC/(R*CO2) %.0f d"%(d,c,ph,Rv,h/k,h/k*d/(Rv*c)))
for T in (2.,15.,28.):
    d1,d0=dic_eq(420.,TA,T),dic_eq(280.,TA,T); q=pco2(d1,TA,T); a=pco2(d1,TA,T+.5)[0]; b=pco2(d1,TA,T-.5)[0]; print("T",T,"DIC %.0f CO2aq %.1f pH(280) %.2f pH(420) %.2f Revelle %.1f d ln p/dT %.2f%%/K; anthropogenic DIC %.0f"%(d1,q[2],pco2(d0,TA,T)[1],q[1],revelle(d1,TA,T),100*np.log(a/b),d1-d0))
print("flux for 10 uatm: %.2f mol/m2/yr"%(k*1.025*consts(20.)[0]*10e-6*1e3*365)) # m/day*kg/L->mol/m3
def uptake(kf=1.,Kf=1.,chem=True,K0=2.6e-4*0+1.3e-4,H=75.,T=18.,t0=1800,t1=2022):
    """returns years, uptake GtC/yr for pCO2(t)=280+140 exp((t-2022)/55); K0 m2/s"""
    n=80; dz=np.r_[H,np.full(n-1,45.)]; zc=np.r_[H/2,H+45*(np.arange(n-1)+.5)]; d0=dic_eq(280.,TA,T); D=np.full(n,d0); kg=kgas(1.27*49,T)*kf*YR; k_0=consts(T)[0]; dt=.05; K=K0*Kf*3.156e7; area=3.6e14; tab_d=np.linspace(d0-20,d0+200,221); tab=np.array([pco2(x,TA,T)[0] for x in tab_d]); Rv=revelle(d0,TA,T); out=[]; tot=0.
    for i in range(int((t1-t0)/dt)):
        t=t0+i*dt; pa=280+140*np.exp((t-2022)/55); ps=np.interp(D[0],tab_d,tab) if chem else 280*(1+Rv*(D[0]-d0)/d0); F=kg*k_0*(pa-ps)     # umol/kg m/yr
        f=K*np.diff(D)/np.diff(zc); D[0]+=dt*(F+f[0])/dz[0]; D[1:-1]+=dt*(f[1:]-f[:-1])/dz[1:-1]; D[-1]-=dt*f[-1]/dz[-1]; g=F*1025*1e-6*12.011*area/1e15; tot+=g*dt; out.append((t,g,ps))
    return np.array(out),tot,D[0]-d0
b0,t0,s0=uptake(); print("base uptake 2022 %.2f GtC/yr, sum %.0f GtC, surface DIC +%.0f, sea-air gap %.1f uatm"%(b0[-1,1],t0,s0,420-b0[-1,2]))
R={}
for n,kw in (("gas exchange x2",dict(kf=2.)),("gas exchange /2",dict(kf=.5)),("deep mixing x2",dict(Kf=2.)),("deep mixing /2",dict(Kf=.5))): q=uptake(**kw); R[n]=q; print("  %-16s %.2f GtC/yr (%+.0f%%)"%(n,q[0][-1,1],100*(q[0][-1,1]/b0[-1,1]-1)))
if __name__=="__main__":
    fig,ax=plt.subplots(1,3,figsize=(14,4.3)); b=ax[0]; U=np.linspace(0,20,80)
    for T,c in ((0.,BLUE),(15.,AQUA),(28.,ORANGE)): b.plot(U,[kgas(u*u,T) for u in U],color=c,lw=2.4,label=f"{T:.0f} °C")
    b.set(xlabel="wind at 10 m (m s⁻¹)",ylabel="transfer velocity (m per day)",title="(a) piston velocity for CO₂"); b.legend(fontsize=9)
    b=ax[1]; t=np.linspace(0,2,200); tg=h/k/365; tc=tg*d/(Rv*CO2); b.plot(t*12,np.exp(-t/tg),color=ORANGE,lw=2.4,label="oxygen-like gas"); b.plot(t*12,np.exp(-t/tc),color=BLUE,lw=2.6,label="CO₂"); b.set(xlabel="months",ylabel="remaining disequilibrium",title="(b) a 60 m layer meets the air"); b.legend(fontsize=9)
    b=ax[2]; b.plot(b0[:,0],b0[:,1],color=INK,lw=2.8,label="reference")
    for (n,q),c,ls in zip(R.items(),(ORANGE,ORANGE,BLUE,BLUE),("-","--","-","--")): b.plot(q[0][:,0],q[0][:,1],color=c,lw=1.8,ls=ls,label=n.replace("x2","× 2").replace("/2","÷ 2"))
    b.set(xlim=(1880,2022),ylim=(0,4.5),xlabel="year",ylabel="uptake (GtC per year)",title="(c) which bottleneck?"); b.legend(fontsize=8.5); fig.tight_layout(); save(fig,"fig_gc19_carbon_uptake")
