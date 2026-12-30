// Motor "Papel de Repartição" — identidade visual Concurso Livre
const {createCanvas,GlobalFonts,Path2D}=require('@napi-rs/canvas');const P=require('path');
GlobalFonts.registerFromPath(P.join(__dirname,'Gab.ttf'),'Gab');
GlobalFonts.registerFromPath(P.join(__dirname,'courier-prime-latin-400-normal.woff2'),'Cour');
GlobalFonts.registerFromPath(P.join(__dirname,'courier-prime-latin-700-normal.woff2'),'CourB');
const W=1080,H=1920;
const C={petrol:'#23756D',petrolD:'#15514D',petrolL:'#4A9C90',ink:'#1C2350',inkL:'#2E3874',pink:'#F59DB1',pinkD:'#D9738E',yellow:'#F6BF3F',yellowD:'#DB9B1F',paper:'#F9F6EF',paperD:'#E4DED1',kraft:'#CC9860',kraftD:'#A87543',red:'#E9372C',redD:'#B3201A',blue:'#8DB4DC',blueD:'#5C87B5',skinA:'#A3623F',skinAD:'#87492B',skinB:'#E3A77D',skinBD:'#C98658',hairA:'#2A1D22',hairB:'#8A4526',green:'#7DB36B'};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k;
const E={io:k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,out:k=>1-Math.pow(1-k,3),in:k=>k*k*k,back:k=>1+2.2*Math.pow(k-1,3)+1.2*Math.pow(k-1,2),lin:k=>k};
const K=(t,a,d,e='io')=>E[e](clamp((t-a)/d));
const spring=(t,a,f=3,z=6)=>t<a?0:Math.exp(-z*(t-a))*Math.sin(2*Math.PI*f*(t-a));
function rng(s){let a=(s*2654435761)>>>0||1;return()=>{a^=a<<13;a>>>=0;a^=a>>>17;a^=a<<5;a>>>=0;return a/4294967296}}
// textura de papel
const tex=(()=>{const n=512,c=createCanvas(n,n),x=c.getContext('2d'),r=rng(7),im=x.createImageData(n,n);
 for(let i=0;i<n*n;i++){const v=r();im.data[i*4]=im.data[i*4+1]=im.data[i*4+2]=v>.5?255:0;im.data[i*4+3]=Math.abs(v-.5)*34}
 x.putImageData(im,0,0);
 for(let i=0;i<420;i++){x.strokeStyle=r()>.5?'rgba(255,255,255,.13)':'rgba(30,20,20,.10)';x.lineWidth=.7+r();const a=r()*n,b=r()*n,g=r()*6.3,l=8+r()*22;x.beginPath();x.moveTo(a,b);x.quadraticCurveTo(a+Math.cos(g)*l,b+Math.sin(g)*l,a+Math.cos(g+.6)*l*1.6,b+Math.sin(g+.6)*l*1.6);x.stroke()}
 return c})();
let pat=null,patCtx=null;const grain=x=>{if(patCtx!==x){pat=x.createPattern(tex,'repeat');patCtx=x}return pat};
// polígono recortado a tesoura (cantos arredondados + leve imperfeição)
function cut(pts,r=14,seed=1,j=3){const R=rng(seed+11),p=pts.map(([a,b])=>[a+(R()-.5)*2*j,b+(R()-.5)*2*j]),q=new Path2D(),n=p.length;
 for(let i=0;i<n;i++){const A=p[(i+n-1)%n],B=p[i],D=p[(i+1)%n];const la=Math.hypot(A[0]-B[0],A[1]-B[1]),ld=Math.hypot(D[0]-B[0],D[1]-B[1]);const rr=Math.min(Array.isArray(r)?r[i]:r,la/2,ld/2);
  const s=[B[0]+(A[0]-B[0])/la*rr,B[1]+(A[1]-B[1])/la*rr],e=[B[0]+(D[0]-B[0])/ld*rr,B[1]+(D[1]-B[1])/ld*rr];i?q.lineTo(...s):q.moveTo(...s);q.quadraticCurveTo(B[0],B[1],e[0],e[1])}q.closePath();return q}
