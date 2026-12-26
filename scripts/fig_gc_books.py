"""Figures for the 'From the books' sections: GC01 ice line, GC11 thermostat, GC22 demon, GC25 Lorenz 1984."""
from figlib import *
import gc_book_numbers as N
def ice():
    A,B,Ts,al,bt=211.1,1.55,-10.,.4,.7; Is=A+B*Ts; x=np.linspace(0,1,2001); s=1-.241*(3*x*x-1); m=(bt-al)*(1.241*x-.241*x**3)+al; Q=lambda k:(1+k)*Is/(s*.55+k*m); lat=np.degrees(np.arcsin(x))
    f,ax=plt.subplots(1,2,figsize=(11.5,4.2)); 
    for k,c,l in ((0,MUTED,"no transport"),(.5,AQUA,"C/B = 0.5"),(1.99,BLUE,"C/B = 1.99 (today)"),(4,ORANGE,"C/B = 4")):
        q=Q(k); st=np.gradient(q,x)>0; ax[0].plot(q,lat,color=c,lw=1.1,ls="--"); ax[0].plot(np.where(st,q,np.nan),lat,color=c,lw=2.8,label=l)
    ax[0].axvline(344,color=INK,lw=.8); ax[0].text(346,4,"today's Sun",fontsize=9); ax[0].set(xlim=(270,460),ylim=(0,90),xlabel="mean sunshine Q (W m$^{-2}$)",ylabel="latitude of the ice line (°)",title="thick: stable, dashed: unstable"); ax[0].legend(fontsize=8.5,loc="lower right",framealpha=1,frameon=True,edgecolor="none")
    ks=np.linspace(0.05,5,200); j=np.argmin(abs(x-.95)); mg=[100*(1-Q(k).min()/Q(k)[j]) for k in ks]; ax[1].plot(ks,mg,color=BLUE,lw=2.6); mk=100*(1-Q(1.99).min()/Q(1.99)[j]); ax[1].plot([1.99],[mk],"o",color=ORANGE,ms=8); ax[1].annotate("today: %.1f %%"%mk,(1.99,mk),(2.3,12),arrowprops=dict(arrowstyle="-",color=MUTED)); ax[1].set(xlabel="strength of heat transport, C/B",ylabel="weakening of the Sun that is survived (%)",title="starting from ice at 72°",ylim=(0,50)); 
    f.tight_layout(); f.savefig(os.path.join(OUT,"fig_gc01b_ice_line.png"),dpi=200); print("ice margin",mk)
def therm():
    b=np.linspace(0,10,600); y=np.maximum(np.sqrt(np.maximum(b,1e-9))-1,0); bb=np.maximum(b,1e-9); T1=32-12*y*y/bb; T2=32-12*y/(1+y); f,ax=plt.subplots(1,3,figsize=(13,3.9))
    ax[0].plot(b,T1,color=ORANGE,lw=2.6,label="west"); ax[0].plot(b,T2,color=BLUE,lw=2.6,label="east"); ax[0].plot([1,10],[32,32],ls="--",color=MUTED,lw=1.2,label="no contrast (unstable)")
    for q in (.8,1.2,2,4,8): t=N.sl(q); ax[0].plot([q,q],[32+12*t[0],32+12*t[1]],"o",ms=5,color=INK)
    ax[0].set(xlabel=r"$\beta$ (ocean cooling : heating by the sky)",ylabel="temperature (°C)",title="points: integrated equations"); ax[0].legend(fontsize=9,loc="lower left")
    ax[1].plot(b,T1-T2,color=INK,lw=2.6); ax[1].axhline(3,color=MUTED,lw=.8,ls="--"); ax[1].set(xlabel=r"$\beta$",ylabel="west − east (K)",title="never more than a quarter of 12 K",ylim=(0,3.4))
    d1=np.where(b>1,1/np.sqrt(bb),1); d2=np.where(b>1,.5/np.sqrt(bb),1); ax[2].plot(b,d1,color=ORANGE,lw=2.6,label="west"); ax[2].plot(np.where(b>1,b,np.nan),d2,color=BLUE,lw=2.6,label="east"); ax[2].set(xlabel=r"$\beta$",ylabel="K per K of forcing",title="warming while deep water stays cold",ylim=(0,1.1)); ax[2].legend(fontsize=9)
    f.tight_layout(); f.savefig(os.path.join(OUT,"fig_gc11b_thermostat.png"),dpi=200)
def demon():
    t=np.linspace(0,2,1461); f,ax=plt.subplots(1,2,figsize=(12,4.2),gridspec_kw=dict(width_ratios=[1.7,1])); ax[0].plot(t*12,N.hm(t),color=INK,lw=3); w=40.
    for d in range(30,270,6):
        t0=d/365.; tt=np.linspace(t0,2,900); z=N.hm(t0)+w*(tt-t0)
        if (N.hm(t0+1/365.)-N.hm(t0))*365>=w: continue
        c=np.where(z[5:]<N.hm(tt)[5:]-1e-6)[0]; 
        if len(c): k=c[0]+5; ax[0].plot(tt[:k]*12,z[:k],color=ORANGE,lw=.9)
        else: ax[0].plot(tt*12,z,color=BLUE,lw=1.6)
    ax[0].set(ylim=(230,0),xlim=(0,24),xlabel="months from 1 January",ylabel="depth (m)",title="orange: caught next winter, blue: gone for good"); ws=np.arange(10,125,5.); n=[]
    for we in ws:
        k=0
        for d in range(365):
            t0=1+d/365.; tt=t0+np.arange(1,366)/365.; k+=((N.hm(t0+1/365.)-N.hm(t0))*365<we) and np.all(N.hm(t0)+we*(tt-t0)>=N.hm(tt)-1e-9)
        n.append(k)
    ax[1].plot(ws,n,color=BLUE,lw=2.6); ax[1].set(xlabel="pumping speed (m per year)",ylabel="window of escape (days)",title="a few weeks a year",ylim=(0,60)); f.tight_layout(); f.savefig(os.path.join(OUT,"fig_gc22b_demon.png"),dpi=200)
def l84():
    f,ax=plt.subplots(1,3,figsize=(13,3.9)); 
    for a,F,ti in ((ax[0],6.,"constant summer, F = 6"),(ax[1],8.,"constant winter, F = 8")):
        for x0,c in (((2.4,1.,0),BLUE),((1.,0,0),ORANGE)):
            o=N.L84(F,x0=x0,T=200)[-2400:]; a.plot(np.arange(2400)/60*5/30.4,o[:,0],color=c,lw=1.3)
        a.set(xlabel="months (1 unit = 5 days)",ylabel="westerlies X",title=ti,ylim=(-1.2,2.9))
    yr=73.; m=int(yr*60); o=N.L84(0,T=yr*60,Fv=lambda t:7+2*np.cos(2*np.pi*t/yr)); s=np.array([o[j*m+int(.375*m):j*m+int(.625*m),0].std() for j in range(60)]); q=s<.3; ax[2].bar(np.arange(60)+1,s,color=[BLUE if z else ORANGE for z in q],width=.8); ax[2].set(xlabel="summer number",ylabel="standard deviation of X",title="60 summers in a row, no external cause"); print("quiet summers",q.sum(),np.where(q)[0]+1); f.tight_layout(); f.savefig(os.path.join(OUT,"fig_gc25b_lorenz84.png"),dpi=200)
if __name__=="__main__": ice(); therm(); demon(); l84()
