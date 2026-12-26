"""GC24: what pulls the overturning (Gnanadesikan's box model), Stommel's switch, and how far early warnings reach."""
from figlib import *
from scipy.optimize import brentq
YR=3.156e7
def gnan(tau=.1,kap=1e-5,K=1000.,cN=None,A=2.6e14,Lx=2.5e7,Ly=1.5e6,f0=1.2e-4,gp=.01):
    """D: pycnocline depth.  North sinking cN g' D^2/f ; south tau Lx/(rho f) - K Lx D/Ly ; upwelling kap A/D"""
    c=cN; N=lambda D:c*gp*D*D/1.2e-4/1e6; So=lambda D:(tau*Lx/1025/f0-K*Lx*D/Ly)/1e6; U=lambda D:kap*A/D/1e6; D=brentq(lambda D:So(D)+U(D)-N(D),20,6000); return D,N(D),So(D),U(D)
cN=brentq(lambda c:gnan(cN=c)[1]-0-17. if False else gnan(tau=.18,cN=c)[1]-10.,.01,3.) if False else .22
def show(n,**k): D,N,So,U=gnan(cN=cN,**k); print("  %-26s D %.0f m, north %.1f, south %.1f, mixing %.1f Sv"%(n,D,N,So,U)); return N
def stommel_states(F,al=1.7e-4,be_=7.7e-4,dT=12.,k=None):
    k=18./(al*dT-be_*1.0) if k is None else k; r=[]   # q = k(al dT - be dS), |q| dS = F*S0
    from numpy import roots
    a,b=al*dT,be_
    for sg in (1,-1):
        for s in roots([-k*b*sg,k*a*sg,-F*35.]):
            if abs(s.imag)<1e-9 and s.real>0:
                q=k*(a-b*s.real)
                if q*sg>0: r.append((q,s.real))
    return sorted(r),k
def stommel_run(F,dt=.5,V=3e16*3,noise=0.,seed=0,s0=1.):
    r,k=stommel_states(.1); rng=np.random.default_rng(seed); s=s0; out=[]; al,be_=1.7e-4,7.7e-4
    for i,Fi in enumerate(F): q=k*(al*12.-be_*s); s+=dt*YR*1e6*(Fi*35.-abs(q)*s)/V*2+noise*np.sqrt(dt)*rng.normal(); out.append(q)
    return np.array(out)
if __name__=="__main__":
    print("pycnocline model:"); base=show("reference (tau .1, kap 1e-5)"); show("wind x1.5",tau=.15); show("mixing x2",kap=2e-5); show("mixing 1e-4, no south wind",tau=0.,K=0.,kap=1e-4); show("mixing 1e-5, no south wind",tau=0.,K=0.); show("eddies x1.5 and wind x1.5",tau=.15,K=1500.)
    print("energy: 30 Sv * g * drho 0.? : power to lift 30 Sv, drho 1 kg/m3 over 1500 m: %.2f TW"%(30e6*9.81*1.*1500/1e12)); print("heat transport 17 Sv*(18-4 K): %.2f PW"%(17e6*4.1e6*14/1e15))
    r,k=stommel_states(.1); Fs=np.linspace(.0,1.6,900); crit=(1.7e-4*12)**2*k/(4*7.7e-4*35); print("Stommel: k %.0f, states at F=.1: %s ; critical F=%.2f Sv, q at threshold %.1f (half of q at dS=0 %.1f)"%(k,[(round(q,1),round(s,2)) for q,s in r],crit,k*1.7e-4*12/2,k*1.7e-4*12))
    ramp=np.linspace(-.25,1.5*crit,40000); up=stommel_run(ramp); dn=stommel_run(ramp[::-1],s0=6.); print("on slow ramp: collapse starts near F=%.2f; recovery at %.2f"%(ramp[np.argmax(up<k*1.7e-4*12*.3)],ramp[::-1][np.argmax(dn>k*1.7e-4*12*.4)]))
    # early warning Monte Carlo: dX=-(X^2-1... ) fold normal form with ramp, forecast of tipping from variance in windows
    rng=np.random.default_rng(3); n=150; Tc=[]; 
    def series(tt,noise,rng):   # x' = lam(t) - x^2 (years scaled), lam falls from 1 to 0 at t=tt
        x=1.; o=[]
        for i in range(n*10): lam=1-i/10/tt; x+=.1*(.15*(lam-x*x))+noise*np.sqrt(.1)*rng.normal(); o.append(x)
        return np.array(o)[::10]
    def ar1(x): t=np.arange(len(x)); y=x-np.polyval(np.polyfit(t,x,1),t); return (y[1:]*y[:-1]).sum()/(y[:-1]**2).sum()
    up_=[]; flat=[]
    for j in range(400): x=series(200.,.04,rng); up_.append(ar1(x[-50:])-ar1(x[:50])); x=series(1e9,.04,rng); flat.append(ar1(x[-50:])-ar1(x[:50]))
    up_,flat=np.array(up_),np.array(flat); th=np.quantile(flat,.95); print("early warning, tipping 50 yr after a 150-yr record: rise in AR1 mean %.2f, no-change spread %.2f; detected (5%% false alarms) in %.0f%% of cases"%(up_.mean(),flat.std(),100*(up_>th).mean()))
    fig,ax=plt.subplots(1,3,figsize=(14,4.3)); b=ax[0]; t=np.linspace(0,.25,50)
    for kp,c in ((1e-5,BLUE),(3e-5,AQUA),(1e-4,ORANGE)): b.plot(t,[gnan(tau=q,kap=kp,cN=cN)[1] for q in t],color=c,lw=2.4,label=f"mixing κ = {kp:.0e} m² s⁻¹".replace("e-05","×10⁻⁵").replace("e-04","×10⁻⁴"))
    b.set(xlabel="wind stress over the Southern Ocean (N m⁻²)",ylabel="northern sinking (Sv)",title="(a) pulled by wind and by mixing",ylim=(0,40)); b.legend(fontsize=9)
    b=ax[1]; b.plot(ramp,up,color=BLUE,lw=2.4,label="freshwater slowly added"); b.plot(ramp[::-1],dn,color=ORANGE,lw=2.4,label="slowly removed"); q=np.array([(F,x[0]) for F in Fs for x in stommel_states(F)[0]]); b.plot(q[:,0],q[:,1],".",ms=1.6,color=MUTED); b.axhline(0,color=INK,lw=.8); b.set(xlim=(-.25,1.45*crit),xlabel="freshwater to the north (Sv)",ylabel="overturning (Sv)",title="(b) Stommel's switch"); b.legend(fontsize=9)
    b=ax[2]; bi=np.linspace(-.9,1.1,41); b.hist(flat,bi,color=MUTED,alpha=.75,label="nothing happens"); b.hist(up_,bi,color=RED,alpha=.55,label="tips 50 years later"); b.axvline(th,color=INK,ls="--",lw=1.2); b.set(xlabel="rise of year-to-year memory in the record",ylabel="of 400 simulated records",title="(c) early warning from 150 years"); b.legend(fontsize=9); fig.tight_layout(); save(fig,"fig_gc24_overturning")
