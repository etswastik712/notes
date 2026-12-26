"""GC14: the moisture mode. Slow eastward motion from moistening by the Gill winds; growth from cloud radiation."""
from figlib import *
a=6.371e6; DAY=86400.; tc=12*3600.; A=2.5e-8; M,r0,Lr=.1,.2,1.25e6
def winds(k,L):                      # D0 part of equatorial wind per unit rain, normalised so that |u| -> 1/k without damping
    e=1/L if L else 0.; return (2/3)*(-.5/(1j*k+e)-1./(1j*k-3*e))
def omega(k,L=None):                 # P' ~ exp(i(kx - w t)):  -i w P = (1/tc)[ -A u - Meff ] P     easterlies (u<0) moisten
    r=r0*np.exp(-Lr*np.abs(k)); Me=M*(1+r)-r; return 1j/tc*(-A*winds(k,L)-Me)
if __name__=="__main__":
    n=np.arange(1,9); k=n/a
    for L in (None,3.6e7,1.3e7):
        w=omega(k,L); print("L",L); [print(f"  zonal number {i}: period {2*np.pi/w_.real/DAY:6.1f} d, speed {w_.real/k_:5.1f} m/s, growth {w_.imag*DAY:+.3f}/d") for i,k_,w_ in zip(n[:5],k,w)]
    print("check A/(tc k):",[round(A/(tc*q)/q,1) for q in k[:3]])
    # simulation: spectral, exact step, white noise
    N=256; x=np.arange(N)*2*np.pi*a/N; K=np.fft.rfftfreq(N,1/N)/a; dt=.25*DAY; T=int(360/.25); rng=np.random.default_rng(4); w=np.zeros(len(K),complex); w[1:]=omega(K[1:],1.3e7); keep=(K>0)&(K<=16/a)
    g=np.exp(-1j*w*dt-.06*dt/DAY); P=np.zeros(len(K),complex); H=[]
    for t in range(T+400):
        P=P*g*keep+keep*(rng.normal(size=len(K))+1j*rng.normal(size=len(K)))*.1; H.append(np.fft.irfft(P,N)) if t>=400 else None
    H=np.array(H); F=np.fft.fft2(H); f=np.fft.fftfreq(T,.25); 
    # e^{i(kx-wt)}: numpy fft2 sign -> eastward has opposite signs of time and space index
    p=np.abs(F[:, :9])**2; east=p[(f<-1/90)&(f>-1/30)][:,1:4].sum(); west=p[(f>1/90)&(f<1/30)][:,1:4].sum(); print("power 30-90 d, zonal 1-3: east/west = %.1f"%(east/west))
    fig,ax=plt.subplots(1,3,figsize=(14.2,4.4)); b=ax[0]
    be=2*7.2921e-5/a; c=15.; Le=np.sqrt(c/be); Te=1/np.sqrt(be*c); nn=np.linspace(-8,8,400); kk=nn/a*Le
    cyc=lambda W: W/Te*DAY/(2*np.pi); q=nn>0
    b.plot(nn[q],cyc(kk[q]),color=ORANGE,lw=2.4,label="Kelvin")
    kr=kk[~q]; Rw=[sorted(np.roots([1,0,-(z*z+3),-z]).real)[1] for z in kr]; b.plot(nn[~q],cyc(np.array(Rw)),color=BLUE,lw=2.4,label="Rossby, n = 1"); b.plot(nn,cyc(kk/2+np.sqrt(kk**2/4+1)),color=AQUA,lw=2.4,label="mixed")
    b.fill_between([1,3.2],[1/90]*2,[1/30]*2,color="#d63c32",alpha=.75,lw=0); b.text(3.5,.013,"MJO",color="#d63c32",weight="bold"); b.set(xlim=(-8,8),ylim=(0,.42),xlabel="zonal wavenumber (← west | east →)",ylabel="cycles per day",title="(a) the oscillation off the curves"); b.legend(fontsize=9,loc="upper left")
    b=ax[1]; nn=np.linspace(.8,8,200); kk=nn/a
    for L,cc,l in ((None,INK,"no damping"),(3.6e7,BLUE,"36 000 km"),(1.3e7,ORANGE,"13 000 km")): b.plot(nn,omega(kk,L).real/kk,color=cc,lw=2.3,label=l)
    b.axhline(5,color="#d63c32",ls="--",lw=1.4); b.text(6.0,5.5,"observed 5 m s⁻¹",color="#d63c32",fontsize=9); b.set(ylim=(0,24),xlabel="zonal wavenumber",ylabel="eastward speed (m s⁻¹)",title="(b) speed of the moisture mode"); b.legend(fontsize=9,title="damping length")
    b=ax[2]; m=np.abs(H).max(); b.contourf(np.degrees(x/a),np.arange(T)*.25,H/m,levels=np.linspace(-1,1,13),cmap="BrBG"); lon=np.array([60,60+5*60*DAY/a*180/np.pi]); b.plot(lon,[150,210],color="#d63c32",lw=2.2); b.text(lon[1]+5,203,"5 m s⁻¹",color="#d63c32",weight="bold"); b.set(xlim=(0,359),xlabel="longitude (°)",ylabel="day",title="(c) rain anomaly, noise-driven model"); b.grid(False)
    fig.tight_layout(); save(fig,"fig_gc14_mjo")
