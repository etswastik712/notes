"""GC32: sampling an eddying ocean, accuracy against signals, and how far ahead different parts can be forecast."""
from figlib import *
import os
def field(rng,n=256,L=6000e3,eddy=.7,le=90e3,big=.25,lb=1500e3):
    k=np.fft.fftfreq(n,L/n)*2*np.pi; K=np.hypot(*np.meshgrid(k,k)); f=0
    for s,l in ((eddy,le),(big,lb)): z=np.fft.ifft2(np.fft.fft2(rng.normal(size=(n,n)))*np.exp(-(K*l)**2/4)).real; f=f+s*z/z.std()
    return f
if __name__=="__main__":
    rng=np.random.default_rng(3); n=256; res=[]
    for N in (20,60,200,600,2000): 
        e=[]
        for t in range(120): F=field(rng) if t%12==0 else np.roll(F,rng.integers(0,n,2),(0,1)); i=rng.integers(0,n,(2,N)); e.append(F[i[0],i[1]].mean()-F.mean())
        res.append((N,np.std(e))); print("%4d profiles in 6000x6000 km (one per %d km): error of the mean %.3f K; as heat 0-700 m %.1e J/m2 = %.1f W/m2 over one year, %.2f over ten"%(N,6000/np.sqrt(N),res[-1][1],res[-1][1]*700*4.1e6,res[-1][1]*700*4.1e6/3.156e7,res[-1][1]*700*4.1e6/3.156e8))
    A=3.6e14; print("Argo 4000 floats: one per %.0f km; EEI .87 W/m2 over Earth = %.1f ZJ/yr = %.2f W/m2 of ocean; warming 0-2000 m %.4f K/yr"%(np.sqrt(A/4000)/1e3,.87*5.1e14*3.156e7/1e21,.87*.9*5.1e14/A,.87*.9*5.1e14*3.156e7/(A*2000*4.1e6))); print("5 W/m2 bias = %.0f x EEI; grid cells: atmosphere 100 km -> 10 km costs %d x"%(5/.87,10**3))
    d=np.logspace(-1,3.2,200); sk=lambda s0,sat,rate:None
    E0=.02; g=.38; er=E0*np.exp(g*d); w=np.sqrt(np.maximum(0,1-2*(er/(1+er))**2*1.0)); w=1/(1+(E0*np.exp(g*d))**2)
    mjo=np.exp(-(d/27)**2); sst=np.exp(-d/(17.6*30)); 
    from fig_gc26 import skill
    s,_,_=skill(6,mult=.25); en=np.interp(d,np.r_[0,np.arange(1,13)*30.4],np.r_[1,s],right=np.nan)
    for nme,c in (("weather",w),("MJO",mjo),("SST anomaly, large patch",sst)): print(nme,"skill .5 at %.0f days"%d[np.argmax(c<.5)])
    fig,ax=plt.subplots(1,3,figsize=(13,3.9)); r=np.array(res); ax[0].loglog(r[:,0],r[:,1],"o-",color=BLUE,lw=2); ax[0].loglog(r[:,0],.72/np.sqrt(r[:,0]),"--",color=MUTED,label=r"$1/\sqrt{N}$"); ax[0].axhline(.07,color=RED,ls=":"); ax[0].text(120,.076,"ten years of warming, 0–700 m",fontsize=8,color=RED); ax[0].set(xlabel="profiles in 6000 km × 6000 km",ylabel="error of the mean (K)",title="(a) Sampling a sea full of eddies"); ax[0].legend(fontsize=8)
    items=[("solar heating",168),("evaporation",86),("best single flux estimates ±",15),("target bias",5),("Earth's imbalance",.87),("its change per decade",.3)]; ax[1].barh([i[0] for i in items][::-1],[i[1] for i in items][::-1],color=[BLUE,RED,ORANGE,ORANGE,AQUA,AQUA][::1]); ax[1].set_xscale("log"); ax[1].set(xlabel="W/m²",title="(b) What must be measured how well")
    ax[2].semilogx(d,w,color=INK,lw=2,label="weather"); ax[2].semilogx(d,mjo,color=ORANGE,lw=2,label="MJO"); ax[2].semilogx(d,en,color=RED,lw=2,label="El Niño, from July"); ax[2].semilogx(d,sst,color=BLUE,lw=2,label="large SST anomaly"); ax[2].axvspan(3000/2,1700,alpha=0); ax[2].set(xlabel="days ahead",ylabel="skill",title="(c) How far can one see?",ylim=(0,1.03)); ax[2].legend(fontsize=8); fig.tight_layout(); save(fig,"fig_gc32_observing")
