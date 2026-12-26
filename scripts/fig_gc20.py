"""GC20: angular momentum, potential intensity, intensification with ocean feedback."""
from figlib import *
from gc_airsea import *
from scipy.optimize import brentq
f=lambda p:1.458e-4*np.sin(np.radians(p)); LV_,To=2.45e6,200.
print("angular momentum, 500->200 km at 12N: %.1f m/s; 500->40 km at 15N: %.0f"%(f(12)*(500e3**2-200e3**2)/2/200e3,f(15)*(5e5**2-4e4**2)/2/4e4))
def dk(Ts,RH=.8,dT=1.,cool=0.): return LV_*(qsat(Ts-cool)-RH*qsat(Ts-dT,salt=1.))+CP*(dT-cool)
def VP(Ts,ratio=1.,To=200.,cool=0.,RH=.8): return np.sqrt(max(ratio*(Ts+273.15-To)/To*dk(Ts,RH,cool=cool),0))
for T in (24.,26.5,28.,30.): print("SST",T,"Vp %.0f m/s; under-eye cooling 1 K: %.0f, 2.5 K: %.0f"%(VP(T),VP(T,cool=1.),VP(T,cool=2.5)))
print("ratio .5,1,1.5 at 28:",[round(VP(28.,r)) for r in (.5,1.,1.5)],"outflow 210 K:",round(VP(28.,To=210.)),"RH .75",round(VP(28.,RH=.75)))
V=50.; Rm=40e3; print("power: dissipation rho CD V^3=%.0f W/m2; over disc r=60km %.1e W; enthalpy flux at V: %.0f W/m2"%(1.1*2.4e-3*V**3,1.1*2.4e-3*V**3*np.pi*6e4**2,1.1*1.2e-3*V*dk(28.)))
print("Carnot (Stull): ME=%.1f kJ/kg, eye pressure %.0f hPa"%((28+50.5)*263/1e3,1013*np.exp(-(78.5*263)/(301.15*287))))
def wake(V,h0,Ut,G=.08,al=3.1e-4,L=1e5,lat=18.):
    """shear mixing: slab momentum tau*T/rho spread over h; Ri_b=0.65; returns SST change, depth"""
    U=.85*V; tau=1.15*2.4e-3*U*U; T=min(L/Ut,1/f(lat)); M=tau*T/1025
    g=lambda h:9.81*al*(G*(h-h0)-G*(h-h0)**2/(2*h))*h-.65*(M/h)**2
    h=brentq(g,h0+1e-6,600.); return -G*(h-h0)**2/(2*h),h
for h0 in (20.,50.,100.): print("mixed layer",h0,"V=50:",{u:tuple(np.round(wake(50.,h0,u),1)) for u in (2.,5.,10.)})
def grow(h0,Ut,days=7,Ts=29.,Hb=4000.,Ck=1.2e-3,couple=True):
    v=[15.]; dt=1800.
    for i in range(int(days*86400/dt)):
        c=-.5*wake(v[-1],h0,Ut)[0] if couple else 0.; Vp=VP(Ts,cool=c); v.append(v[-1]+dt*Ck/2/Hb*(Vp**2-v[-1]**2))
    return np.array(v)
if __name__=="__main__":
    G={n:grow(*a,**k) for n,a,k in (("sea keeps its temperature",(50.,5.),dict(couple=False)),("warm layer 100 m",(100.,5.),{}),("warm layer 50 m",(50.,5.),{}),("warm layer 20 m",(20.,5.),{}),("20 m, storm moves at 2 m/s",(20.,2.),{}))}
    for n,v in G.items(): print("  %-28s %.0f m/s after 7 d; max 24h gain %.0f"%(n,v[-1],max(v[48:]-v[:-48])))
    fig,ax=plt.subplots(1,3,figsize=(14,4.3)); b=ax[0]; r=np.linspace(30,500,300)
    for p,c in ((5,AQUA),(15,BLUE),(25,ORANGE)): b.plot(r,f(p)*(500**2-r**2)*1e3/2/r,color=c,lw=2.4,label=f"{p}° latitude")
    b.plot(r,np.where(r<40,60*r/40,60*(40/r)**.5),color=INK,lw=2,ls="--",label="typical storm"); b.set(ylim=(0,120),xlabel="distance from the centre (km)",ylabel="tangential wind (m s⁻¹)",title="(a) air that keeps its spin"); b.legend(fontsize=9)
    b=ax[1]; T=np.linspace(20,31,60)
    for q,c in ((.5,AQUA),(1.,BLUE),(1.5,ORANGE)): b.plot(T,[VP(t,q) for t in T],color=c,lw=2.4,label=f"$C_K/C_D$ = {q:g}")
    b.plot(T,[VP(t,1.,cool=2.) for t in T],color=BLUE,lw=1.7,ls="--",label="= 1, sea cools by 2 K"); b.set(ylim=(0,130),xlabel="sea surface temperature (°C)",ylabel="wind limit (m s⁻¹)",title="(b) potential intensity"); b.legend(fontsize=9,loc="lower right")
    b=ax[2]
    for (n,v),c,ls in zip(G.items(),(INK,BLUE,AQUA,ORANGE,RED),("--","-","-","-","-")): b.plot(np.arange(len(v))/48,v,color=c,lw=2.3,ls=ls,label=n)
    b.set(ylim=(0,120),xlabel="days",ylabel="wind (m s⁻¹)",title="(c) a storm on a thin warm layer"); b.legend(fontsize=8.5,loc="upper left"); fig.tight_layout(); save(fig,"fig_gc20_cyclones")
