//META {"title": "One year of sea ice", "desc": "The Arctic Ocean as a single number: thickness of ice or warmth of water. Heat it and watch summer ice fade away and winter ice vanish at a stroke.", "vault": "GC", "chapters": ["GC34 Sea Ice and the Air Above It"], "tryit": "Raise the heating step by step from 0, starting from ice: at 22 W/m² September is ice-free but winter ice returns; at 24 it is gone for good. Now tick 'start from open water' and go back: the ice does not return before 15.5. Finally switch off 'thin ice grows faster': there is no longer any heating at which ice disappears only in summer."}
ui.gridOf(1);
const P=ui.canvas(380,{xmin:0,xmax:12,ymin:-4,ymax:4,xlabel:'month',ylabel:'− ice thickness (m)  |  water temperature ÷ 4 (°C)',title:'the year after 60 years of waiting'});
const sF=ui.slider('extra heating (W/m²)',0,45,0.5,0,draw),cW=ui.check('start from open water',false,draw),cT=ui.check('thin ice grows faster',true,draw),out=ui.readout();
const F0=[120,120,130,94,64,61,57,54,56,64,82,110],FT=[3.1,3.2,3.3,2.9,2.6,2.6,2.6,2.5,2.5,2.6,2.7,3.1],FS=[0,0,30,160,280,310,220,140,59,6.4,0,0];
const at=(y,t)=>{const x=t*12-0.5,i=Math.floor(x),f=x-i;return y[(i+12)%12]*(1-f)+y[(i+1)%12]*f};
function draw(){const n=730;let E=cW.value?60:-25;const t=[],y=[];for(let k=0;k<60;k++)for(let i=0;i<n;i++){const s=(i+.5)/n,al=.44+.24*Math.tanh(-E/9.5/.5),g=(1-al)*at(FS,s)-at(F0,s)+sF.value,ft=at(FT,s);let T,ex=0;if(E<0&&cT.value){T=Math.min(0,g/(ft+19/-E));ex=-.1*E}else T=E/6.3;E+=(g-ft*T+2+ex)/n;if(k==59){t.push(12*s);y.push(E)}}
 const v=y.map(e=>e<0?e/9.5:e/6.3/4),mn=Math.min(...y),mx=Math.max(...y);P.clear();P.hline(0,C.muted);P.line(t,v,C.blue,3);
 out.textContent=(mx<=0?'ice all year':mn>=0?'NO ICE at any season':`ice-free for ${Math.round(365*y.filter(e=>e>0).length/n)} days`)+`\nthickest ice ${M.fmt(Math.max(0,-mn/9.5),3)} m, thinnest ${M.fmt(Math.max(0,-mx/9.5),3)} m, warmest water ${M.fmt(Math.max(0,mx/6.3),3)} °C`}
draw();
ui.note('Equations and monthly values of Eisenman and Wettlaufer 2009 (GC34, eq. 2). One column, no clouds, no drift except a loss of 10 % a year.');
