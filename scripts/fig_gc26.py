"""GC26: recharge oscillator (Timmermann et al. 2018 eq. 1): dT/dt = R T + F h ; dh/dt = -e h - a T, with season and noise."""
from figlib import *
def run(years=300,R0=-.06,Ra=.12,F=.15*1.,a=.13,e=.02,sig=.2,mult=.0,nl=0.,seed=0,T0=0.,h0=0.,m0=0,noise=None,sub=10,phase=8.):
    """time in months; T in K, h in 10 m. noise: AR(1) with 1.0 month memory"""
    rng=np.random.default_rng(seed); n=int(years*12); T=np.zeros(n+1); h=np.zeros(n+1); T[0],h[0]=T0,h0; x,y,q=T0,h0,0.; d=1/sub
    for i in range(n):
        for k in range(sub):
            t=m0+i+k*d; R=R0+Ra*np.cos(2*np.pi*(t-phase)/12); q+=d*(-q)+np.sqrt(2*d)*(rng.normal() if noise is None else noise[i*sub+k]); g=sig*(1+mult*max(x,-1/mult if mult else 0))*q if mult else sig*q
            x,y=x+d*(R*x+F*y-nl*x**3+g),y+d*(-e*y-a*x)
        T[i+1],h[i+1]=x,y
    return T,h
def eig(R=-.06,F=.15,a=.13,e=.02):
    A=np.array([[R,F],[-a,-e]]); w=np.linalg.eigvals(A)[0]; return w.real,2*np.pi/abs(w.imag)/12
def skill(start,leads=12,N=600,**k):
    rng=np.random.default_rng(5); T,h=run(years=N*3+40,seed=11,**k); r=[]; m=np.arange(len(T)); idx=[i for i in range(480,len(T)-leads-2) if i%12==start]
    from numpy.linalg import lstsq
    X=np.c_[T[idx],h[idx]]
    for L in range(1,leads+1): Y=T[np.array(idx)+L]; b=lstsq(X,Y,rcond=None)[0]; r.append(np.corrcoef(X@b,Y)[0,1])
    return np.array(r),X,idx
if __name__=="__main__":
    for R in (-.12,-.06,0.,.06): print("growth R=%.2f/month: rate %.3f, period %.1f yr"%((R,)+eig(R)))
    T,h=run(years=2000,seed=1,mult=.25); T=T[240:]; h=h[240:]; m=np.arange(240,240+len(T))%12; sd=np.array([T[m==k].std() for k in range(12)]); print("std T %.2f K, h %.0f m; skew %.2f; monthly std max month %d (%.2f) min month %d (%.2f)"%(T.std(),10*h.std(),((T-T.mean())**3).mean()/T.std()**3,sd.argmax(),sd.max(),sd.argmin(),sd.min()))
    w=T[::12]; dj=np.array([T[i:i+3].mean() for i in range(11,len(T)-3,12)]); ev=dj>.8; prev=dj[:-1]; print("El Nino winters %.0f%%, La Nina %.0f%%; after strong El Nino (>1.5) next winter cold (<-0.5): %.0f%%; after La Nina second cold winter: %.0f%%"%(100*np.mean(dj>.5),100*np.mean(dj<-.5),100*np.mean(dj[1:][prev>1.5]<-.5),100*np.mean(dj[1:][prev<-.5]<-.5)))
    sF,_,_=skill(1,mult=.25); sJ,_,_=skill(6,mult=.25); print("skill from Feb, leads 3,6,9,11:",sF[[2,5,8,10]].round(2)," from Jul:",sJ[[2,5,8,10]].round(2))
    lag=[np.corrcoef(h[:-l] if l else h,T[l:] if l else T)[0,1] for l in range(0,16)]; print("warm water leads by %d months, r=%.2f"%(int(np.argmax(lag)),max(lag)))
    f=np.fft.rfftfreq(4096,1/12); P=np.mean([abs(np.fft.rfft((T[i:i+4096]-T.mean())*np.hanning(4096)))**2 for i in range(0,len(T)-4096,2048)],0); pk=(f>.1)&(f<1); print("spectral centre: %.1f yr"%(1/np.average(f[pk],weights=P[pk])))
    fig,ax=plt.subplots(1,3,figsize=(13,3.9)); t=np.arange(480)/12; ax[0].plot(t,T[1200:1680],color=RED,lw=1.2,label="east Pacific temperature (K)"); ax[0].plot(t,h[1200:1680],color=BLUE,lw=1.2,label="equatorial warm water (10 m)"); ax[0].axhline(0,color=INK,lw=.6); ax[0].set(xlabel="years",title="(a) Forty years of the model"); ax[0].legend(fontsize=7.5)
    ax[1].plot(h[1200:3600],T[1200:3600],".",ms=2,color=MUTED,alpha=.6); x,y=run(years=9,R0=-.0,Ra=0,sig=0,T0=0.,h0=1.6); ax[1].plot(y,x,color=INK,lw=1.6); ax[1].annotate("",xy=(y[9],x[9]),xytext=(y[7],x[7]),arrowprops=dict(arrowstyle="->",color=INK,lw=1.6)); ax[1].set(xlabel="equatorial warm water (10 m)",ylabel="temperature (K)",title="(b) Recharge, El Niño, discharge, La Niña")
    L=np.arange(1,13); ax[2].plot(L,sF,"o-",color=BLUE,label="forecast started in February"); ax[2].plot(L,sJ,"o-",color=RED,label="started in July"); ax[2].set(xlabel="months ahead",ylabel="correlation with outcome",title="(c) The spring barrier",ylim=(0,1)); ax[2].legend(fontsize=8); fig.tight_layout(); save(fig,"fig_gc26_enso")
