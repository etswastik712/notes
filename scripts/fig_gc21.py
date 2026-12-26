"""GC21: one gyre, three physics: f-plane Stommel, beta-plane Stommel, Munk.  r lap(psi) + beta psi_x - A lap^2(psi) = curl(tau)/rho  (psi: m3/s, v H = psi_x)"""
from figlib import *
import scipy.sparse as sp, scipy.sparse.linalg as sl
RHO,LX,LY,TAU=1025.,6e6,3e6,.1
def solve(beta,r=0.,A=0.,nx=361,ny=91,noslip=True):
    dx,dy=LX/(nx-1),LY/(ny-1); m,n=nx-2,ny-2; y=np.linspace(0,LY,ny); curl=-TAU*np.pi/LY*np.sin(np.pi*y/LY)      # tau_x=-TAU cos(pi y/L): easterlies in the south
    I=sp.identity; D2=lambda k,h:sp.diags([1,-2,1],[-1,0,1],(k,k))/h**2
    Lap=sp.kron(D2(m,dx),I(n))+sp.kron(I(m),D2(n,dy)); Dx=sp.kron(sp.diags([-1,1],[-1,1],(m,m))/(2*dx),I(n)); M=r*Lap+beta*Dx
    if A:
        c=1. if noslip else -1.; e=np.zeros(m); e[[0,-1]]=c/dx**4*1.; e2=np.zeros(n); e2[[0,-1]]=-1./dy**4*0
        D4=lambda k,h:sp.diags([1,-4,6,-4,1],[-2,-1,0,1,2],(k,k))/h**4
        X4=D4(m,dx)+sp.diags(e); Y4=D4(n,dy)+sp.diags(np.r_[-1./dy**4,np.zeros(n-2),-1./dy**4])                 # no slip at x-walls, free slip at y-walls
        M=M-A*(sp.kron(X4,I(n))+2*sp.kron(D2(m,dx),I(n))@sp.kron(I(m),D2(n,dy))+sp.kron(I(m),Y4))
    b=np.tile(curl[1:-1]/RHO,m); s=sl.spsolve(M.tocsc(),b).reshape(m,n); P=np.zeros((nx,ny)); P[1:-1,1:-1]=s; return np.linspace(0,LX,nx),y,P
beta=2.0e-11; r=1e-6; A=2e4
if __name__=="__main__":
    sv=TAU*np.pi/LY/RHO/beta*LX/1e6; print("Sverdrup transport %.1f Sv; interior v*H=%.2f m2/s; widths: Stommel r/beta=%.0f km, Munk (A/beta)^(1/3)=%.0f km, full 2pi/sqrt3 %.0f km, inertial sqrt(U/beta) U=.03: %.0f km"%(sv,TAU*np.pi/LY/RHO/beta,r/beta/1e3,(A/beta)**(1/3)/1e3,3.63*(A/beta)**(1/3)/1e3,(.03/beta)**.5/1e3))
    R=[solve(0.,r),solve(beta,r),solve(beta,0.,A)]
    for n,(x,y,P) in zip(("f-plane","Stommel","Munk"),R):
        k=np.unravel_index(abs(P).argmax(),P.shape); print("%-8s max |psi| %.1f Sv at x=%.0f km; psi at 0.3 L mid %.1f (Sverdrup %.1f)"%(n,abs(P).max()/1e6,x[k[0]]/1e3,-P[len(x)*3//10,len(y)//2]/1e6,sv*.7))
    # Stommel analytic check
    x,y,P=R[1]; a=np.pi/LY; d=np.sqrt((beta/2/r)**2+a*a); l1,l2=-beta/2/r+d,-beta/2/r-d; F=TAU*np.pi/LY/RHO/r; p=(1-np.exp(l2*LX))/(np.exp(l1*LX)-np.exp(l2*LX)); an=F/a/a*(1-p*np.exp(l1*x)-(1-p)*np.exp(l2*x)); print("Stommel numeric vs analytic rel. error %.1e"%(abs(P[:,len(y)//2]-an).max()/abs(an).max()))
    fig,ax=plt.subplots(1,4,figsize=(15,3.9)); 
    for b,(x,y,P),t in zip(ax,R,("(a) without $\\beta$","(b) with $\\beta$, bottom drag","(c) with $\\beta$, side friction")): lv=np.arange(2.5,60,2.5) if t[1]!="a" else 10; b.contour(x/1e3,y/1e3,abs(P.T)/1e6,levels=lv,colors=BLUE,linewidths=1.2); b.set(xlabel="km from the western coast",ylabel="km",title=t); b.grid(False)
    b=ax[3]; H=800.
    for (x,y,P),c,l in ((R[1],BLUE,"bottom drag"),(R[2],ORANGE,"side friction")): b.plot(x/1e3,np.gradient(P[:,len(y)//2],x)/H*-1*-1,color=c,lw=2.3,label=l)
    b.axhline(0,color=INK,lw=.8); b.set(xlim=(0,600),xlabel="km from the western coast",ylabel="northward current (m s⁻¹)",title="(d) the boundary current"); b.legend(fontsize=9); fig.tight_layout(); save(fig,"fig_gc21_gyres")
