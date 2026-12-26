"""Numbers quoted in the 'From the books' sections of GC01-GC32. Run: .venv/bin/python scripts/gc_book_numbers.py"""
import numpy as np
from numpy import pi,exp,sqrt,log
D=86400.; YR=3.156e7; Om=7.292e-5; a=6.371e6; g=9.81; be0=2*Om/a
f=lambda d:2*Om*np.sin(np.radians(d)); be=lambda d:2*Om/a*np.cos(np.radians(d)); p=print if __name__=='__main__' else (lambda *a,**k:None)
# ---------- GC01 Budyko (Lindzen ch.2 constants)
A,B,C,Ts,al,bt=211.1,1.55,2.45*1.55,-10.,.4,.7
s=lambda x:1-.241*(3*x*x-1); Sint=lambda x:x-.241*(x**3-x)
def Q(xs,C=C,Ts=Ts):
    m=al*(1-Sint(xs))+bt*Sint(xs)         # mean absorbed fraction (alpha,beta = co-albedos)
    # at edge: Q s(xs)*(al+bt)/2 = A+B Ts + C(Ts-Tm), Tm=(Q m-A)/B
    return (A+B*Ts+C*Ts+C*A/B)/(s(xs)*(al+bt)/2+C*m/B)
x=np.linspace(0,1,2001); q=Q(x); i=np.argmin(q); p("GC01 Budyko: Q(.95)=%.1f; min Q %.1f at xs=%.3f (lat %.1f); ratio to Q(.95) %.4f"%(Q(.95),q[i],x[i],np.degrees(np.arcsin(x[i])),q[i]/Q(.95)))
for k in (0,.5,2.45,5): 
    qq=Q(x,k*B); j=np.argmin(qq); p("  C/B=%.2f: Q(.95)=%.1f, min at x=%.2f, margin %.1f%%, Q(1)=%.1f, Q(0)=%.1f"%(k,Q(.95,k*B),x[j],100*(1-qq[j]/Q(.95,k*B)),qq[-1],qq[0]))
Tm=(344*(al*(1-Sint(.95))+bt*Sint(.95))-A)/B; p("  Tmean at Q=344, xs=.95: %.1f C; ice-free %.1f; snowball %.1f"%(Tm,(344*bt-A)/B,(344*al-A)/B))
# ---------- GC02 Hide, Held-Hou width
for dH in (1/3,1/6): R=g*1.5e4*dH/(Om*a)**2; p("GC02 R(dH=%.2f)=%.3f, phiH=%.1f deg"%(dH,R,np.degrees(sqrt(5*R/3))))
p("  Hadley: air from equator to 30: M-conserving %.0f m/s; velocity-conserving (Hadley) %.0f m/s"%(Om*a*.25/np.cos(pi/6),Om*a*(1-np.cos(pi/6))))
p("  equator from 30 N at rest: Hadley %.0f, M %.0f m/s east->west"%(Om*a*(1-np.cos(pi/6)),Om*a*(1-.75)))
# ---------- GC05 Randall 7.46 checked numerically
kap=2/7.; cp=1004.; th0=300.; dH=1/3.; n=4000
mu=(np.arange(n)+.5)/n; pp=(np.arange(n)+.5)/n; P1=np.mean(pp**kap)
Hgs=1e5/g*cp*th0*np.mean(1-dH*mu**2)*P1; Hmin=1e5/g*cp*th0*np.mean((1-dH*pp**2)*pp**kap)
p("GC05 APE of theta0(1-dH mu^2): numeric %.3e, formula %.3e J/m2; /total enthalpy %.4f"%(Hgs-Hmin,1e5/g*cp*th0*dH*2*kap/(3*(3+kap)*(1+kap)),(Hgs-Hmin)/Hgs))
Gg=lambda d:0
# ---------- GC06 dishpan
p("GC06 thermal Rossby: atmosphere dT 40 K,H 1e4: %.3f"%(g*1e4*40/280/(2*Om*a)**2*4/4), " with Omega a: %.3f"%(g*1e4*40/280/(Om*a)**2))
p("  dish R=.15 m,H=.05,al=2.1e-4,dT=5: ", ["Om=%.1f: %.3f"%(o,g*.05*2.1e-4*5/(o*.15)**2) for o in (.2,.5,1,2,4)])
# ---------- GC10 waves
c=2.8; Leq=sqrt(c/be0); p("GC10 L=%.0f km; T=%.2f d; k=0 IG periods n=1..4 %s d"%(Leq/1e3,1/sqrt(be0*c)/D,[round(2*pi/sqrt((2*n+1)*be0*c)/D,1) for n in (1,2,3,4)]))
for c in (2.8,.5,20): p("  c=%.1f min Rossby period n=1: %.0f d"%(c,2*pi/(sqrt(be0*c)*(1-sqrt(.5)))/D), " n=1 long speed %.2f; max east group speed ratio "%(c/3),end="")
K=np.linspace(.01,40,400001); w=None
wr=np.array([0.]); 
def ross(K,n=1):
    w=K/(K*K+2*n+1)
    for _ in range(60): w=w-(w*w-K*K-2*n-1+K/w)/(2*w-K/w**2) if False else K/(K*K+2*n+1-w*w)
    return w
