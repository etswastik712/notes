"""GC31: scaling of circulation under warming; wet-get-wetter; what 40 years of noise does to a trend."""
from figlib import *
def EP(l): return 1.0*np.exp(-((abs(l)-22)/11)**2)*1.7-4.2*np.exp(-((l-6)/6)**2)-1.1*np.exp(-((abs(l)-50)/11)**2)+.0
if __name__=="__main__":
    for dT in (1,2,3): q=np.exp(.07*dT); P=1+.02*dT; print("%d K: vapour +%.0f%%, rain +%.0f%%, overturning %.0f%%, residence time %.1f -> %.1f days"%(dT,100*(q-1),100*(P-1),100*(P/q-1),8.5,8.5*q/P))
    l=np.linspace(-70,70,561); w=np.cos(np.radians(l)); e=EP(l); e=e-np.sum(e*w)/w.sum(); print("E-P extremes %.1f, %.1f mm/day; with 3 K: %.1f, %.1f"%(e.max(),e.min(),e.max()*1.21,e.min()*1.21))
    a=6.371e6; F=np.cumsum(e*w)*np.radians(l[1]-l[0])*2*np.pi*a*a*1e-3/86400*1e3*2.5e6/1e15; 
    from math import sqrt
    for T,s in ((20,.7),(40,.7),(60,.7)): r=.2; rng=np.random.default_rng(1); S=[]; 
    for T in (20,30,40,60):
        S=[]; 
        for i in range(0): pass
        E=np.random.default_rng(T).normal(size=(3000,T))*.8; t=np.arange(T)-np.arange(T).mean(); S=(E@t)/(t@t)*10; print("edge of Hadley cell, yearly scatter 0.8 deg: %d yr trend uncertainty (1 sd) %.2f deg/decade"%(T,S.std()))
    print("jet tug of war (Eady growth ~ dT/dy / N): low gradient -10%%, upper gradient +10%%, N +5%%: low %.1f%%, high %.1f%%, mean %.1f%%"%(100*(.9/1.05-1),100*(1.1/1.05-1),100*(1/1.05-1)))
    fig,ax=plt.subplots(1,3,figsize=(13,3.9)); d=np.linspace(0,4,50); ax[0].plot(d,100*(np.exp(.07*d)-1),color=BLUE,lw=2.4,label="water vapour"); ax[0].plot(d,2*d,color=AQUA,lw=2.4,label="global rain"); ax[0].plot(d,100*((1+.02*d)/np.exp(.07*d)-1),color=RED,lw=2.4,label="mass overturned by convection"); ax[0].axhline(0,color=INK,lw=.6); ax[0].set(xlabel="warming (K)",ylabel="change (%)",title="(a) More vapour, slower machine"); ax[0].legend(fontsize=8)
    ax[1].plot(l,e,color=INK,lw=2,label="today (idealised)"); ax[1].plot(l,e*1.21,color=RED,lw=2,label="+3 K, winds unchanged"); ax[1].fill_between(l,e,e*1.21,color=RED,alpha=.2); ax[1].axhline(0,color=INK,lw=.6); ax[1].set(xlabel="latitude",ylabel="evaporation − rain (mm/day)",title="(b) Same winds, more to carry"); ax[1].legend(fontsize=8)
    rg=np.random.default_rng(7); y=np.arange(2000,2020)
    for i,c in enumerate((BLUE,ORANGE,VIOLET)): s=.035*(y-2000)+rg.normal(size=len(y))*.8; p=np.polyfit(y,s,1); ax[2].plot(y,s+4*i,color=c,lw=.8); ax[2].plot(y,np.polyval(p,y)+4*i,color=c,lw=2.4,label="fitted %.2f° per decade"%(10*p[0]))
    ax[2].set_yticks([]); ax[2].set(title="(c) One true trend (0.35° per decade), 20 years",xlabel="year"); ax[2].legend(fontsize=8,loc="upper left"); ax[2].set_ylim(-2.5,15); fig.tight_layout(); save(fig,"fig_gc31_warming")
