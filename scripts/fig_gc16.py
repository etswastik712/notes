"""GC16: bulk fluxes, sensitivity, averaging error, cool skin."""
from figlib import *
from gc_airsea import *
b0=(7.,28.,27.,.8); r0=bulk(*b0); Q0=r0['H']+r0['E']; print("base: tau %.3f H %.1f E %.1f"%(r0['tau'],r0['H'],r0['E']))
qa0=.8*qsat(27.,salt=1.)
for n,kw in (("SST +0.1",dict(Ts=28.1)),("air T +0.1",dict(Ta=27.1)),("humidity +0.1 g/kg",dict(qa=qa0+1e-4)),("wind +0.1",dict(U=7.1)),("wind +5%",dict(U=7.35))):
    k=dict(U=7.,Ts=28.,Ta=27.,qa=qa0); k.update(kw); r=bulk(**k); print("  %-20s turbulent heat loss %+.1f W/m2, tau %+.1f%%"%(n,r['H']+r['E']-Q0,100*(r['tau']/r0['tau']-1)))
r1=bulk(7,29.,28.,.8); print("SST and air +1 K at fixed RH: E %+.1f%%"%(100*(r1['E']/r0['E']-1)))
rng=np.random.default_rng(1); u,v=rng.normal(5,4,4000),rng.normal(0,4,4000); s=np.hypot(u,v); R=[bulk(x,28.,27.,.8) for x in s[:1500]]; E=np.mean([q['E'] for q in R]); tx=np.mean([q['tau']*a/b for q,a,b in zip(R,u,s)])
m=bulk(np.hypot(u[:1500].mean(),v[:1500].mean()),28.,27.,.8); print("mean of fluxes: E %.0f taux %.3f | flux of the mean wind: E %.0f tau %.3f"%(E,tx,m['E'],m['tau']))
# cool skin (Saunders/Fairall): delta=lam nu/u*w ; dT=Q delta/k
for U in (2,7,15):
    r=bulk(U,28.,27.,.8); Qt=r['H']+r['E']+50; usw=r['us']*np.sqrt(r['rho']/1023.); d=6*0.85e-6/usw; print("U",U,"skin thickness %.2f mm, cool by %.2f K"%(d*1e3,Qt*d/.61))
print("Bowen ratio, RH=.8, dT=1:",{T:round(CP*1/(LV*(qsat(T)-.8*qsat(T-1,salt=1.))),2) for T in (0,10,20,28)})
print("current feedback: wind 8, current 1 along: tau %.0f%%"%(100*(bulk(7,20,19,.8)['tau']/bulk(8,20,19,.8)['tau']-1)))
fig,ax=plt.subplots(1,3,figsize=(13.4,4.2)); U=np.linspace(.5,25,70)
b=ax[0]; nn=[bulk(x,20.,20.,.8,neutral=True,gust=False) for x in U]; b.plot(U,[1e3*q['CD'] for q in nn],color=BLUE,lw=2.5,label="$C_D$, neutral"); b.plot(U,[1e3*q['CE'] for q in nn],color=ORANGE,lw=2.5,label="$C_E$, neutral")
un=[bulk(x,20.,17.,.75,gust=False) for x in U]; st=[bulk(x,12.,15.,.95,gust=False) for x in U]; b.plot(U,[1e3*q['CE'] for q in un],color=ORANGE,lw=1.5,ls="--",label="$C_E$, cold air"); b.plot(U,[1e3*q['CE'] for q in st],color=ORANGE,lw=1.5,ls=":",label="$C_E$, warm air"); b.set(ylim=(0,3),xlabel="wind at 10 m (m s⁻¹)",ylabel="10³ × coefficient",title="(a) transfer coefficients"); b.legend(fontsize=9)
b=ax[1]
for (Ts,Ta,RH,l),c in zip(((28.,27.,.8,"trade winds"),(20.,3.,.6,"winter Gulf Stream"),(12.,15.,.95,"fog")),(BLUE,RED,AQUA)): q=[bulk(x,Ts,Ta,RH) for x in U]; b.plot(U,[k['E'] for k in q],color=c,lw=2.4,label=l+", latent"); b.plot(U,[k['H'] for k in q],color=c,lw=1.5,ls="--",label="   sensible")
b.axhline(0,color=INK,lw=.8); b.set(ylim=(-120,1100),xlabel="wind at 10 m (m s⁻¹)",ylabel="heat loss of the sea (W m⁻²)",title="(b) three kinds of weather"); b.legend(fontsize=8.5)
b=ax[2]; T=np.linspace(0,30,60)
for dT,c in ((1.,BLUE),(5.,ORANGE)): b.plot(T,[CP*dT/(LV*(qsat(t)-.8*qsat(t-dT,salt=1.))) for t in T],color=c,lw=2.4,label=f"air {dT:.0f} K colder")
b.set(ylim=(0,1.4),xlabel="sea temperature (°C)",ylabel="sensible ÷ latent",title="(c) Bowen ratio, air at 80 %"); b.legend(fontsize=9)
fig.tight_layout(); save(fig,"fig_gc16_bulk_fluxes")
