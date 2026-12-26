"""GC30: an ocean eddy under wind: SST-induced stress, relative-wind curl, eddy killing; what a coarse grid sees of a front."""
from figlib import *
rho,ra,Cd,g=1025.,1.2,1.2e-3,9.81
def eddy(A=.2,R=80e3,lat=35.,W=8.,dT=1.,cs=.012,n=201,L=300e3):
    """Gaussian SSH A, SST anomaly dT, wind W eastward; cs: N/m2 per K stress response"""
    f=2*7.292e-5*np.sin(np.radians(lat)); x=np.linspace(-L,L,n); X,Y=np.meshgrid(x,x); h=A*np.exp(-(X**2+Y**2)/(2*R*R)); u=-g/f*np.gradient(h,x,axis=0); v=g/f*np.gradient(h,x,axis=1); T=dT*np.exp(-(X**2+Y**2)/(2*R*R))
    ur,vr=W-u,-v; s=np.hypot(ur,vr); tx,ty=ra*Cd*s*ur,ra*Cd*s*vr; tT=cs*T; curl=lambda a,b:np.gradient(b,x,axis=1)-np.gradient(a,x,axis=0); wc=curl(tx,ty)/(rho*f); wT=curl(tT,0*tT)/(rho*f); return dict(x=x,h=h,u=u,v=v,T=T,tx=tx,ty=ty,tT=tT,wc=wc,wT=wT,f=f)
if __name__=="__main__":
    e=eddy(); dx=e['x'][1]-e['x'][0]; sp=np.hypot(e['u'],e['v']).max(); print("max speed %.2f m/s; background stress %.3f"%(sp,ra*Cd*64)); DAY=86400
    print("Ekman velocity at centre from currents %.1f cm/day (%.0f m/yr); max from SST %.1f cm/day; ratio of max |w| %.2f"%(e['wc'][100,100]*DAY*100,e['wc'][100,100]*DAY*365,e['wT'].max()*DAY*100,e['wT'].max()/abs(e['wc']).max()))
    P=((e['tx']-ra*Cd*64)*e['u']+e['ty']*e['v']).sum()*dx*dx; H=400.; KE=.5*rho*H*(e['u']**2+e['v']**2).sum()*dx*dx; Ld=35e3; PE=KE*0+.5*rho*g*g/(.02)*(e['h']**2).sum()*dx*dx; print("wind work on eddy %.2e W, KE %.2e J, APE(g'=.02) %.2e J: KE alone %.0f days, total energy e-fold %.0f days"%(P,KE,PE,-KE/P/DAY,-(KE+PE)/P/DAY))
    print("stress change per K at 5,10 m/s for 0.3 m/s per K: %.4f, %.4f"%tuple(2*ra*Cd*w*.3 for w in (5,10)))
    x=np.linspace(-600e3,600e3,2401); F=lambda W:-4*np.tanh(x/W)   # SST falls 8 K northward
    out=[]
    for G in (0,25e3,100e3,250e3):
        T=F(40e3); 
        if G: k=np.exp(-(np.arange(-1200,1201)*(x[1]-x[0]))**2/(2*(G/2)**2)); k/=k.sum(); T=np.convolve(np.pad(T,1200,mode="edge"),k,mode="valid")
        lap=np.gradient(np.gradient(T,x),x); out.append((G,T,-lap)); 
    b=max(abs(out[0][2])); print("peak forcing of convergence vs grid (km):",[(int(G/1e3),round(max(l)/b,2)) for G,_,l in out])
    fig,ax=plt.subplots(1,3,figsize=(13,3.9)); X=e['x']/1e3
    for a_,w,t in ((ax[0],e['wc'],"(a) Upwelling because the wind feels the current"),(ax[1],e['wT'],"(b) … because it feels the temperature")):
        m=abs(e['wc']).max()*DAY*100; c=a_.contourf(X,X,w*DAY*100,levels=np.linspace(-m,m,21),cmap="RdBu_r",extend="both"); a_.contour(X,X,e['h'],levels=[.05,.1,.15],colors=INK,linewidths=.7); a_.set_title(t); a_.set(xlabel="km",ylabel="km"); a_.grid(False); fig.colorbar(c,ax=a_,shrink=.85,label="cm per day"); a_.annotate("",xy=(-150,-240),xytext=(-260,-240),arrowprops=dict(arrowstyle="->",lw=2)); a_.text(-255,-225,"wind",fontsize=9)
    for (G,T,l),c in zip(out,(INK,BLUE,ORANGE,RED)): ax[2].plot(x/1e3,l/b,color=c,lw=2,label="front as it is" if not G else "seen by a %d km grid"%(G/1e3))
    ax[2].axhline(0,color=INK,lw=.6); ax[2].set(xlabel="km across the front (warm side left)",ylabel="tendency to converge (relative)",title="(c) What grid size does to the Gulf Stream",xlim=(-300,300)); ax[2].legend(fontsize=8); fig.tight_layout(); save(fig,"fig_gc30_mesoscale")
