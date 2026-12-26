"""GC27: Indian Ocean: seasonally gated dipole growth, ENSO capacitor, why the Bay stays warm and wet."""
from figlib import *
from fig_gc26 import run
def dipole(years=1500,seed=3,Rmax=.25,Rmin=-.9,sig=.16,enso=0.,E=None):
    rng=np.random.default_rng(seed); n=years*12; D=np.zeros(n+1); d=.1; x=0.
    for i in range(n):
        for k in range(10):
            m=(i+k*d)%12; g=np.clip(np.cos(2*np.pi*(m-7.7)/12)+.0,0,None); R=Rmin+(Rmax-Rmin)*g**.5; x+=d*(R*x+(enso*E[i] if E is not None else 0))+np.sqrt(d)*sig*rng.normal()
        D[i+1]=x
    return D
if __name__=="__main__":
    T,_=run(years=1500,seed=8,mult=.25); E=T[:-1]
    D0=dipole(); D=dipole(enso=.05,E=E); mm=np.arange(len(D))%12; sd=[D[mm==k].std() for k in range(12)]; print("dipole std by month:",np.round(sd,2)," max month",int(np.argmax(sd)))
    son=np.array([D[i+8:i+11].mean() for i in range(0,len(D)-14,12)]); djf=np.array([E[i+11:i+14].mean() for i in range(0,len(E)-14,12)]); son=son[:len(djf)]; print("corr dipole (Sep-Nov) with ENSO (Dec-Feb): %.2f ; positive dipoles (>1sd) without El Nino: %.0f%%"%(np.corrcoef(son,djf)[0,1],100*np.mean(djf[son>son.std()]<.5)))
    tau=5.; B=np.zeros(len(E)); 
    for i in range(1,len(E)): B[i]=B[i-1]+(.07*E[i-1]-B[i-1]/tau)
    lg=[np.corrcoef(E[:-l] if l else E,B[l:] if l else B)[0,1] for l in range(13)]; print("basin warming lags ENSO by %d months r=%.2f, std %.2f"%(int(np.argmax(lg)),max(lg),B.std()))
    c=np.array([[x[(np.arange(len(E))%12==k)][np.r_[np.nan_to_num(djf>1)]>0].mean() if False else 0 for k in range(2)] for x in (E,B)])
    yr=[i for i,v in enumerate(djf) if v>1.2 and 1<i<len(djf)-3]; comp=lambda x:np.mean([x[12*i:12*i+30] for i in yr],0)
    from gc_seawater import rho
    print("density Bay (S 32,T 29) %.1f, below (S 34.8,T 28.5) %.1f ; Arabian (36.5,28) %.1f below (36.2,25) %.1f"%(rho(32,29),rho(34.8,28.5),rho(36.5,28),rho(36.2,25)))
    g=9.81
    for n,s1,t1,s2,t2,h in (("Bay",32,29,34.8,28.5,20),("Arabian",36.5,28.5,36.4,26.5,40)):
        dr=rho(s2,t2)-rho(s1,t1); en=.5*g*dr*h*h/2; print("  %s: drho %.2f, energy to mix layer %d m into twice its depth: %.0f J/m2; days at u*=.012 (eff .4*rho*u*^3): %.1f"%(n,dr,h,en,en/(.4*1025*.012**3)/86400))
    fig,ax=plt.subplots(1,3,figsize=(13,3.9)); mo=np.arange(12); g_=np.clip(np.cos(2*np.pi*(mo-7.7)/12),0,None)**.5; ax[0].bar(mo,sd,color=ORANGE,label="spread of the dipole (K)"); a2=ax[0].twinx(); a2.plot(mo,-.9+1.15*g_,"o-",color=BLUE); a2.axhline(0,color=BLUE,lw=.7,ls=":"); a2.set_ylabel("growth rate (per month)",color=BLUE); a2.grid(False); ax[0].set_xticks(mo,list("JFMAMJJASOND")); ax[0].set(ylabel="K",title="(a) A dipole allowed to grow only in season")
    t=np.arange(30); ax[1].plot(t,comp(E),color=RED,label="El Niño (Pacific)"); ax[1].plot(t,3*comp(D),color=ORANGE,label="dipole × 3"); ax[1].plot(t,3*comp(B),color=BLUE,label="Indian Ocean basin × 3"); ax[1].axhline(0,color=INK,lw=.6); ax[1].set_xticks(range(0,30,3),list("JAJOJAJOJA")); ax[1].axvline(12,color=MUTED,lw=.7,ls=":"); ax[1].axvline(24,color=MUTED,lw=.7,ls=":"); ax[1].set(xlabel="month, starting in the year El Niño grows",ylabel="K",title="(b) Mean course of strong events"); ax[1].legend(fontsize=8)
    z=np.linspace(0,150,151); f=lambda s,d,h,w:s+d/(1+np.exp(-(z-h)/w)); Sb,Tb=f(32,2.8,20,4),f(29,-7,65,14); Sa,Ta=f(36.5,-.7,60,12),f(28.5,-6,50,14); ax[2].plot(rho(Sb,Tb)-1000,z,color=BLUE,lw=2,label="Bay of Bengal"); ax[2].plot(rho(Sa,Ta)-1000,z,color=ORANGE,lw=2,label="Arabian Sea"); ax[2].plot(rho(34.8,Tb)-1000,z,"--",color=BLUE,lw=1.2,label="Bay, if salt were uniform"); ax[2].set(ylim=(150,0),xlabel="density − 1000 (kg/m³)",ylabel="depth (m)",title="(c) Schematic profiles before the monsoon"); ax[2].legend(fontsize=8); fig.tight_layout(); save(fig,"fig_gc27_indian")
