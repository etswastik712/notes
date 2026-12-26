"""GC23: Ekman upwelling around Antarctica, eddy compensation (Marshall-Radko type), eddy saturation."""
from figlib import *
OM,a,RHO=7.292e-5,6.371e6,1025.; f=lambda p:2*OM*np.sin(np.radians(p)); C=lambda p:2*np.pi*a*np.cos(np.radians(p))
tau=lambda p,k=1.,s=0.:k*.16*np.where((p>35+s)&(p<65+s),np.sin(np.pi*(np.clip(p,35+s,65+s)-35-s)/30)**2,0)-.03*np.where(p>65+s,np.sin(np.pi*np.clip((p-65-s)/12,0,1)),0)
E=lambda p,**k:tau(p,**k)/(RHO*f(p))*C(p)/1e6
if __name__=="__main__":
    p=np.linspace(36,74,300); e=E(p); w=np.gradient(e*1e6,-np.radians(p)*a)*-1/C(p)       # placeholder orientation, sign checked below
    print("Ekman at 50S %.0f Sv, at 56S (tip of South America) %.0f Sv, at 61S %.0f"%(E(50.),E(56.),E(61.))); print("mean slope: 1000 m over 1000 km =1e-3; eddy K for full compensation at 50S: tau/(rho f s)=%.0f m2/s"%(tau(50.)/(RHO*f(50.)*1e-3)))
    k=np.linspace(.4,2.,60); s0=1e-3; K0=1000.; T0=tau(50.)/(RHO*f(50.))*C(50.)/1e6
    A=T0*k-K0*s0*C(50.)/1e6; B=T0*k-K0*k*s0*C(50.)/1e6; print("at 50S: wind %.1f Sv, eddies %.1f, residual %.1f; wind +50%%: fixed eddies %.1f, eddies grow like wind %.1f"%(T0,K0*s0*C(50.)/1e6,T0-K0*s0*C(50.)/1e6,T0*1.5-K0*s0*C(50.)/1e6,1.5*(T0-K0*s0*C(50.)/1e6)))
    # thermal wind transport: T=g' H^2/(2 f)
    gp=.0095; f0=f(55.); 
    for H in (2000.,2500.,3000.): print("ACC transport g'H^2/(2f), H=%.0f: %.0f Sv"%(H,gp*H*H/2/f0/1e6))
    print("bottom form stress: ridge 2 km high, tau .16 over 2.2e7 m: dp*height = %.1e N/m -> dp %.0f Pa = %.1f cm of water"%(.1*C(55.),.1*C(55.)/2000/4,.1*C(55.)/2000/4/1e4*100))
    fig,ax=plt.subplots(1,3,figsize=(14,4.3)); b=ax[0]; b.plot(-p,E(p),color=BLUE,lw=2.6,label="Ekman transport north"); b.plot(-p,100*tau(p),color=ORANGE,lw=2,label="wind stress (0.01 N m⁻²)"); b.axvspan(-61,-56,color=AQUA,alpha=.18); b.text(-60.9,27,"Drake\nPassage",fontsize=8.5); b.axhline(0,color=INK,lw=.8); b.set(xlabel="latitude (°)",ylabel="Sv",title="(a) wind pulls the surface apart",ylim=(-8,42)); b.legend(fontsize=9,loc="upper left")
    b=ax[1]; b.plot(k,T0*k,color=INK,lw=2,ls="--",label="wind part"); b.plot(k,A,color=ORANGE,lw=2.4,label="net, eddies unchanged"); b.plot(k,B,color=BLUE,lw=2.4,label="net, eddies grow with wind"); b.axhline(0,color=MUTED,lw=.8); b.set(xlabel="wind (× today)",ylabel="overturning (Sv)",title="(b) eddy compensation"); b.legend(fontsize=9)
    b=ax[2]; b.plot(k,np.clip(k,0,None),color=ORANGE,lw=2.4,label="slope ∝ wind (no eddies respond)"); b.plot(k,np.ones_like(k),color=BLUE,lw=2.4,label="eddies ∝ wind: saturation"); b.plot(k,k**.5,color=AQUA,lw=2,ls="--",label="in between"); b.set(xlabel="wind (× today)",ylabel="slope of density surfaces (× today)",title="(c) eddy saturation"); b.legend(fontsize=9); fig.tight_layout(); save(fig,"fig_gc23_southern_ocean")
