"""Bulk air-sea fluxes with Monin-Obukhov stability (COARE-3.0-like roughness and thermal roughness), used by GC15, GC16, GC20.  Lengths in m, T in deg C, q in kg/kg."""
import numpy as np
K,G,CP,LV,RD=.4,9.81,1004.,2.45e6,287.05
def qsat(T,p=1013.25,salt=.98): e=6.112*np.exp(17.67*T/(T+243.5))*salt; return .622*e/(p-.378*e)
def phi_m(z): return np.where(z<0,(1-16*np.minimum(z,0))**-.25,1+5*z)
def phi_h(z): return np.where(z<0,(1-16*np.minimum(z,0))**-.5,1+5*z)
def psi_m(z):
    x=(1-16*np.minimum(z,0))**.25; u=2*np.log((1+x)/2)+np.log((1+x*x)/2)-2*np.arctan(x)+np.pi/2; return np.where(z<0,u,-5*z)
def psi_h(z): x=(1-16*np.minimum(z,0))**.25; return np.where(z<0,2*np.log((1+x*x)/2),-5*z)
def charnock(U): return np.interp(U,[10.,18.],[.011,.018])
def rough(us,U,nu=1.5e-5): return charnock(U)*us**2/G+.11*nu/us
def bulk(U,Ts,Ta,RH=None,qa=None,z=10.,zt=10.,p=1013.25,gust=True,neutral=False):
    qs=qsat(Ts,p); qa=RH*qsat(Ta,p,1.) if qa is None else qa; th=Ta+.0098*zt; dT=th-Ts; dq=qa-qs; Tk=Ta+273.15; Tv=Tk*(1+.61*qa); rho=p*100/(RD*Tv)
    S=max(U,.2); us=.035*S; ts=.035*dT; qst=.035*dq; ug=.5
    for _ in range(80):
        b=G/Tv*(ts*(1+.61*qa)+.61*Tk*qst); zL=0. if neutral else np.clip(K*z*b/us**2,-20,2.)
        ug=1.2*(max(-b*us,0)*600)**(1/3) if gust else 0.; S=np.hypot(max(U,.05),max(ug,.2 if gust else 0)); z0=rough(us,U); Rr=us*z0/1.5e-5; z0t=min(1.1e-4,5.5e-5*Rr**-.6)
        un=K*S/(np.log(z/z0)-psi_m(zL)); ch=K/(np.log(zt/z0t)-psi_h(zL*zt/z)); us=.5*us+.5*un; ts=ch*dT; qst=ch*dq
    return dict(us=us,z0=z0,z0t=z0t,zL=zL,L=z/zL if zL else np.inf,tau=rho*us**2*max(U,.05)/S,H=-rho*CP*us*ts,E=-rho*LV*us*qst,CD=(us/S)**2,CE=us*ch/S,S=S,rho=rho,dq=dq,dT=dT)
if __name__=="__main__":
    for z in (-2.,-.3,.5):                                    # psi against direct integration of (1-phi)/zeta
        s=np.sign(z)*np.logspace(-8,np.log10(abs(z)),20001); f=lambda ph:np.trapezoid((1-ph(s))/s,s); print("zeta",z,"psi_m %.5f vs %.5f  psi_h %.5f vs %.5f"%(psi_m(z),f(phi_m),psi_h(z),f(phi_h)))
    for U in (2,5,10,15,20,25): r=bulk(U,20.,20.,.8,neutral=True,gust=False); print("U",U,"CDN %.2e CEN %.2e u* %.3f z0 %.2e m tau %.3f"%(r['CD'],r['CE'],r['us'],r['z0'],r['tau']))
    for n,a in (("trade wind",(7,28.,27.,.8)),("doldrums",(1.5,30.,28.5,.8)),("Gulf Stream cold outbreak",(15,20.,3.,.6)),("fog: warm air, cold sea",(7,12.,15.,.95)),("Arabian Sea, July",(13,27.5,27.,.82))):
        r=bulk(*a); print("%-26s"%n,"tau %.3f H %.0f E %.0f CD %.2e CE %.2e z/L %.2f evap %.1f mm/d"%(r['tau'],r['H'],r['E'],r['CD'],r['CE'],r['zL'],r['E']/LV*86400))
