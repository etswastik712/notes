"""GC29: teleconnections: steady linear barotropic response on the sphere, rays, and how many winters it takes to see them."""
from figlib import *
a,Om=6.371e6,7.292e-5; DAY=86400.
def wind(lat,jet=30.,lat0=32.,wid=13.): p=np.radians(lat); return 15*np.cos(p)*0+jet*(np.exp(-((lat-lat0)/wid)**2)+.85*np.exp(-((lat+38)/14)**2))+10*np.exp(-((lat-55)/14)**2)-4*np.exp(-(lat/12)**2)
def solve(lon0=190.,lat0=20.,r=1/(12*DAY),amp=-2.5e-11,U=wind,n=181,M=18,wx=25.,wy=9.):
    lat=np.linspace(-89,89,n); p=np.radians(lat); c=np.cos(p); d=p[1]-p[0]; u=U(lat); zb=-np.gradient(u*c,d)/(a*c); q=np.gradient(zb+2*Om*np.sin(p),d)/a
    lon=np.arange(0,360,3.); dl=(lon-lon0+180)%360-180; F=amp*np.exp(-(dl/wx)**2)[None,:]*np.exp(-((lat-lat0)/wy)**2)[:,None]; F=F-F.mean(1,keepdims=True); Fh=np.fft.rfft(F,axis=1); P=np.zeros_like(Fh)
    ch=np.cos(p[:-1]+d/2)
    for m in range(1,M+1):
        L=np.zeros((n,n)); i=np.arange(1,n-1); L[i,i-1]=ch[i-1]/(c[i]*d*d); L[i,i+1]=ch[i]/(c[i]*d*d); L[i,i]=-(ch[i-1]+ch[i])/(c[i]*d*d)-m*m/c[i]**2; L/=a*a; k=1j*m/(a*c)
        A=(k*u+r)[:,None]*L+np.diag(k*q)-2e16*0*L; A[0]=0;A[-1]=0; A[0,0]=A[-1,-1]=1; b=Fh[:,m].copy(); b[0]=b[-1]=0; P[:,m]=np.linalg.solve(A,b)
    return lat,lon,np.fft.irfft(P,len(lon),axis=1)
def Ks(lat,U=wind):
    p=np.radians(lat); d=1e-4; f=lambda x:(-np.gradient(U(np.degrees(x))*np.cos(x),x)/(a*np.cos(x))); z=f(np.linspace(p.min(),p.max(),2001)); X=np.linspace(p.min(),p.max(),2001); q=np.gradient(z+2*Om*np.sin(X),X)/a; bm=np.interp(p,X,q)*np.cos(p); um=U(lat)/np.cos(p); return np.where(um>0,a*np.sqrt(np.maximum(bm,0)/np.maximum(um,1e-6)),np.nan)
def ray(k,lon0=190.,lat0=20.,up=1,days=20,dt=.05,U=wind):
    lat=np.linspace(-80,80,1601); K=Ks(lat,U); x,y=np.radians(lon0),lat0; s=up; out=[(lon0,lat0)]
    for i in range(int(days/dt)):
        ks=np.interp(y,lat,np.nan_to_num(K,nan=99.)); u=U(np.array([y]))[0]/np.cos(np.radians(y))
        if ks>40 or u<1: break
        l2=ks*ks-k*k
        if l2<=0: s=-s; y+=s*.4; continue
        l=np.sqrt(l2); cg=2*u*k/ks**2; x+=cg*k/a*dt*DAY; y+=np.degrees(s*cg*l*np.cos(np.radians(y))/a*dt*DAY*np.cos(np.radians(y))/np.cos(np.radians(y))); out.append((np.degrees(x),y))
        if abs(y)>78: break
    return np.array(out)
if __name__=="__main__":
    lat,lon,psi=solve(); f=2*Om*np.sin(np.radians(lat)); z=psi*2*Om*np.sin(np.radians(45))/9.81
    nh=lat>30; j=np.unravel_index(np.argmin(np.where(nh[:,None],z,9e9)),z.shape); print("height anomalies: low %.0f m at %dN %dE; high north of 45N: %.0f m"%(z[j],lat[j[0]],lon[j[1]],z[lat>45].max())); jj=np.unravel_index(np.argmax(np.where((lat>45)[:,None],z,-9e9)),z.shape); print("  high at %dN %dE"%(lat[jj[0]],lon[jj[1]])); print("  30N 280E: %.0f m, 20N 190E: %.0f m"%(z[np.argmin(abs(lat-30)),np.argmin(abs(lon-280))],z[np.argmin(abs(lat-20)),np.argmin(abs(lon-190))]))
    print("Ks at 20,30,40,50,60N:",Ks(np.array([20.,30,40,50,60])).round(1))
    for k in (1,2,3,4,5): R=ray(k); print("ray k=%d: turns at %.0fN, after %d steps ends %dE %.0fN, reaches 50N after %s days"%(k,R[:,1].max(),len(R),R[-1,0],R[-1,1],("%.1f"%(np.argmax(R[:,1]>50)*.05) if (R[:,1]>50).any() else "-")))
    for L in (150,190,230): z2=solve(lon0=L)[2]*2*Om*np.sin(np.pi/4)/9.81; print("source %dE: height over 55N 250E %.0f m, 30N 280E %.0f m; pattern corr with 190E, NH: %.2f"%(L,z2[np.argmin(abs(lat-55)),np.argmin(abs(lon-250))],z2[np.argmin(abs(lat-30)),np.argmin(abs(lon-280))],np.corrcoef(z2[lat>25].ravel(),z[lat>25].ravel())[0,1]))
    rng=np.random.default_rng(2)
    for s in (.3,.5,.8,1.2): n=np.arange(3,400); need=n[np.argmax(s*np.sqrt(n)>2.8)]; print("signal/noise %.1f: %d events for 80%% chance to see it at 95%%; single winter has the 'right' sign %.0f%%"%(s,need,100*np.mean(rng.normal(size=100000)<s)))
    fig=plt.figure(figsize=(13,4.1)); ax=fig.add_axes([.05,.14,.55,.74]); m=np.nanmax(abs(z)); c=ax.contourf(lon,lat,z,levels=np.linspace(-m,m,21),cmap="RdBu_r"); ax.contour(lon,lat,z,levels=np.linspace(-m,m,21)[[2,4,6,8,12,14,16,18]],colors=INK,linewidths=.4)
    for k in (2,3,4): R=ray(k); ax.plot(R[:,0]%360,R[:,1],".",ms=1.6,color=VIOLET)
    ax.plot(190,20,"*",ms=13,color=INK); ax.set(ylim=(-20,85),xlabel="longitude (°E)",ylabel="latitude",title="(a) Response of the upper air to heating at the date line (m); dots: wave rays"); ax.grid(False); fig.colorbar(c,ax=ax,shrink=.85,pad=.01)
    b=fig.add_axes([.68,.14,.29,.74]); s=np.linspace(.15,1.5,100); b.semilogy(s,(2.8/s)**2,color=BLUE,lw=2.4); b.set(xlabel="signal / spread of single winters",ylabel="number of events needed",title="(b) When is a pattern real?")
    for v,t in ((.3,"rain in Europe"),(.6,"Aleutian Low"),(1.2,"rain in Indonesia")): b.plot(v,(2.8/v)**2,"o",color=RED); b.annotate(t,(v,(2.8/v)**2),xytext=(6,5),textcoords="offset points",fontsize=8.5)
    save(fig,"fig_gc29_teleconnections")
