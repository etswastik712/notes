"""Numbers quoted in the 'Going deeper' sections of GC10-GC32. Run: python scripts/gc_deeper_numbers.py"""
import numpy as np, sys
from numpy import pi,exp,sqrt,log
sys.path.insert(0,"scripts"); D=86400.; YR=3.156e7; be=2.28e-11; Om=7.292e-5
p=lambda *a:print(*a)
p("GC10"); 
for c in (2.7,20.,50.):
    Lq=sqrt(c/be); T=1/sqrt(c*be); p(" c=%.1f: L=%.0f km, T=%.1f d"%(c,Lq/1e3,T/D), "; Rossby n=1 long speed %.2f"%(c/3), "; IG gap: n=1 periods between %.1f and %.1f d"%(2*pi*T/(1+sqrt(.5))/D,2*pi*T/(1-sqrt(.5))/D))
k=2*pi/4e7*np.arange(1,8); c=20.; L=sqrt(c/be); T=1/sqrt(c*be)
for s in (1,4): K=k[s-1]*L; r=[np.sort(np.roots([1,0,-(K*K+2*n+1),-K]).real) for n in (1,2)]; p("  wavenumber %d (k*=%.2f): n=1 Rossby period %.1f d, IG %.2f/%.2f d; MRG (west) %.1f d"%(s,K,2*pi*T/abs(np.sort(np.roots([1,0,-(K*K+3),K]).real)[1])/D,2*pi*T/np.sort(np.roots([1,0,-(K*K+3),K]).real)[2]/D,2*pi*T/abs(np.sort(np.roots([1,0,-(K*K+3),K]).real)[0])/D,2*pi*T/abs((-K+sqrt(K*K+4))/2)/D))
p("GC11"); Q=300.; p(" rain 10 mm/d = %.0f W/m2; w500 = %.1f cm/s for dtheta/dz 4 K/km, layer 10 km"%(10/D*2.5e6,10/D*2.5e6/(1e4*.6*1004)/4e-3*100)); p(" SLP from 1 K over 2 km: %.2f hPa"%(1e5*9.81*2000/(287*298**2)*1/100))
p(" wind from that over 1000 km, r=1/(1 d): %.1f m/s"%(1e5*9.81*2000/(287*298**2)/1.15/1e6*D))
p("GC12"); p(" ITCZ shift per PW: 1/(0.3?) ; NEI 20 W/m2: d F/dphi = 2 pi a^2 NEI = %.2f PW per degree"%(2*pi*6.371e6**2*20*pi/180/1e15))
p("GC13"); H=2.5e6; p(" 25 mm/d = %.0f W/m2 ; MSE 1 K=%.0f, 1 g/kg=%.0f J/kg"%(25/D*2.5e6,1004,2500))
p("GC15"); ka=.4
for z0 in (1e-4,1e-3,.03,1.): Cd=(ka/log(10/z0))**2; p(" z0 %.4f: Cd %.2e, u*(8 m/s) %.2f"%(z0,Cd,sqrt(Cd)*8))
g=9.81
def L(us,B): return -us**3/(ka*B)
B=g/300*(10/(1.2*1004)+.61*300*100/(1.2*2.5e6)); p(" B for H=10,E=100: %.2e; L at u*=.1,.2,.3: %s"%(B,[round(L(u,B)) for u in (.1,.2,.3)])); p(" free convective velocity h=600 m: %.2f m/s"%((B*600)**(1/3)))
p("GC16"); es=lambda T:611.2*exp(17.67*(T-273.15)/(T-29.65)); qs=lambda T:.622*.98*es(T)/(1.013e5-.378*es(T))
for T in (278.,288.,300.): p("  SST %.0f: qs %.1f g/kg, dqs/dT %.1f%%/K; evap at 8 m/s, RH .8, air 1 K cooler: %.0f W/m2; Bowen %.2f"%(T,1e3*qs(T),100*log(qs(T+.5)/qs(T-.5)),1.2*2.5e6*1.2e-3*8*(qs(T)-.8*qs(T-1)/.98),1004*1/(2.5e6*(qs(T)-.8*qs(T-1)/.98))))
T=300.; f=lambda T,rh:qs(T)-rh*qs(T-1)/.98; p("  +1 K at fixed RH .80: evap +%.1f%%; RH rise needed for +2%%: %.4f"%(100*(f(301,.8)/f(300,.8)-1),.8+(f(301,.8)-1.02*f(300,.8))/(qs(300)/.98)))
p("GC17"); rho,cp,al=1025.,3990.,3e-4
for U,Qn in ((5,150.),(8,150.),(12,150.),(8,50.)): us=sqrt(1.2*1.2e-3/rho)*U; BB=g*2.5e-4*Qn/(rho*cp); p("  wind %d, Q %d: u* %.4f, depth 2m u*^3/B (m=.4): %.0f m"%(U,Qn,us,2*.4*us**3/BB))
us=.01; f=1e-4; p("  Ekman/rotational limit .4u*/f %.0f m ; Pollard N=.01,U*: %.0f m"%(.4*us/f,1.7*us/sqrt(.01*f)))
kd=.1; I0=200*.43; Ic=8.; p("  critical depth: I0 PAR 86,k .1,Ic 8: %.0f m; winter I0 20: %.0f m"%(86/(kd*Ic),20/(kd*Ic)))
p("GC18"); p("  1 m ice (S 34->5): salt release eq %.0f kg/m2; mixed over 50 m: +%.2f; rho +%.2f"%(.92*1000*1*(34-5)/1000,.92*(34-5)/50.,.8*.92*29/50)); p("  heat for the same buoyancy at T=-1: alpha .3e-4: dT %.1f K"%(.8*.92*29/50/1028/.4e-4))
p("GC19"); from gc_seawater import *
import gc_seawater as sw; p("  functions:",[x for x in dir(sw) if not x.startswith('_')][:30])
p("GC20"); f=5e-5; M=.5*f*4e5**2; 
for r in (4e5,2e5,1e5,5e4): p("  r %d km: v without friction %.0f"%(r/1e3,M/r-f*r/2))
Ts=300.; p("  warm core: pressure 950 vs 1010: mean T excess surface-16km: %.1f K"%(250*log(1010/950.)/log(1010/100.)*1)); p("  power: rho Cd V^3 over 100 km radius at 50 m/s mean 35: %.1f TW"%(1.15*1.5e-3*35**3*pi*1e5**2/1e12)); p("  rain 1.5 cm/day over 660 km: %.0f TW latent"%(.015/D*1000*2.5e6*pi*6.6e5**2/1e12))
p("GC21"); p("  western sea level: g dh = f U L.. gulf stream dh: f v L/g = %.2f m (v 1, 100 km, f .9e-4)"%(.9e-4*1*1e5/9.81)); p("  f/H: from 4000 to 3000 m at 35N moves to lat %.0f"%(np.degrees(np.arcsin(np.sin(np.radians(35))*.75)))); r=1e-6; LL=6e6; al_=pi/3e6; b=2e-11; d1=-b/2/r+sqrt((b/2/r)**2+al_**2); d2=-b/2/r-sqrt((b/2/r)**2+al_**2); p("  roots 1/km: %.6f (scale %.0f km), %.5f (scale %.0f km); 1-exp(-Lk) factor .. "%(d1*1e3,1e-3/d1,d2*1e3,-1e-3/d2)); p("  wind power on gyre: tau.u: .1*.02*1.8e13 = %.3f TW"%(.05*.01*1.8e13/1e12))
p("GC22"); p("  PE/KE (L/Ld)^2 = (1000/40)^2 = %.0f"%((1000/40)**2)); p("  Osborn: K=.2 eps/N2: eps 1e-10..: %.1e at N2 1e-6, eps 5e-10"%(.2*5e-10/1e-6)); p("  isopycnal stirring: L=sqrt(2Kt): K 1000, 10 yr: %.0f km; diapycnal 1e-5: %.0f m"%(sqrt(2*1e3*10*YR)/1e3,sqrt(2*1e-5*10*YR)))
p("GC23"); p("  form stress: tau .1 over 2.2e7 m: total %.1e N per m lat; 4 ridges 2 km high: dp %.0f Pa"%(.1*2.2e7,.1*2.2e7/(4*2000))); p("  buoyancy: psi 10 Sv, db: B = psi*db/dy: 10e6/2.2e7*(9.81*3e-4)/5e5... W/m2 equiv %.1f"%(10e6/2.2e7*(9.81*.5/1028)/1e6*1028*4000/(9.81*1e-4)/1.)); p("  polynya: heat loss 400 W/m2 -> ice %.0f cm/day; salt %.0f kg/m2/day"%(400*D/(3.34e5*920)*100,400*D/3.34e5*29/1000))
p("GC24"); p("  Stommel numbers: dT 12, al 1.7e-4: %.2e ; salt 2: %.2e"%(1.7e-4*12,7.7e-4*2)); p("  tides 3.5 TW, 1 open ocean; wind 1 TW general circ; mixing efficiency .2 -> .4 ")
p("  carbon 17 Sv * dDIC .. ;  FovS .1 Sv = salt %.1e kg/s"%(.1e6*35)); p("  warming of NH by loss of 1 PW: %.1f W/m2"%(1e15/2.55e14))
p("GC25"); Co=4.1e6*50; 
for lam in (4.5,25.): t=Co/lam/D/30.4; p("  forecast skill r(t)=exp(-t/tau): tau %.1f mo; r after 3,6,12: %s"%(t,[round(exp(-m/t),2) for m in (3,6,12)]))
p("  winter 100m -> summer 25 m damping months 6: %.2f; protected share .75"%(exp(-6*30.4*D*4.5/(4.1e6*25))))
p("GC26"); tau=.03; w=tau/(1025*2*2.28e-11*3e5)  ; Ly=5e5
V=tau/(1025*be*Ly)*1e7*2*0+0; My=tau/Ly/be/1025; p("  curl .03 N/m2 over 500 km: My/rho %.2f m2/s ; x 6000 km: %.1f Sv each side; equat belt 1.1e6x1.5e7 thins %.1f m per month"%(My,My*6e6/1e6,2*My*6e6*30*D/(1.1e6*1.5e7)))
for cc,n in ((2.7,"Kelvin"),(.9,"Rossby")): p("  %s across 1.5e7 m: %.0f days"%(n,1.5e7/cc/D))
# delayed oscillator dT/dt = aT - bT(t-d)
def dela(a,b,d,N=40000,dt=.01):
    n=int(d/dt); T=np.zeros(N); T[:n+1]=.1
    for i in range(n,N-1): T[i+1]=T[i]+dt*(a*T[i]-b*T[i-n]-.05*T[i]**3)
    z=np.nonzero(np.diff(np.sign(T[N//2:]))>0)[0]; return np.diff(z).mean()*dt if len(z)>1 else np.nan
for d in (3.,6.,8.): p("  delayed a=.18,b=.2/mo, delay %d mo: period %.0f months"%(d,dela(.18,.2,d)))
p("GC27"); p("  heat export needed: Q 50 W/m2 N of equator area 1.6e13: %.2f PW; Ekman 10 Sv x 10 K: %.2f PW"%(50*1.6e13/1e15,1e7*4.1e6*10/1e15)); p("  O2: 200 umol/kg / 7 per yr = %.0f yr"%(200/7.))
p("GC28"); p("  eff. dof 120 yr, r .6: %.0f"%(120*(1-.36)/(1+.36))); p("  12 PgS..; NAO signal")
p("GC30"); p("  BL adjusts: h=600 m, U 8 m/s, time h/w*=600/.5=%.0f min -> %.0f km"%(20,8*1200/1e3)); p("  1K over 600 m: dp %.2f hPa"%(1.2*9.81*600/300/100)); p("  wind: dp/(rho eps L): eps=C|U|/h 1.2e-3*8*... %.2f m/s over 100 km"%(1.2*9.81*600/300/1.2/1e5/(1.2e-3*8/600+1e-4)))
p("GC31"); p("  tropopause: Tsfc +1 → fixed 200 K tropopause, z=(Ts-200)/6.5: %.1f km → +%.0f m/K"%((300-200)/6.5,1000/6.5)); p("  HH width ~ sqrt(H): +%.1f%%/K = %.2f deg"%(.5*100*.154/15.4,30*.5*.01))
p("GC32"); p("  CFL: dx 100 km c=300: %.0f s;"%(1e5/300)); xb,sb,y,so=20.,1.,21.,.5; K=sb**2/(sb**2+so**2); p("  Kalman: K %.2f, analysis %.2f +- %.2f"%(K,xb+K*(y-xb),sqrt((1-K)*sb**2))); p("  Doubling 2 d from 0.5 m to 20 m..: %.0f d; halving the initial error buys 2 d"%(2*np.log2(40)))
