"""GC25: slab ocean kicked by weather, with and without letting the air adjust (Barsugli-Battisti type model)."""
from figlib import *
DAY=86400.
def params(H=50.,lam_s=23.,lam_r=2.,Ca=1.0e7,lam_a=2.8): return dict(Co=1025*4000*H,ls=lam_s,lr=lam_r,Ca=Ca,la=lam_a)
def spectra(w,p,couple=True,F=30.):
    """white forcing F on air: Ca dTa/dt = ls(To-Ta) - la Ta + F ; Co dTo/dt = ls(Ta-To) - lr To. couple=False: air sees To=0"""
    iw=1j*w; A=iw*p['Ca']+p['ls']+p['la']; O=iw*p['Co']+p['ls']+p['lr']
    if couple: Ta=F/(A-p['ls']**2/O); To=p['ls']*Ta/O
    else: Ta=F/A; To=p['ls']*Ta/O
    Q=p['ls']*(To-Ta); return abs(Ta)**2,abs(To)**2,abs(Q)**2
def var(couple,p,what):
    w=np.logspace(-11,-4,40000); s=spectra(w,p,couple)[what]; return np.trapezoid(s,w)
def simulate(p,years=400,dt=1.,seed=1,F=30.,forced_ocean=0.):
    rng=np.random.default_rng(seed); n=int(years*365/dt); Ta=np.zeros(n); To=np.zeros(n); h=dt*DAY; na=rng.normal(size=n); no=np.zeros(n); r=np.exp(-dt/30.)
    e=rng.normal(size=n)
    for i in range(1,n): no[i]=r*no[i-1]+np.sqrt(1-r*r)*e[i]
    # semi-implicit 2x2
    a11=1+h/p['Ca']*(p['ls']+p['la']); a12=-h/p['Ca']*p['ls']; a21=-h/p['Co']*p['ls']; a22=1+h/p['Co']*(p['ls']+p['lr']); det=a11*a22-a12*a21
    for i in range(1,n):
        b1=Ta[i-1]+h/p['Ca']*F*np.sqrt(5./dt)*na[i]; b2=To[i-1]+h/p['Co']*forced_ocean*no[i]; Ta[i]=(a22*b1-a12*b2)/det; To[i]=(a11*b2-a21*b1)/det
    return Ta,To,p['ls']*(To-Ta)
def monthly(x): m=len(x)//30; return x[:m*30].reshape(m,30).mean(1)
def lagc(a,b,L=6): a=a-a.mean(); b=b-b.mean(); s=a.std()*b.std(); n=len(a); return np.array([np.mean(a[max(0,-l):n-max(0,l)]*b[max(0,l):n-max(0,-l)])/s for l in range(-L,L+1)])
if __name__=="__main__":
    p=params(); print("decay of SST: fixed air %.0f days (%.1f months); air adjusts: damping %.1f W/m2/K -> %.0f days"%(p['Co']/(p['ls']+p['lr'])/DAY,p['Co']/(p['ls']+p['lr'])/DAY/30,p['lr']+p['ls']*p['la']/(p['ls']+p['la']),p['Co']/(p['lr']+p['ls']*p['la']/(p['ls']+p['la']))/DAY))
    print("variance ratio coupled/uncoupled: Ta %.2f To %.2f Q %.2f"%tuple(var(True,p,i)/var(False,p,i) for i in range(3)))
    for H in (20,50,100,200): q=params(H=H); print("  H %d m: decay %.1f months"%(H,q['Co']/(q['lr']+q['ls']*q['la']/(q['ls']+q['la']))/DAY/30))
    A=simulate(p); O=simulate(p,F=6.,forced_ocean=12.,seed=2); print("std SST: air-driven %.2f, ocean-driven %.2f K"%(monthly(A[1]).std(),monthly(O[1]).std()))
    la,lo=lagc(monthly(A[1]),monthly(A[2])),lagc(monthly(O[1]),monthly(O[2])); print("corr SST-flux(up) lag -1,0,1: air",la[5:8].round(2)," ocean",lo[5:8].round(2))
    fig,ax=plt.subplots(1,3,figsize=(13,3.9)); w=np.logspace(-10.2,-5,500); T=2*np.pi/w/DAY/365
    for c,l,s in ((False,"air unaware of the sea","--"),(True,"air adjusts to the sea","-")):
        a=spectra(w,p,c); ax[0].loglog(T,a[1],s,color=BLUE,label="sea, "+l); ax[0].loglog(T,a[0],s,color=ORANGE,label="air, "+l); ax[1].loglog(T,a[2],s,color=RED,label=l)
    ax[0].invert_xaxis(); ax[1].invert_xaxis(); ax[0].set(xlabel="period (years)",ylabel="power (arbitrary)",title="(a) White noise in, red sea out"); ax[0].legend(fontsize=7); ax[1].set(xlabel="period (years)",title="(b) Heat flux between them"); ax[1].legend(fontsize=8)
    L=np.arange(-6,7); ax[2].plot(L,la,"o-",color=ORANGE,label="weather drives the sea"); ax[2].plot(L,lo,"o-",color=BLUE,label="currents drive the sea"); ax[2].axhline(0,color=INK,lw=.7); ax[2].axvline(0,color=INK,lw=.7); ax[2].set(xlabel="flux lags SST by (months)",ylabel="correlation",title="(c) SST against heat loss of the sea"); ax[2].legend(fontsize=8); fig.tight_layout(); save(fig,"fig_gc25_stochastic")
