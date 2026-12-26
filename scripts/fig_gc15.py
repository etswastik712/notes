"""GC15: log law, stability, and the roughness of the sea."""
from figlib import *
from gc_airsea import *
def prof(z,us,z0,L): zl=z/L if np.isfinite(L) else 0*z; return us/K*(np.log(z/z0)-psi_m(zl))
us=.3; print("u at 10 m, z0=2e-4: neutral %.1f, unstable L=-20 %.1f, stable L=50 %.1f"%tuple(prof(np.array([10.]),us,2e-4,L)[0] for L in (np.inf,-20.,50.)))
for n,H,u in (("day land",300.,.3),("night land",-30.,.15),("trades",19.,.25),("cold outbreak",600.,.75)): print(n,"L = %.0f m"%(-u**3*1.2*CP*293/(K*G*H)))
print("ratio of drag land(z0=.1)/sea: %.1f; molecular/turbulent stress at 10 m %.1e"%((K/np.log(10/.1))**2/1.3e-3,1.5e-5*.5/(K*10)/.25))
print("CD at 10 m vs z/L:",{z:round(float((K/(np.log(10/2e-4)-psi_m(z)))**2*1e3),2) for z in (-2.,-.5,-.1,0.,.1,.3,.5)})
if __name__=="__main__":
    fig,ax=plt.subplots(1,3,figsize=(13.4,4.2)); z=np.logspace(-3.6,2,300)
    b=ax[0]
    for L,c,l in ((-20.,ORANGE,"heated from below"),(np.inf,INK,"neutral"),(50.,BLUE,"cooled from below")): b.semilogy(prof(z,us,2e-4,L),z,color=c,lw=2.3,label=l)
    b.set(xlim=(0,16),ylim=(2e-4,100),xlabel="wind (m s⁻¹)",ylabel="height (m)",title="(a) same stress, three stabilities"); b.legend(fontsize=9,loc="upper left")
    b=ax[1]; s=np.linspace(-2,.8,300); b.plot(s,phi_m(s),color=BLUE,lw=2.4,label="momentum, $\\phi_m$"); b.plot(s,phi_h(s),color=ORANGE,lw=2.4,label="heat, $\\phi_h$"); b.axvline(0,color=INK,lw=.8); b.axhline(1,color=MUTED,lw=.8,ls="--"); b.set(xlabel="height / Obukhov length",ylabel="gradient ÷ neutral gradient",title="(b) universal functions",ylim=(0,5)); b.legend(fontsize=9)
    b=ax[2]; U=np.linspace(.8,25,90); r=[bulk(u,20.,20.,.8,neutral=True,gust=False) for u in U]; u_=np.array([q['us'] for q in r]); b.semilogy(U,charnock(U)*u_**2/G,color=BLUE,lw=1.8,ls="--",label="waves: $\\alpha u_*^2/g$"); b.semilogy(U,.11*1.5e-5/u_,color=AQUA,lw=1.8,ls="--",label="smooth: $0.11\\,\\nu/u_*$"); b.semilogy(U,[q['z0'] for q in r],color=INK,lw=2.5,label="sum"); b.axhline(.03,color=ORANGE,lw=1.4); b.text(1,.036,"grass",color=ORANGE); b.set(xlabel="wind at 10 m (m s⁻¹)",ylabel="roughness length (m)",title="(c) the sea makes its own roughness",ylim=(1e-6,.1)); b.legend(fontsize=9,loc="lower right")
    fig.tight_layout(); save(fig,"fig_gc15_surface_layer")