const box=(x,y,w,h,r=14,seed=1,j=3)=>cut([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],r,seed,j);
const circ=(x,y,r,ry=r)=>{const p=new Path2D();p.ellipse(x,y,r,ry,0,0,7);return p};
const svg=s=>new Path2D(s);
function paper(x,p,col,e=1,o={}){x.save();if(e>0){x.shadowColor=`rgba(12,14,34,${o.sh||.38})`;x.shadowBlur=9+13*e;x.shadowOffsetX=4+4*e;x.shadowOffsetY=6+9*e}
 x.fillStyle=col;x.fill(p);x.shadowColor='transparent';if(!o.flat){x.fillStyle=grain(x);x.fill(p)}
 if(!o.noedge){x.clip(p);x.lineWidth=4;x.save();x.translate(1.6,2);x.strokeStyle='rgba(255,255,255,.38)';x.stroke(p);x.restore();x.translate(-1.4,-1.8);x.strokeStyle='rgba(20,10,30,.16)';x.stroke(p)}x.restore()}
const at=(x,a,b,s,r,f)=>{x.save();x.translate(a,b);if(r)x.rotate(r);if(s!==1)Array.isArray(s)?x.scale(...s):x.scale(s,s);f();x.restore()};
function text(x,s,a,b,sz,col,o={}){x.font=`${o.w||800} ${sz}px ${o.f||'Gab'}`;x.textAlign=o.al||'center';x.textBaseline=o.bl||'middle';x.fillStyle=col;x.fillText(s,a,b)}
const tw=(x,s,sz,o={})=>{x.font=`${o.w||800} ${sz}px ${o.f||'Gab'}`;return x.measureText(s).width};
// barbante
function spline(p,n=14){const o=[];for(let i=0;i<p.length-1;i++){const a=p[i-1]||p[i],b=p[i],c=p[i+1],d=p[i+2]||c;for(let k=0;k<n;k++){const t=k/n,f=q=>.5*(2*b[q]+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(3*b[q]-a[q]-3*c[q]+d[q])*t*t*t);o.push([f(0),f(1)])}}o.push(p[p.length-1]);return o}
function string(x,pts,prog=1,o={}){if(prog<=0)return null;const w=o.w||14,s=o.raw?pts:spline(pts);let L=0;const d=[0];for(let i=1;i<s.length;i++){L+=Math.hypot(s[i][0]-s[i-1][0],s[i][1]-s[i-1][1]);d.push(L)}
 const M=L*clamp(prog),q=new Path2D();q.moveTo(...s[0]);let e=s[0];for(let i=1;i<s.length;i++){if(d[i]<=M){q.lineTo(...s[i]);e=s[i]}else{const k=(M-d[i-1])/(d[i]-d[i-1]);e=[lerp(s[i-1][0],s[i][0],k),lerp(s[i-1][1],s[i][1],k)];q.lineTo(...e);break}}
 x.save();x.lineCap=x.lineJoin='round';if(!o.nosh){x.shadowColor='rgba(12,14,34,.42)';x.shadowBlur=9;x.shadowOffsetX=5;x.shadowOffsetY=9}x.strokeStyle=C.redD;x.lineWidth=w;x.stroke(q);x.shadowColor='transparent';x.strokeStyle=C.red;x.lineWidth=w*.74;x.stroke(q);
 x.lineCap='butt';x.setLineDash([w*.28,w*.5]);x.strokeStyle='rgba(255,170,150,.75)';x.lineWidth=w*.42;x.stroke(q);x.restore();return e}
