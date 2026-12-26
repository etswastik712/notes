"""GC18: freshwater cycle, buoyancy, T-S diagram.  E, P, moisture flux: MIT 12.812 section 4 (Baumgartner & Reichel; Peixoto & Oort)."""
from figlib import *
from gc_seawater import *
a=6.371e6; d=np.pi/180; lat=np.arange(-10,71,10.); tot=np.array([1.3,.8,-1.5,0,2.,2.,1.7,1.,.4]); F=tot*1e-3*7.5e4/9.81*2*np.pi*a*np.cos(lat*d)/1e9     # the lecture integrates over 750 mb
E=np.array([125,128,111,97,64,45,28.]); P=np.array([189,112,68,76,87,84,51.]); A=np.array([2*np.pi*a*a*(np.sin((q+10)*d)-np.sin(q*d)) for q in range(0,70,10)])
print("transport Sv:",dict(zip(lat,F.round(2)))," latent PW:",(F*2.5).round(2)); print("divergence cm/yr:",(np.diff(F)[1:]*1e6/A*3.156e7*100).round(),"lecture: -48 32 44 -2 -16 -25 -23")
cc=.07; print("P-E at 7%%/K, 3 K: tropics %.0f -> %.0f cm/yr"%((P-E)[0],(P-E)[0]*(1+3*cc)))
B=lambda Q,EP,T,S=35.:9.81*(alpha(S,T)*Q/3990+beta(S,T)*S*EP*1000/3.156e7)/1025     # out of the ocean = positive, m2/s3
for n,Q,EP,T in (("Red Sea-like",50.,2.,25.),("subtropics",0.,1.,22.),("Labrador winter",250.,-.3,3.),("Bay of Bengal monsoon",-20.,-3.,28.)): print("%-22s heat %.1e fresh %.1e"%(n,B(Q,0,T),B(0,EP,T)))
if __name__=="__main__":
    fig,ax=plt.subplots(1,3,figsize=(14,4.4)); b=ax[0]; x=np.arange(5,70,10); b.bar(x-1.8,E,3.4,color=ORANGE,label="evaporation"); b.bar(x+1.8,P,3.4,color=BLUE,label="precipitation"); b.set(xlabel="latitude (°N)",ylabel="cm per year",title="(a) taking and giving",ylim=(0,260)); t=b.twinx(); t.plot(lat[1:],F[1:],color=INK,lw=2.4,marker="o",ms=5,label="vapour transport north"); t.axhline(0,color=MUTED,lw=.8,ls=":"); t.set_ylabel("10⁹ kg s⁻¹  (Sv of water)"); t.set_ylim(-.8,1.1); t.grid(False); h1,l1=b.get_legend_handles_labels(); h2,l2=t.get_legend_handles_labels(); b.legend(h1+h2,l1+l2,fontsize=8.5,loc="upper right")
    b=ax[1]; T=np.linspace(-1.5,30,80); b.plot(T,[beta(35.,q)*35/alpha(35.,q)*3990*1000/3.156e7 for q in T],color=BLUE,lw=2.6); b.set(ylim=(0,110),xlabel="surface temperature (°C)",ylabel="W m⁻² of heat per metre a year",title="(b) worth of a metre of rain"); b.text(9,60,"cold sea: salt decides",color=INK,fontsize=9.5); b.text(13.5,24,"warm sea: heat decides",color=INK,fontsize=9.5)
    b=ax[2]; s,tt=np.meshgrid(np.linspace(32,38,120),np.linspace(-2,30,120)); c=b.contour(s,tt,rho(s,tt)-1000,levels=np.arange(18,31,1),colors=MUTED,linewidths=.9); b.clabel(c,fontsize=8,fmt="%d")
    for (s0,t0,ds,dt,l,cc_,off) in ((35.5,24,1.1,-.9,"evaporation",ORANGE,(-.1,1.2)),(35.2,27.2,-1.4,-.2,"rain",BLUE,(-1.35,.9)),(35,12,0,-6,"cooling",RED,(.12,-3.6)),(34.4,-1.85,1.,0,"freezing",VIOLET,(0,1.1))): b.annotate("",(s0+ds,t0+dt),(s0,t0),arrowprops=dict(arrowstyle="-|>",lw=2.4,color=cc_)); b.text(s0+off[0],t0+off[1],l,color=cc_,fontsize=10,weight="bold")
    b.set(xlabel="salinity (g kg⁻¹)",ylabel="temperature (°C)",title="(c) four ways to change density",ylim=(-2.6,30)); b.grid(False); fig.tight_layout(); save(fig,"fig_gc18_freshwater")