w=ross(K); cg=np.gradient(-w,K); p("%.3f c (short, east) vs %.3f (long, west)"%(cg.max(),-cg.min()))
p("  Kelvin wave c=30: N=.02 vertical wavelength 2pi c/N = %.1f km; tropo-mode NH/pi N=.01,H=16km: %.0f m/s"%(2*pi*30/.02/1e3*1,.01*16e3/pi))
# ---------- GC11 Sun-Liu
p("GC11 Sun-Liu (Te-Tc=D): D*=(sqrt b-1)/b, warm pool dT1/dTe=1/sqrt b, cold 1/(2 sqrt b)")
def sl(b,T0=(0.,-.01),t=400,dt=.002):
    T1,T2=T0
    for _ in range(int(t/dt)):
        q=b*abs(T1-T2); d1=-T1+q*(T2-T1) ; d2=-T2+q*(-1-T2); T1+=dt*d1; T2+=dt*d2
    return T1,T2
for b in (.8,1.2,2,4,8):
    T1,T2=sl(b); y=max(sqrt(b)-1,0); J=lambda T1,T2,b=b:np.array([-T1-b*(T1-T2)**2,-T2+b*(T1-T2)*(-1-T2)]); e=1e-6; M=np.array([(J(T1+e,T2)-J(T1-e,T2))/2/e,(J(T1,T2+e)-J(T1,T2-e))/2/e]).T
    p("  beta %.1f: num T1 %.3f T2 %.3f diff %.3f | formula %.3f %.3f %.3f | eig %s"%(b,T1,T2,T1-T2,-y*y/b,-(y/(1+y)),y/b,np.round(np.linalg.eigvals(M),2)))
