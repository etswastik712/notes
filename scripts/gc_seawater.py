"""Seawater density (UNESCO EOS-80, p = 0) and carbonate chemistry (total scale; Lueker, Weiss, Dickson constants) for GC18 and GC19."""
import numpy as np
from scipy.optimize import brentq
def rho(S,T):
    w=999.842594+6.793952e-2*T-9.095290e-3*T**2+1.001685e-4*T**3-1.120083e-6*T**4+6.536332e-9*T**5
    A=.824493-4.0899e-3*T+7.6438e-5*T**2-8.2467e-7*T**3+5.3875e-9*T**4; B=-5.72466e-3+1.0227e-4*T-1.6546e-6*T**2
    return w+A*S+B*S**1.5+4.8314e-4*S*S
def alpha(S,T,d=.01): return -(rho(S,T+d)-rho(S,T-d))/(2*d)/rho(S,T)
def beta(S,T,d=.01): return (rho(S+d,T)-rho(S-d,T))/(2*d)/rho(S,T)
def consts(T,S=35.):
    K=T+273.15; k0=np.exp(-60.2409+93.4517*100/K+23.3585*np.log(K/100)+S*(.023517-.023656*K/100+.0047036*(K/100)**2))
    k1=10**-(3633.86/K-61.2172+9.6777*np.log(K)-.011555*S+.0001152*S*S); k2=10**-(471.78/K+25.929-3.16967*np.log(K)-.01781*S+.0001122*S*S)
    r=np.sqrt(S); kb=np.exp((-8966.90-2890.53*r-77.942*S+1.728*S*r-.0996*S*S)/K+148.0248+137.1942*r+1.62142*S-(24.4344+25.085*r+.2474*S)*np.log(K)+.053105*r*K)
    kw=np.exp(148.9652-13847.26/K-23.6521*np.log(K)+(118.67/K-5.977+1.0495*np.log(K))*r-.01615*S); return k0,k1,k2,kb,kw
def _alk(h,dic,T,S):
    k0,k1,k2,kb,kw=consts(T,S); d=h*h+k1*h+k1*k2; return dic*(k1*h+2*k1*k2)/d+.000416*S/35*kb/(kb+h)+kw/h-h
def pco2(dic,ta,T,S=35.):
    """dic, ta in umol/kg -> pCO2 (uatm), pH, [CO2] (umol/kg)"""
    ph=brentq(lambda p:_alk(10**-p,dic*1e-6,T,S)-ta*1e-6,5.,10.5,xtol=1e-12); h=10**-ph; k0,k1,k2,_,_=consts(T,S); c=dic*1e-6/(1+k1/h+k1*k2/h/h); return c/k0*1e6,ph,c*1e6
def dic_eq(p,ta,T,S=35.): return brentq(lambda d:pco2(d,ta,T,S)[0]-p,1200.,2600.,xtol=1e-9)
def revelle(dic,ta,T,S=35.): a=pco2(dic*1.0005,ta,T,S)[0]; b=pco2(dic*.9995,ta,T,S)[0]; return np.log(a/b)/np.log(1.0005/.9995)
def schmidt(T): return 2116.8-136.25*T+4.7353*T**2-.092307*T**3+.0007555*T**4
def kgas(U2,T): return .251*U2*(schmidt(T)/660.)**-.5/100*24        # m/day, U2 = mean square wind
if __name__=="__main__":
    k0,k1,k2,kb,kw=consts(25.); print("check 25C S35: lnK0 %.4f (-3.5617) pK1 %.4f (5.8472) pK2 %.4f (8.9660) lnKB %.4f (-19.7964) lnKw %.3f (-30.434)"%(np.log(k0),-np.log10(k1),-np.log10(k2),np.log(kb),np.log(kw)))
    print("rho(35,25)=%.3f (1023.343), rho(35,5)=%.3f (1027.675)"%(rho(35.,25.),rho(35.,5.)))