function brass(x,a,b,r=15){x.save();x.shadowColor='rgba(12,14,34,.5)';x.shadowBlur=6;x.shadowOffsetX=2;x.shadowOffsetY=4;const g=x.createRadialGradient(a-r*.35,b-r*.4,1,a,b,r);g.addColorStop(0,'#FFF0B8');g.addColorStop(.45,'#E5B548');g.addColorStop(1,'#9C6B1E');x.fillStyle=g;x.beginPath();x.arc(a,b,r,0,7);x.fill();x.restore()}
// furo de furador
function hole(x,a,b,r,ry=r,look=[0,0],sheen=true){if(ry<2.5){x.save();x.strokeStyle='#241426';x.lineWidth=6;x.lineCap='round';x.beginPath();x.moveTo(a-r,b);x.quadraticCurveTo(a,b+5,a+r,b);x.stroke();x.restore();return}
 const p=circ(a,b,r,ry);x.save();x.fillStyle='#1A1230';x.fill(p);x.clip(p);x.strokeStyle='rgba(0,0,0,.55)';x.lineWidth=9;x.save();x.translate(2,4);x.stroke(p);x.restore();
 if(sheen){x.fillStyle='#FFFDF6';x.beginPath();x.arc(a+look[0]*r*.5,b+look[1]*ry*.5,r*.36,0,7);x.fill()}x.restore();
 x.save();x.strokeStyle='rgba(255,255,255,.35)';x.lineWidth=2.5;x.beginPath();x.ellipse(a,b+1.5,r+1,ry+1,0,.4,2.6);x.stroke();x.restore()}
function limb(x,A,B,w,col,e=1,seed=3){const g=Math.atan2(B[1]-A[1],B[0]-A[0]),L=Math.hypot(B[0]-A[0],B[1]-A[1]);at(x,A[0],A[1],1,g,()=>paper(x,box(-w/2,-w/2,L+w,w,w/2,seed,2),col,e))}
const PEOPLE={
 davi:{skin:C.skinA,skinD:C.skinAD,hair:C.hairA,shirt:C.blue,shirtD:C.blueD},
 beto:{skin:C.skinB,skinD:C.skinBD,hair:C.hairB,shirt:C.yellow,shirtD:C.yellowD}};