p("  Te=32,Tc=20: beta for diff", [(b,round(12*(sqrt(b)-1)/b,1),round(32-12*(1-1/sqrt(b))**2,1),round(20+12/sqrt(b),1)) for b in (2,3,4,6)])
p("  scaling: Ro=U/fL 10/(1e-4*1e6)=.1, F2=U2/(gH)=%.4f ; dth mid %.1f K; tropics f=1e-5.. Ro=1: %.2f K"%(100/(g*1e4),300*1e-3/.1,300*1e-3))
p("  cooling 1.2 K/d, dth/dz 3.0 K/km: w=%.2f cm/s ; 4.5: %.2f; rain 1 cm/d = %.1f K/d"%(1.2/D/3e-3*100,4.5/D/3e-3*100,10*2.5e6/(1e5/g*1004)))
# ---------- GC15 Stull ABL
Qk=lambda H,h:H/(1.2*1004)*h*3600
for F,h,gm in ((300,6,5e-3),(100,24,5e-3)): z=sqrt(2*Qk(F,h)/gm); p("GC15 encroachment F=%d, %d h: %.0f m; with A=.2: %.0f m, warming %.1f K; ratio %.2f"%(F,h,z,z*sqrt(1.4),gm*z,1/sqrt(1.4)))
for M in (10,5): He=.15*M**.75*sqrt(43200); p("  stable night M=%d: He %.0f, dths %.1f"%(M,He,-1000/He))
for lat in (15,30,45): p("  inertial period %d deg: %.1f h"%(lat,2*pi/f(lat)/3600))
# ---------- GC16/19 aerosols
from math import gamma
k=2.; 
for Ub in (7.0,7.5,8.0): sc=Ub/gamma(1+1/k); m=sc**3.41*gamma(1+3.41/k); F=1.37e-13*m; p("GC16 sea salt meanU %.1f: F=%.2e kg/m2/s, global %.1f Gt/yr; ratio to steady wind %.2f"%(Ub,F,F*3.6e14*YR/1e12,m/Ub**3.41))
p("  burden for 0.5 d residence at 7.5: %.1f mg/m2 ; +10%% wind: +%.0f%%"%(1.37e-13*(7.5/gamma(1.5))**3.41*gamma(1+1.705)*.5*D*1e6,100*(1.1**3.41-1)))
for r in (1.,10.,50.): p("  settling r=%d um: %.4f m/s, time to fall 50 m: %.1f h"%(r,2/9*(1200)*g*(r*1e-6)**2/1.8e-5,50/(2/9*1200*g*(r*1e-6)**2/1.8e-5)/3600))
# ---------- GC17/22 mixed-layer demon
t=np.arange(0,3,1/365.)
def hm(t,hw=150.,hs=25.): 
    y=t%1; pts=[(0,.70),(.17,1.),(.21,.95),(.30,.15),(.40,.03),(.60,.03),(.75,.25),(1.,.70)]; X,Y=zip(*pts); return hs+(hw-hs)*np.interp(y,X,Y)
def sst(t,m=18.,am=5.): return m-am*np.cos(2*pi*(t-.17))
for we in (20.,40.,80.):
    ok=[]
    for d in range(365):
        t0=1+d/365.; tt=t0+np.arange(1,366)/365.; z=hm(t0)+we*(tt-t0); 
        dh=(hm(t0+1/365.)-hm(t0))*365
        if dh<we and np.all(z>=hm(tt)-1e-9): ok.append(d)
    ok=np.array(ok); p("GC22 demon wE=%d m/yr: permanent subduction from day %d to %d (%d days), SST there %.1f; annual mean SST %.1f; water col: %s"%(we,ok.min(),ok.max(),len(ok),sst(1+ok/365.).mean(),sst(t).mean(),""))
# ---------- GC21 T&G
for d in (5,20,40): 
    cR=be(d)*g*300*3e-3/f(d)**2; p("GC21 cR %d deg: %.3f m/s, 15000 km in %.1f yr"%(d,cR,1.5e7/cR/YR))
p("  50 Sv = %.0f km3/day; upwelling per m coast tau .1 at 15S: %.2f m2/s; over 50 km: %.1f m/week; Ld(c=2.5) %.0f km"%(50e6*D/1e9,.1/1025/f(15),.1/1025/f(15)/5e4*7*D,2.5/f(15)/1e3))
p("  sea level drop at coast for jet .3 m/s over 50 km: %.1f cm; time to spin up tau t/(rho h): h=50, .3 m/s: %.1f d"%(f(15)*.3*5e4/g*100,.3*1025*50/.1/D))
# ---------- GC24
p("GC24 Bering 1.5 Sv, S 32.5 / 31.5 vs 34.9: %.3f / %.3f Sv; T&G .15"%(1.5*(34.9-32.5)/34.9,1.5*(34.9-31.5)/34.9))
# ---------- GC23 ice growth
Li,ki=.92e3*3.0e5,2.2
for dT in (10,20,30): p("GC23 Stefan ice dT=%d: "%dT,["%dd %.2f m"%(d,sqrt(2*ki*dT*d*D/Li)) for d in (1,10,30,150)], " flux through .1 m %.0f, 1 m %.0f, 2 m %.0f W/m2"%(ki*dT/.1,ki*dT,ki*dT/2))
# ---------- GC25 Lorenz 84
def L84(F,G=1.,a_=.25,b=4.,n=30*5*0+0,T=73*10,dt=1/60.,x0=(1.,0,0.),Fv=None):
    X=np.array(x0,float); out=np.empty((int(T/dt),3))
    def d(X,F): x,y,z=X; return np.array([-y*y-z*z-a_*x+a_*F, x*y-b*x*z-y+G, b*x*y+x*z-z])
    for i in range(len(out)):
        FF=F if Fv is None else Fv(i*dt); k1=d(X,FF);k2=d(X+dt/2*k1,FF);k3=d(X+dt/2*k2,FF);k4=d(X+dt*k3,FF); X=X+dt/6*(k1+2*k2+2*k3+k4); out[i]=X
    return out
