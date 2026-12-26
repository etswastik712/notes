"""GC28: how much decadal 'oscillation' does red noise make on its own?  Re-emergence, ENSO-forced PDO, false cycles."""
from figlib import *
def ar(n,r,rng): 
    x=np.zeros(n+100); e=rng.normal(size=n+100)*np.sqrt(1-r*r)
    for i in range(1,n+100): x[i]=r*x[i-1]+e[i]
    return x[100:]
def lp(x,w=10): 
    f=np.fft.rfft(x-x.mean()); q=np.fft.rfftfreq(len(x)); f[q>1/w]=0; return np.fft.irfft(f,len(x))
def pdo(n,rng,r=.6,b=.6,sig=.7,enso=None):
    P=np.zeros(n)
    for i in range(1,n): P[i]=r*P[i-1]+b*enso[i]+sig*rng.normal()
    return P
if __name__=="__main__":
    rng=np.random.default_rng(4); n=120; M=3000
    for r in (0.,.3,.6,.8): X=[ar(n,r,rng) for _ in range(M)]; F=[lp(x) for x in X]; dec=np.mean([f.std()**2/x.std()**2 for f,x in zip(F,X)]); sg=[np.sum(np.diff(np.sign(f))!=0) for f in F]; reg=[max(np.diff(np.r_[0,np.nonzero(np.diff(np.sign(f)))[0]+1,n])) for f in F]; print("memory %.1f: decadal share %.0f%%, mean time between sign changes %.0f yr, longest phase median %.0f yr"%(r,100*dec,n/(np.mean(sg)+1),np.median(reg)))
    # spectral peak tests: how often does the strongest peak in 120 yr sit at 50-80 years and look 'significant' vs white noise
    q=np.fft.rfftfreq(n); 
    for r in (.6,.8):
        c=0; c2=0
        for _ in range(M): x=ar(n,r,rng); p=abs(np.fft.rfft(x-x.mean()))**2; k=1+np.argmax(p[1:]); c+=(1/q[k]>=40); c2+=(p[k]/p[1:].mean()>-np.log(1-.95**(1/60)))
        print("memory %.1f: strongest period >=40 yr in %.0f%%; 'significant' against white noise %.0f%%"%(r,100*c/M,100*c2/M))
    r1=.6; e=[]; 
    en=ar(4000,.0,rng); en=en-.35*np.r_[0,0,en[:-2]]; en/=en.std(); P=pdo(4000,rng,enso=en); P/=P.std(); print("PDO model: corr with ENSO same year %.2f, lag-1 %.2f ; decadal share ENSO %.0f%%, PDO %.0f%%"%(np.corrcoef(P,en)[0,1],np.corrcoef(P[1:],P[:-1])[0,1],100*lp(en).var()/en.var(),100*lp(P).var()/P.var()))
    # trends: 15-yr trend spread caused by red noise 0.1 K on warming .2 K/decade
    s=[np.polyfit(np.arange(15),.1*ar(15,.6,rng),1)[0]*10 for _ in range(M)]; print("15-yr trend spread from 0.1 K noise, memory .6: %.2f K/decade; chance trend below 0.05 when forced 0.2: %.1f%%"%(np.std(s),100*np.mean(np.array(s)<-.15)))
    s=[np.polyfit(np.arange(30),.1*ar(30,.6,rng),1)[0]*10 for _ in range(M)]; print("30-yr: %.2f"%np.std(s))
    L=6000e3; 
    for lat in (15,25,30,40): f0=2*7.292e-5*np.sin(np.radians(lat)); be=2*7.292e-5*np.cos(np.radians(lat))/6.371e6; Rd=2.7/f0; print("  %d deg: Rossby radius %.0f km, speed %.1f cm/s, crossing 8000 km %.1f yr"%(lat,Rd/1e3,100*be*Rd**2,8e6/(be*Rd**2)/3.156e7))
    fig,ax=plt.subplots(1,3,figsize=(13,3.9)); rs=np.random.default_rng(12)
    for i in range(4): x=ar(n,.6,rs); y=np.arange(n)+1900; ax[0].plot(y,x/2.5+3*(3-i),color=MUTED,lw=.7); f=lp(x)/2.5*1.6; ax[0].fill_between(y,3*(3-i),3*(3-i)+f,where=f>0,color=RED,alpha=.7); ax[0].fill_between(y,3*(3-i),3*(3-i)+f,where=f<0,color=BLUE,alpha=.7)
    ax[0].set_yticks([]); ax[0].set(xlabel="'year'",title="(a) Four worlds of pure chance, 10-yr filter")
    k=np.arange(0,240); ax[1].plot(np.arange(200)/1.,en[300:500],color=ORANGE,lw=.8,label="ENSO-like input"); ax[1].plot(np.arange(200),P[300:500]-6,color=MUTED,lw=.8); ax[1].plot(np.arange(200),lp(P[300:500])-6,color=BLUE,lw=2.2,label="North Pacific response"); ax[1].set_yticks([]); ax[1].set(xlabel="years",title="(b) Quick input, slow output"); ax[1].legend(fontsize=8,loc="upper right"); ax[1].set_ylim(-10,6)
    la=np.linspace(8,50,80); f0=2*7.292e-5*np.sin(np.radians(la)); be=2*7.292e-5*np.cos(np.radians(la))/6.371e6; ax[2].semilogy(la,8e6/(be*(2.7/f0)**2)/3.156e7,color=VIOLET,lw=2.4); ax[2].set(xlabel="latitude",ylabel="years to cross 8000 km",title="(c) Clocks in the ocean: Rossby waves"); fig.tight_layout(); save(fig,"fig_gc28_decadal")
