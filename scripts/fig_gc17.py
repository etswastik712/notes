"""GC17: energy-based (Kraus-Turner type) mixed-layer column.  Heat is conserved to rounding; entrainment limited by m u*^3 and a fraction of convective energy."""
from figlib import *
RHO,CPW,AL,G=1025.,3990.,2.2e-4,9.81; DAY=86400.
def run(days,Qs,Ql,us,T0,dz=1.,dt=3600.,m=1.25,nconv=.2,hd=50.,fixed=None,kz=1e-5,every=24):
    n=len(T0); z=(np.arange(n)+.5)*dz; ze=np.arange(n+1)*dz; T=T0.copy(); I=.58*np.exp(-ze/.35)+.42*np.exp(-ze/23.); I[-1]=0; ab=I[:-1]-I[1:]; out=[]; H0=T.sum(); inn=0.
    for k in range(int(days*DAY/dt)):
        t=k*dt/DAY; qs,ql,u=Qs(t),Ql(t),us(t); c=dt/(RHO*CPW*dz); T+=qs*ab*c; T[0]-=ql*c; inn+=(qs-ql)*c
        f=kz*np.diff(T)/dz*dt/dz; T[:-1]+=f; T[1:]-=f
        if fixed: h=int(fixed/dz); T[:h]=T[:h].mean()
        else:
            cs=np.cumsum(T); h=1; pe0=(T*z).sum()                                     # convective adjustment
            while h<n and cs[h-1]/h<T[h]: h+=1
            T[:h]=cs[h-1]/h; pe=max(RHO*G*AL*((T*z).sum()-pe0)*dz,0.)*-1; rel=abs(pe)
            E=m*RHO*u**3*dt*np.exp(-h*dz/hd)+nconv*rel*np.exp(-h*dz/hd)
            while h<n:                                                              # entrain the next cell if the energy allows
                Tm=(T[0]*h+T[h])/(h+1); need=RHO*G*AL*dz*dz*.5*h*(T[0]-T[h])          # raising PE by mixing cell h into [0,h)
                if need>E:                                                          # partial mixing of the next cell
                    if need>0: a=E/need; d=a*(T[0]-T[h])*h/(h+1); T[h]+=d; T[:h]-=d/h
                    break
                E-=max(need,0); T[:h+1]=Tm; h+=1
        if (k+1)%every==0: out.append((t+dt/DAY,T[0],h*dz,T.copy()))
    print("   heat closure error %.1e K m"%abs((T.sum()-H0-inn)*dz)); return out
if __name__=="__main__":
    yr=365.; w=2*np.pi/yr; n=200; T0=np.maximum(14-.02*np.arange(n),10.)
    Qs=lambda t:170-110*np.cos(w*(t+10)); Ql=lambda t:170+60*np.cos(w*(t-20)); u=lambda t:.0115+.0045*np.cos(w*(t-20))
    S=run(3*yr,Qs,Ql,u,T0); F=run(3*yr,Qs,Ql,u,T0,fixed=50.); s=np.array([[a[1],a[2]] for a in S])[-365:]; f=np.array([a[1] for a in F])[-365:]; print("seasonal: depth %.0f-%.0f m, SST range %.1f K (day of max %d, min %d); fixed 50 m: %.1f K (day of max %d)"%(s[:,1].min(),s[:,1].max(),np.ptp(s[:,0]),s[:,0].argmax(),s[:,0].argmin(),np.ptp(f),f.argmax()))
    # diurnal
    sol=lambda t:max(0,900*np.cos(2*np.pi*(t-.5))); D={}
    for U in (1.5,3.,5.,8.): usw=np.sqrt(1.2e-3*1.2/1025)*U; o=run(1.,sol,lambda t:150.,lambda t:usw,np.full(240,28.),dz=.25,dt=600.,every=1); a=np.array([[q[0],q[1],q[2]] for q in o]); D[U]=a; print("wind",U,"diurnal warming %.2f K, shallowest %.2f m"%(np.ptp(a[:,1]),a[a[:,0]>.4,2].min()))
    # storm: 1-D cooling
    To=np.where(np.arange(150)<30,29.,29-.1*(np.arange(150)-30)); 
    for us_ in (.02,.04): o=run(1.,lambda t:0.,lambda t:300.,lambda t:us_,To,every=24,hd=200.); print("storm u*w",us_,"SST change %.2f, depth %.0f; from surface loss alone %.2f"%(o[-1][1]-29,o[-1][2],-300*DAY/(RHO*CPW*30)))
    h=30.; print("Obukhov/Monin depth 2 m u*^3 /(alpha g Q/(rho cp)):",[round(2*1.25*q**3/(AL*G*150/(RHO*CPW)),1) for q in (.006,.01,.015)])
    fig,ax=plt.subplots(1,3,figsize=(14,4.3)); b=ax[0]; TT=np.array([q[3] for q in S])[-365:].T; c=b.contourf(np.arange(365),np.arange(n)+.5,TT,levels=16,cmap="RdYlBu_r"); b.plot(np.arange(365),s[:,1],color=INK,lw=2.2); b.set(ylim=(150,0),xlabel="day of year",ylabel="depth (m)",title="(a) a year in the upper ocean"); b.grid(False); fig.colorbar(c,ax=b,label="°C")
    b=ax[1]; b.plot(s[:,0],color=BLUE,lw=2.5,label="depth varies"); b.plot(f,color=ORANGE,lw=2,label="fixed 50 m"); b.set(xlabel="day of year",ylabel="surface temperature (°C)",title="(b) what a slab ocean misses"); b.legend(fontsize=9)
    b=ax[2]
    for (U,a),cc in zip(D.items(),(RED,ORANGE,AQUA,BLUE)): b.plot(a[:,0]*24,a[:,1]-28,color=cc,lw=2.3,label=f"{U:g} m s⁻¹")
    b.set(xlabel="hour",ylabel="surface warming (K)",title="(c) one sunny day"); b.legend(fontsize=9,title="wind")
    fig.tight_layout(); save(fig,"fig_gc17_mixed_layer")