if __name__=="__main__":
    for F in (6.,8.):
        for x0 in ((1.,0,0),(2.4,1.,0),(2.,-.5,1.5),(.5,1.,-1.)):
            o=L84(F,x0=x0,T=300); z=o[len(o)//2:]; p("GC25 L84 F=%d x0=%s: X mean %.2f sd %.2f; eddy energy mean %.2f sd %.2f"%(F,x0,z[:,0].mean(),z[:,0].std(),(z[:,1]**2+z[:,2]**2).mean(),(z[:,1]**2+z[:,2]**2).std()))
    o=L84(8.,T=300)[3000:]; ph=np.unwrap(np.arctan2(o[:,2],o[:,1])); p("  wave rotates once in %.2f time units: %.1f d if unit=5 d, %.1f h if unit=4 h; bX=%.1f"%(2*pi/abs((ph[-1]-ph[0])/(len(ph)/60)),5*2*pi/abs((ph[-1]-ph[0])/(len(ph)/60)),4*2*pi/abs((ph[-1]-ph[0])/(len(ph)/60)),4*o[:,0].mean()))
    # seasonal: one summer after another
    yr=73.; o=L84(0,T=yr*60,Fv=lambda t:7+2*np.cos(2*pi*t/yr)); m=int(yr*60); s_=[o[j*m+int(.375*m):j*m+int(.625*m),0].std() for j in range(60)]; p("  summers sd of X (60 yr):",np.round(sorted(s_),2)[::6]); w_=[o[j*m+int(.875*m):j*m+int(1.125*m),0].std() for j in range(59)]; p("  winters sd:",np.round(sorted(w_),2)[::6]); p("  sequence active(1)/quiet(0):","".join("1" if q>.3 else "0" for q in s_))
    # Lorenz 63 critical r
    sg,b=10.,8/3.; p("  L63 critical r = %.2f"%(sg*(sg+b+3)/(sg-b-1)))
# ---------- GC26/27/28/31/32
p("GC26 thermocline-sea level: 120 m tilt * .004 = %.2f m ; tau=%.3f Pa for H=150 m over 15000 km"%(120*.004,1025*g*.48/1.5e7*150))
p("  Kelvin sqrt(g*.004*150)=%.2f; crossing %.0f d; Rossby c/3 %.2f, %.0f d"%(sqrt(g*.6),1.5e7/sqrt(g*.6)/D,sqrt(g*.6)/3,4.5e7/sqrt(g*.6)/D))
p("GC28 thermal expansion: 1 W/m2 1 yr: %.2f mm ; .8 mm/yr -> %.2f W/m2"%(2e-4*YR/(1025*3990)*1e3,.8/(2e-4*YR/(1025*3990)*1e3)))
p("GC32 buoy analysis: %.1f, sd %.2f"%(8*36/40+10*4/40,sqrt(36*4/40)))
def tt(L,U=lambda L:10*(L/1e6)**(1/3)): return L/U(L)
Ls=5e6*2.**-np.arange(0,24); p("  turnover sums k^-5/3: total %.1f d; from 40 km %.1f d; from 1 km %.1f d (largest eddy %.1f)"%(sum(tt(Ls))/D,sum(tt(Ls[Ls>4e4]))/D,sum(tt(Ls[Ls>1e3]))/D,tt(Ls)[0]/D))
Ls3=5e6*2.**-np.arange(0,12); p("  k^-3 (constant turnover): each halving adds %.1f d"%(5e6/17/D))
p("  error doubling 5 d? start 1 m of 100 m saturate: 2 d %.0f d, 1.5 d %.0f"%(2*log(100)/log(2),1.5*log(100)/log(2)))
p("GC09 critical level: Ri=1 exp(-2 pi mu)=%.4f, Ri=.5 %.3f, Ri=5 %.1e"%(exp(-2*pi*sqrt(.75)),exp(-2*pi*.5),exp(-2*pi*sqrt(4.75))))
p("GC20 Ekman delta=sqrt(2K/f): K=10,f=5e-5: %.0f m; spin-down H=1e4: %.1f d; core f_eff 1e-3: delta %.0f"%(sqrt(20/5e-5),2*1e4/(sqrt(20/5e-5)*5e-5)/D,sqrt(20/1e-3)))
p("GC29 convection comp; GC18: 1 m/yr net evaporation, 50 m layer: %.2f psu/yr"%(35/50))
# ---------- added: cases that were first computed by hand while writing the sections
Is=A+B*Ts; kk=(Is-344*s(.95)*.55)/(344*(al*(1-Sint(.95))+bt*Sint(.95))-Is); q=Q(x,kk*B); i=np.argmin(q)
p("GC01 C/B needed for ice at xs=.95 with Q=344: %.4f (C=%.3f); min Q %.1f at xs=%.3f (%.1f deg), margin %.1f%%; Q(1)=%.1f, Q(0)=%.1f; ice line without transport %.1f deg"%(kk,kk*B,q[i],x[i],np.degrees(np.arcsin(x[i])),100*(1-q[i]/344),q[-1],q[0],np.degrees(np.arcsin(sqrt(((1-Is/344/.55)/.241+1)/3)))))
p("GC10 band without waves, n=1, periods: ",["c=%.1f: %.1f to %.1f d"%(c,2*pi/sqrt(be0*c)/(1+sqrt(.5))/D,2*pi/sqrt(be0*c)/(1-sqrt(.5))/D) for c in (.5,2.8,20.)])
def share(lat,c=50.,r=.1):   # line heating at lat; v''=(y^2+r^2)v on the equatorial beta-plane, unit L_eq=sqrt(c/beta)
    y0=np.radians(lat)*a/sqrt(c/be0); h=1e-3
    def side(sg):
        y=sg*8.; v,w=1e-10,-sg*8e-10; n=int(abs(y-y0)/h); d=(y0-y)/n
        F=lambda y,v,w:(w,(y*y+r*r)*v)
        for _ in range(n):
            a1,b1=F(y,v,w);a2,b2=F(y+d/2,v+d/2*a1,w+d/2*b1);a3,b3=F(y+d/2,v+d/2*a2,w+d/2*b2);a4,b4=F(y+d,v+d*a3,w+d*b3); v+=d/6*(a1+2*a2+2*a3+a4); w+=d/6*(b1+2*b2+2*b3+b4); y+=d
        return abs(w/v)
    N,S=side(1),side(-1); return N/(N+S)
if __name__=="__main__": p("GC12 share of the inflow from the equatorial side: ",["%d deg %.0f%%"%(d,100*share(d)) for d in (0,3,7,10,15)])
p("GC14 slab 20 m, 30 W/m2: 45 d %.2f K, 5 d %.3f K"%tuple(30/(1025*3990*20*2*pi/(d*D)) for d in (45,5)))
p("GC20 Carnot after Stull: heat in %.0f kJ/kg, efficiency %.2f, work %.0f kJ/kg"%(301*263/1e3,1-222.5/301,301*263/1e3*(1-222.5/301)))
p("GC26 pressure force .5 m/15000 km: %.2e m/s2"%(g*.5/1.5e7)); p("GC27 Leeuwin: %.2e (slope) vs %.2e (wind .1 Pa, 100 m) m/s2"%(g*.5/2e6,.1/1025/100))
e=4.1e6*pi*1e5**2*400*3; p("GC30 ring (100 km, 400 m, 3 K): %.1e J; ten a year %.3f PW; convection after 250 W/m2 for 100 d at .005 K/m: %.0f m"%(e,10*e/YR/1e15,sqrt(2*250*100*D/(4.1e6*.005))))
