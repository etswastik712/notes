"""GC22: ventilated thermocline (Luyten-Pedlosky-Stommel, 2 moving layers), Munk's abyssal recipe, deformation radius."""
from figlib import *
OM,a=7.292e-5,6.371e6; f=lambda p:2*OM*np.sin(np.radians(p)); be=lambda p:2*OM*np.cos(np.radians(p))/a
g1,g2=.01,.01; HE=300.; W=1e-6; LX=5.5e6; ps,pn,pout=15.,45.,35.
we=lambda p:-W*np.sin(np.pi*(p-ps)/(pn-ps))
def depth(x,p):  # x from the east (m)
    D=-2*f(p)**2/(be(p)*g2)*we(p)*x; H=np.sqrt(HE**2+D)
    if p<pout: r=1-f(p)/f(pout); H=np.sqrt((HE**2+D)/(1+g1/g2*r*r)); return H,r*H
    return H,0.
if __name__=="__main__":
    P=np.linspace(16,44,100); X=np.linspace(0,LX,90); H=np.array([[depth(x,p)[0] for x in X] for p in P]); h1=np.array([[depth(x,p)[1] for x in X] for p in P])
    for p in (20,30,40): print("lat",p,"thermocline depth 1000,5000 km from east: %.0f %.0f, layer 1 there %.0f"%(depth(1e6,p)[0],depth(5e6,p)[0],depth(5e6,p)[1]))
    print("scale D=sqrt(f^2 W L/(beta g')) %.0f m; e-fold cooling 30S subduction 30 m/yr*%.0f"%(np.sqrt(f(30)**2*W*5e6/(be(30)*g2)),W*3.156e7))
    for k in (1e-5,1e-4): print("kappa",k,"w for 1 km scale: %.1e m/s; upwelling over 3.6e14 m2: %.0f Sv"%(k/1000,k/1000*3.6e14/1e6))
    print("Munk power: rho... kappa*rho*N2 integrated: 1e-4*1025*1e-6*3.6e14*3000 = %.2f TW /0.2 = %.1f"%(1e-4*1025*1e-6*3.6e14*3000/1e12,1e-4*1025*1e-6*3.6e14*3000/1e12/.2))
    ph=np.linspace(6,65,100); NHo=np.interp(ph,[0,20,40,65],[9.5,8.5,6.,2.2]); Ld=NHo/np.pi/f(ph)*1.; Ro=np.sqrt(1)*Ld/1e3; Ra=np.full_like(ph,1.)*.012*9e3*1/ f(ph)/1e3/np.pi*3.14/3.14; 
    for p in (10,30,45,60): L=np.interp(p,ph,Ld); print("lat",p,"Ld ocean %.0f km, long Rossby speed %.1f cm/s; cross 6000 km in %.1f yr"%(L/1e3,be(p)*L*L*100,6e6/(be(p)*L*L)/3.156e7))
    fig,ax=plt.subplots(1,3,figsize=(14,4.3)); b=ax[0]; c=b.contourf(-X/1e3,P,H,levels=np.arange(300,1001,50),cmap="Blues"); b.contour(-X/1e3,P,h1,levels=np.arange(50,500,50),colors=ORANGE,linewidths=1.1); b.axhline(pout,color=INK,ls="--",lw=1.2); b.text(-5300,35.6,"light water starts here",fontsize=9); b.set(xlabel="km from the eastern coast",ylabel="latitude (°)",title="(a) depth of the ventilated thermocline"); b.grid(False); fig.colorbar(c,ax=b,label="m"); 
    b=ax[1]; z=np.linspace(1000,4000,200)
    for k,w,cc,l in ((1e-4,1.2e-7,INK,"κ=10⁻⁴, w=1.2×10⁻⁷ m/s"),(1e-5,1.2e-7,BLUE,"κ=10⁻⁵, same upwelling"),(1e-4,0.,ORANGE,"no upwelling")): s=(z-1000)/3000; q=np.exp(-(z-1000)*w/k) if w else 1-s; q=(q-q[-1])/(q[0]-q[-1]); b.plot(1.2+2.8*q,z,color=cc,lw=2.4,label=l)
    b.set(ylim=(4000,1000),xlabel="temperature (°C)",ylabel="depth (m)",title="(b) abyssal recipe"); b.legend(fontsize=9)
    b=ax[2]; b.semilogy(ph,Ro,color=BLUE,lw=2.6,label="ocean: radius (km)"); b.semilogy(ph,be(ph)*Ld**2*100,color=ORANGE,lw=2.4,label="ocean: drift west (cm/s)"); b.semilogy(ph,.0115*9e3/f(ph)/1e3,color=MUTED,lw=2,ls="--",label="atmosphere: radius (km)"); b.set(xlabel="latitude (°)",title="(c) size and speed of eddies",ylim=(.05,1e4)); b.legend(fontsize=9); fig.tight_layout(); save(fig,"fig_gc22_thermocline")