// boneco articulado; origem = base do pescoço
function person(x,who,o){const q=PEOPLE[who],m=o.mouth||0,md=o.mood||'ok',lk=o.look||[0,0];
 const arm=(a,front)=>{if(!a)return;const col=q.shirt;limb(x,a.s,a.e,74,q.shirtD,.8,5);const g=Math.atan2(a.h[1]-a.e[1],a.h[0]-a.e[0]);const cu=[lerp(a.e[0],a.h[0],.55),lerp(a.e[1],a.h[1],.55)];limb(x,cu,a.h,46,q.skin,.7,8);limb(x,a.e,cu,68,col,.9,6);
  if(a.under)a.under();at(x,a.h[0],a.h[1],1,g,()=>{paper(x,box(-30,-36,82,72,32,9,2),q.skin,.8);const f=a.flip?-1:1;at(x,2,-24*f,1,-.9*f,()=>paper(x,box(-12,-14,58,28,14,4,1),q.skin,.4))});brass(x,a.e[0],a.e[1],13)};
 if(o.back)arm(o.back);
 // tronco
 paper(x,svg('M-62 -30 C-150 -14 -232 10 -250 92 L-262 520 L262 520 L250 92 C232 10 150 -14 62 -30 Z'),q.shirt,1.6);
 if(who==='beto'){x.save();x.fillStyle='rgba(233,55,44,.85)';const r=rng(5);for(let i=0;i<26;i++){const a=-215+r()*430,b=40+r()*430;x.beginPath();for(let k=0;k<5;k++){x.moveTo(a,b);x.ellipse(a+Math.cos(k*1.257)*11,b+Math.sin(k*1.257)*11,8,6,k*1.257,0,7)}x.fill()}x.restore()}
 else{x.save();x.strokeStyle='rgba(28,35,80,.25)';x.lineWidth=4;x.setLineDash([12,9]);x.beginPath();x.moveTo(0,40);x.lineTo(0,520);x.stroke();x.restore()}
 paper(x,box(-52,-96,104,130,40,2,1),q.skinD,.3);
 paper(x,cut([[-70,-34],[-4,48],[-60,84],[-118,-8]],8,4,1),who==='beto'?q.shirtD:C.paper,.6);paper(x,cut([[70,-34],[4,48],[60,84],[118,-8]],8,6,1),who==='beto'?q.shirtD:C.paper,.6);
 if(who==='davi'&&!o.nobadge){string(x,[[-84,-6],[-60,110],[0,212]],1,{w:8});string(x,[[84,-6],[60,110],[0,212]],1,{w:8});at(x,0,268+(o.badge||0),1,.04,()=>{paper(x,box(-62,-58,124,132,10,3,1),C.paper,1);x.fillStyle=C.ink;x.fillRect(-46,-40,92,20);x.fillStyle=q.skin;x.beginPath();x.arc(-24,10,20,0,7);x.fill();x.fillStyle=C.paperD;x.fillRect(8,-6,36,8);x.fillRect(8,12,30,8);text(x,'ESCRIVÃO',0,54,19,C.ink)})}
 // cabeça
 at(x,0,-70,o.hs||1,o.tilt||0,()=>{at(x,0,-120+(o.bob||0),1,0,()=>{
  paper(x,circ(-134,14,30,38),q.skinD,.7);paper(x,circ(134,14,30,38),q.skinD,.7);
  if(who==='davi')paper(x,svg('M-136 0 C-160 -80 -148 -150 -96 -172 C-70 -204 -20 -196 0 -190 C30 -212 84 -196 100 -170 C150 -150 158 -76 136 0 Z'),q.hair,1);
  paper(x,svg('M-130 -84 C-128 -132 -70 -146 0 -146 C70 -146 128 -132 130 -84 L126 52 C122 122 58 150 0 150 C-58 150 -122 122 -126 52 Z'),q.skin,1.1);
  if(who==='davi')paper(x,svg('M-138 -62 C-150 -130 -110 -186 -40 -178 C0 -200 70 -196 104 -160 C142 -136 146 -90 136 -62 C126 -96 112 -108 92 -104 C70 -88 46 -112 22 -102 C-6 -88 -30 -112 -54 -100 C-84 -86 -122 -108 -138 -62 Z'),q.hair,.7);
  else{paper(x,svg('M-138 -40 C-156 -150 -90 -190 10 -186 C110 -190 158 -120 136 -40 C130 -86 120 -112 84 -116 C20 -96 -50 -128 -96 -108 C-122 -96 -130 -70 -138 -40 Z'),q.hair,.7);
   at(x,0,-138,1,-.03,()=>{x.save();x.strokeStyle=C.ink;x.lineWidth=9;x.beginPath();x.moveTo(-126,2);x.lineTo(126,2);x.stroke();x.restore();paper(x,box(-104,-20,92,56,24,3,1),C.ink,.6);paper(x,box(12,-20,92,56,24,4,1),C.ink,.6)})}
  // bochechas
  x.fillStyle=`rgba(233,70,60,${md==='culpa'||md==='choque'?.34:.2})`;for(const s of[-1,1]){x.beginPath();x.ellipse(s*82,52,25,17,0,0,7);x.fill()}
  // olhos
  const op=o.blink?0:1,big=md==='choque'?1.35:1,r=23*big;for(const s of[-1,1]){hole(x,s*54,-10,r,op?r*1.12:1,lk);
   if(who==='beto'&&op&&md!=='choque'){x.save();x.fillStyle=q.skinD;x.beginPath();x.ellipse(s*54,-18,30,21,0,Math.PI,0);x.fill();x.restore()}
   const bi={ok:[-56,.06],feliz:[-64,.0],culpa:[-60,.0],choque:[-82,-.1],bravo:[-48,-.3],esperto:[s>0?-70:-52,s>0?-.12:.14]}[md];at(x,s*56,bi[0]+(m*-5),1,s*(md==='culpa'?.3:bi[1]),()=>paper(x,box(-32,-8,64,17,8,2+s,1.5),q.hair,.35))}
  // nariz dobradura
  paper(x,cut([[-6,2],[22,46],[-18,48]],7,3,1),q.skinD,.45);
  // boca
  const my=94,mw=md==='choque'?30:lerp(46,36,m);
  if(m>.12||md==='choque'){const mh=md==='choque'?34:8+m*30;const p=svg(`M${-mw} ${my-4} Q0 ${my-12} ${mw} ${my-4} Q${mw*.8} ${my+mh} 0 ${my+mh} Q${-mw*.8} ${my+mh} ${-mw} ${my-4} Z`);x.save();x.fillStyle='#3A1020';x.fill(p);x.clip(p);x.fillStyle='#FFFDF6';x.fillRect(-mw,my-16,mw*2,15);x.fillStyle='#E0606A';x.beginPath();x.ellipse(0,my+mh+4,mw*.7,14,0,0,7);x.fill();x.restore()}
  else{x.save();x.strokeStyle='#3A1020';x.lineWidth=8;x.lineCap='round';x.beginPath();const c={ok:8,feliz:26,esperto:22,culpa:-14,bravo:-12}[md]??8;x.moveTo(-34,my-(c>0?4:-6));x.quadraticCurveTo(md==='esperto'?14:0,my+c,34,my-(c>0?4:-6)-(md==='esperto'?12:0));x.stroke();x.restore()}
  if(who==='beto')paper(x,svg('M0 58 C24 48 62 60 76 88 C46 84 20 86 0 78 C-20 86 -46 84 -76 88 C-62 60 -24 48 0 58 Z'),q.hair,.5);
  if(o.sweat>0)at(x,104,-60+o.sweat*70,1,0,()=>paper(x,svg('M0 -24 C14 -4 18 6 18 14 A18 18 0 0 1 -18 14 C-18 6 -14 -4 0 -24 Z'),'#A9DBEE',.5))
 })});
 if(o.front)arm(o.front);if(o.front2)arm(o.front2)}
// pasta rosa (autos)
function folder(x,w,h,o={}){const c=o.col||C.pink,cd=o.colD||C.pinkD;paper(x,cut([[-w/2,-h/2+4],[-w/2+6,-h/2-34],[-w/2+w*.36,-h/2-34],[-w/2+w*.42,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]],12,3,2),cd,o.e??1.4);
 paper(x,box(-w/2+16,-h/2-10,w-30,h-10,6,8,2),C.paper,.4);paper(x,box(-w/2,-h/2+16,w,h-16,12,5,2),c,.6);
 if(o.face)return;
 at(x,0,-h*.02,1,-.012,()=>{paper(x,box(-w*.36,-h*.24,w*.72,h*.5,6,6,2),C.paper,.4);const s=w/300;text(x,o.title||'INQUÉRITO',0,-h*(o.ty||.12),(o.ts||38)*s,C.ink);if(o.draw)o.draw(s);else{x.fillStyle=C.paperD;x.fillRect(-w*.28,h*.0,w*.56,9*s);x.fillRect(-w*.28,h*.08,w*.4,9*s)}});
 string(x,[[-w/2-4,h*.36],[-w*.2,h*.34],[0,h*.36],[w*.2,h*.34],[w/2+4,h*.36]],1,{w:9*w/300,nosh:1});at(x,0,h*.36,w/300,0,()=>{string(x,[[0,0],[-34,-22],[-44,4],[0,0]],1,{w:8,nosh:1});string(x,[[0,0],[34,-22],[44,4],[0,0]],1,{w:8,nosh:1});brassK(x)})}
const brassK=x=>{x.fillStyle=C.redD;x.beginPath();x.arc(0,0,8,0,7);x.fill()};
// arquivo de aço
function cabinet(x,open,o={}){paper(x,box(-400,-30,800,1200,16,4,2),C.petrolL,2);paper(x,box(-420,-52,840,60,14,7,2),'#5FB0A3',1);
 const fr=(y,k)=>{paper(x,box(-355,y,710,340,16,9+k,2),'#5FB0A3',1.2+k);x.save();x.strokeStyle='rgba(10,50,50,.28)';x.lineWidth=4;x.strokeRect(-330,y+26,660,288);x.restore();paper(x,box(-120,y+58,240,86,8,3,1),C.paperD,.6);paper(x,box(-108,y+68,216,66,4,3,1),C.paper,.1);text(x,o.lab||'ARQUIVO',0,y+102,34,C.ink);paper(x,box(-100,y+196,200,44,22,2,1),'#D9E3DF',1)};
 fr(400,0);x.save();x.fillStyle='#0C2E30';x.fillRect(-350,42,700,330);x.restore();
 if(open>0){const g=x.createLinearGradient(0,30,0,240);g.addColorStop(0,'#08201F');g.addColorStop(1,'#12403E');x.fillStyle=g;x.fillRect(-350,40,700,160+open*140);
  const cs=[C.yellow,C.blue,C.pink,C.green,C.kraft];for(let i=0;i<5;i++){const y=86+i*22*open;paper(x,cut([[-318+i*3,y+20],[-250+i*88,y+16],[-240+i*88,y-10],[-140+i*88,y-10],[-130+i*88,y+16],[318-i*3,y+20],[318,y+190],[-318,y+190]],8,i+2,2),cs[i],.7)}}
 if(o.inside)o.inside();
 at(x,0,48+open*165+170,1+open*.075,0,()=>{x.translate(0,-48-170);fr(48,open*.8)})}
// carimbo: tinta + ferramenta
const inkC={};function inkImg(lines,sz,col){const k=lines+sz+col;if(inkC[k])return inkC[k];const c=createCanvas(10,10),q=c.getContext('2d');const w=Math.max(...lines.map(l=>tw(q,l,sz,{w:900})))+sz*1.1,h=lines.length*sz*1.02+sz*.75;const d=createCanvas(w+40,h+40),y=d.getContext('2d');y.translate(20,20);y.strokeStyle=col;y.lineWidth=sz*.12;y.stroke(box(5,5,w-10,h-10,sz*.2,3,2));y.lineWidth=sz*.035;y.stroke(box(sz*.2,sz*.2,w-sz*.4,h-sz*.4,sz*.12,4,1));lines.forEach((l,i)=>text(y,l,w/2,h/2+(i-(lines.length-1)/2)*sz*1.02+sz*.04,sz,col,{w:900}));
 y.globalCompositeOperation='destination-out';const r=rng(9);for(let i=0;i<w*h/75;i++){y.globalAlpha=r()*.75;y.beginPath();y.arc(r()*w,r()*h,r()*r()*3.6,0,7);y.fill()}return inkC[k]={c:d,w:w+40,h:h+40}}
function stamp(x,t,hit,lines,a,b,o={}){const sz=o.sz||150,im=inkImg(lines,sz,o.col||C.red),rot=o.rot??-.1;
 if(t>=hit)at(x,a,b,1+.05*Math.exp(-(t-hit)*14),rot,()=>{if(o.plate)paper(x,box(-im.w/2-6,-im.h/2-6,im.w+12,im.h+12,16,5,3),C.paper,1.6);x.drawImage(im.c,-im.w/2,-im.h/2)});
 const d=t-hit;if(d>-.22&&d<.5){const up=d<0?E.in(clamp(-d/.22)):E.in(clamp((d-.08)/.42));at(x,a+up*160,b-up*1500,1+up*.35,rot*.4+up*.25,()=>{const w=Math.min(im.w*.8,560);paper(x,box(-46,-430,92,300,40,2,2),C.kraft,2.2);paper(x,circ(0,-440,84,78),C.kraft,1.4);paper(x,box(-w/2,-170,w,96,20,3,3),C.kraftD,1.6);paper(x,box(-w/2-14,-86,w+28,60,10,4,2),C.red,1.2)})}}
function torn(y,amp,seed,flip,slope=0){const r=rng(seed),p=[];for(let i=0;i<=54;i++)p.push([i*20,y+(r()-.5)*amp+Math.sin(i*.5+seed)*amp*.5+(i-27)*slope]);return p}
module.exports={W,H,C,clamp,lerp,E,K,spring,rng,cut,box,circ,svg,paper,at,text,tw,string,spline,brass,hole,limb,person,folder,cabinet,stamp,torn,grain,createCanvas,Path2D};
