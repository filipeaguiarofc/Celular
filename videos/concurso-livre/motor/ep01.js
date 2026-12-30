const L=require('./lib');const {W,H,C,clamp,lerp,E,K,spring,rng,cut,box,circ,svg,paper,at,text,tw,string,brass,hole,person,folder,cabinet,stamp,torn,createCanvas,Path2D}=L;
const T=require('./tempo.json');const ln=Object.fromEntries(T.lines.map(l=>[l.id,l]));
const w=(id,i)=>{const a=ln[id].words;return a[i<0?a.length+i:i][1]},s=id=>ln[id].t0,f=id=>ln[id].t1;
const amp=(v,t)=>{for(const l of T.lines)if(l.v===v&&t>=l.t0&&t<l.t1)return clamp((l.env[Math.floor((t-l.t0)*30)]||0)*1.15);return 0};
const blink=t=>{const q=(t+.7)%2.7;return q<.1};
const q15=t=>Math.floor(t*15+1e-4)/15;
let cam={x:0,y:0,z:1,r:0};const shakes=[];
const shake=(t,h,a=16)=>t<h?[0,0]:[Math.sin((t-h)*95)*a*Math.exp(-(t-h)*9),Math.cos((t-h)*83)*a*Math.exp(-(t-h)*9)];
const Z=(x,p,fn)=>{x.save();x.translate(540,960);x.rotate(cam.r);const k=1+(cam.z-1)*p;x.scale(k,k);x.translate(-540-cam.x*p,-960-cam.y*p);fn();x.restore()};
function wall(x,c,d,o={}){x.fillStyle=c;x.fillRect(0,0,W,H);x.fillStyle=L.grain(x);x.fillRect(0,0,W,H);const g=x.createRadialGradient(430,650,150,540,900,1350);g.addColorStop(0,'rgba(255,255,255,.13)');g.addColorStop(.45,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(8,8,40,.42)');x.fillStyle=g;x.fillRect(0,0,W,H);if(d)Z(x,.35,()=>{for(const[a,b,r,sd]of d)paper(x,blob(a,b,r,sd),o.col,.9,{sh:.22})})}
const blob=(a,b,r,sd)=>{const R=rng(sd),n=9,p=[];for(let i=0;i<n;i++){const g=i/n*6.283,k=r*(.78+R()*.4);p.push([a+Math.cos(g)*k,b+Math.sin(g)*k])}return cut(p,r*.36,sd,0)};
// ---------- cenas
const HIT=w('h2',-1)+.06,SLAM=1.0;
function drawerScene(x,t,o){ // Davi atrás do arquivo
 const u=q15(t);wall(x,C.petrol,[[120,420,300,3],[980,820,330,8],[900,150,200,5]],{col:'#2B8178'});
 const op=o.open(u);
 Z(x,.8,()=>at(x,540,o.ny||925,1.12,0,()=>person(x,'davi',{nobadge:1,mood:o.mood(u),look:o.look(u),blink:blink(u),tilt:o.tilt?o.tilt(u):Math.sin(u*2)*.03,bob:o.bob?o.bob(u):0,sweat:o.sweat?o.sweat(u):0})));
 Z(x,1,()=>at(x,540,1000,1,0,()=>cabinet(x,op,{inside:o.inside&&(()=>o.inside(u,op))})));
 if(o.over)Z(x,1.15,()=>o.over(u))}
function dropFolder(x,u,a,slam,title){const k=K(u,a,slam-a-.25,'in');if(u<slam){const y=lerp(20,190,k),r=lerp(-.06,.02,k);at(x,10,y,1,r,()=>folder(x,420,300,{title}));for(const s of[-1,1]){const h=[10+s*205,y-70+s*r*200];L.limb(x,[s*290,-60],[s*285,h[1]-50],70,C.blue,1,4);L.limb(x,[s*283,h[1]-45],h,46,L.C.skinA,.7,5);at(x,h[0],h[1],1,s*.2,()=>paper(x,box(-34,-38,68,76,30,6,2),C.skinA,.8))}}}
function s1(x,t){const sh=shake(t,SLAM,14),s2=shake(t,HIT,26);cam={x:sh[0]+s2[0],y:sh[1]+s2[1]+lerp(40,0,K(t,0,1.4)),z:lerp(1.16,1.02,K(t,.1,1.5))+.05*K(t,HIT,.12,'out'),r:s2[0]*.0006};
 drawerScene(x,t,{open:u=>1-K(u,SLAM-.16,.16,'in'),mood:u=>u<HIT?'culpa':'choque',look:u=>u<.5?[0,.9]:u<1.2?[-.2,.6]:u<1.9?[-1,0]:u<2.7?[1,0]:[0,-.3],
  inside:u=>dropFolder(x,u,-.15,SLAM-.02),sweat:u=>u>1.4&&u<HIT?((u-1.4)*.7)%1:0,
  over:u=>{const k=K(u,w('h1',2)-.1,.45,'back');if(k>0)at(x,560,lerp(-300,345,k),1,-.05+spring(u,w('h1',2)+.2,1.4,3)*.05,()=>{string(x,[[-150,-900],[-150,-120]],1,{w:9});string(x,[[150,-900],[150,-120]],1,{w:9});const p=[[-340,-140],[340,-140],[340,130]];for(let i=0;i<=16;i++)p.push([340-i*42.5,i%2?152:128]);paper(x,cut(p,2,3,1),C.paper,2);text(x,'VALOR RECEBIDO',0,-82,42,C.ink,{f:'CourB',w:700});x.strokeStyle=C.ink;x.lineWidth=3;x.setLineDash([10,8]);x.beginPath();x.moveTo(-300,-48);x.lineTo(300,-48);x.stroke();x.setLineDash([]);text(x,'R$ 0,00',0,36,142,C.ink)})}});
 Z(x,1.1,()=>stamp(x,q15(t),HIT,['CRIME'],540,1110,{sz:230,plate:1,rot:-.09}))}
const T2=s('a1')-.32,T3=s('b1')-.42,T3b=f('b3')+.12,T4=s('c1')-.3,T5=s('d1')-.32,T6=s('e1')-.32,T7=s('f1')-.32,T8=s('g1')-.3,T9=s('i1')-.32,T10=s('j1')-.36;
const RING=f('a2')-.75;
function phone(x,on=1){paper(x,box(-46,-88,92,176,20,2,1),C.ink,1);x.fillStyle=on?'#BFE8DF':'#39406F';x.fill(box(-36,-70,72,140,8,2,0))}
function s2(x,t){const u=q15(t);cam={x:lerp(-30,30,K(t,T2,4)),y:lerp(-20,120,K(t,RING-.5,.9)),z:lerp(1.0,1.12,K(t,T2,3.4))+.16*K(t,RING-.5,.9),r:0};
 wall(x,C.petrol);
 Z(x,.45,()=>{paper(x,box(70,560,370,470,12,2,3),C.paper,1.4);const g=x.createLinearGradient(0,580,0,1010);g.addColorStop(0,'#5B5CA6');g.addColorStop(.55,'#F0817A');g.addColorStop(1,'#F9C860');x.save();x.beginPath();x.rect(94,584,322,422);x.clip();x.fillStyle=g;x.fillRect(90,580,330,430);paper(x,circ(300,930-K(u,T2,5)*-50,58),'#FFE08A',.2);const R=rng(4);for(let i=0;i<7;i++)paper(x,box(84+i*50,860+R()*70,56,300,3,i,2),i%2?C.ink:C.inkL,.6);x.restore();paper(x,box(246,574,16,440,3,2,1),C.paper,.6);for(let i=0;i<5;i++)paper(x,box(78,570+i*26,354,20,3,i,1.5),C.paperD,.5);
  // relógio 18h
  at(x,860,690,1,0,()=>{paper(x,circ(0,0,118),C.ink,1.6);paper(x,circ(0,0,98),C.paper,.2);x.fillStyle=C.ink;for(let i=0;i<12;i++){x.save();x.rotate(i*Math.PI/6);x.fillRect(-4,-88,8,i%3?12:22);x.restore()}const k=K(u,s('a2')+.1,1.1,'io'),mn=lerp(-50,0,k)/60;at(x,0,0,1,Math.PI*2*(18+mn)/12,()=>paper(x,box(-7,-54,14,66,6,1,1),C.ink,.4));at(x,0,0,1,Math.PI*2*mn,()=>paper(x,box(-5,-80,10,94,5,2,1),C.ink,.5));brass(x,0,0,11)});
  at(x,860,930,1,.02,()=>{paper(x,box(-82,-88,164,170,6,3,2),C.paper,1);paper(x,box(-82,-88,164,50,6,4,2),C.red,.2);text(x,'DEZ',0,-62,34,C.paper);text(x,'SEX',0,20,74,C.ink)})});
 Z(x,.85,()=>{const ty=Math.sin(u*22)*12*(u<RING?1:0);const at2=u>RING+.15;at(x,520,1010,1.02,0,()=>person(x,'davi',{mood:at2?'ok':'feliz',look:at2?[.9,.9]:[-.2,.8],blink:blink(u),tilt:at2?.07:Math.sin(u*2.4)*.03,mouth:0,front:{s:[-205,90],e:[-250,270],h:[-90,238+ty],flip:1},front2:{s:[205,90],e:[250,270],h:[90,238-ty]}}))});
 Z(x,1,()=>{paper(x,box(-120,1290,1320,900,10,3,3),C.kraft,2);paper(x,box(-120,1290,1320,40,6,4,2),'#DDB07C',.3);
  paper(x,box(380,1262,300,34,8,2,1),C.paperD,1);for(let i=0;i<11;i++){x.fillStyle=C.ink;x.globalAlpha=.55;x.fillRect(394+i*25,1270,18,8);x.globalAlpha=1}
  const cs=[C.yellow,C.pink,C.blue,C.pink,C.kraft,C.green];cs.forEach((c,i)=>at(x,190+(i%2?8:-6),1278-i*40,1,(i%3-1)*.02,()=>{paper(x,box(-150,-20,300,36,6,i,2),c,.9);paper(x,box(-138,-8,276,10,2,i,1),C.paper,.1)}));
  const v=u>RING?Math.sin(u*70)*5:0;at(x,870+v,1262,1,-.04+v*.006,()=>{paper(x,box(-98,-16,196,40,14,3,1),C.ink,1.2);x.fillStyle=u>RING&&Math.floor(u*8)%2?'#FFE08A':'#BFE8DF';x.fill(box(-84,-10,168,10,4,2,0))});
  if(u>RING)for(let i=0;i<3;i++){const g=-1.57+(i-1)*.6,l=((u-RING)*3+i*.2)%1;x.save();x.strokeStyle=C.yellow;x.lineWidth=13;x.lineCap='round';x.globalAlpha=1-l*.7;x.beginPath();x.moveTo(870+Math.cos(g)*(80+l*50),1240+Math.sin(g)*(60+l*50));x.lineTo(870+Math.cos(g)*(125+l*60),1240+Math.sin(g)*(105+l*60));x.stroke();x.restore()}});
 const k=K(u,w('a1',3)-.15,.5,'back')*(1-K(u,RING-.55,.35,'in'));if(k>0)Z(x,.2,()=>at(x,540,lerp(-200,372,k),1,spring(u,w('a1',3)+.1,1.3,2.6)*.07-.02,()=>{string(x,[[-230,-800],[-230,-85]],1,{w:10});string(x,[[230,-800],[230,-85]],1,{w:10});paper(x,box(-330,-100,660,210,18,3,3),C.paper,2);brass(x,-230,-72,13);brass(x,230,-72,13);text(x,'Davi',0,-22,104,C.ink,{w:900});text(x,'Escrivão de Polícia',0,62,46,C.redD,{w:700})}))}
const POP=w('b1',4);
function s3(x,t){const u=q15(t),aB=amp('santa',u),aD=amp('alex',u);cam={x:0,y:0,z:lerp(1,1.05,K(t,T3,6,'lin')),r:0};const talkD=t>s('b3')-.1;
 const inS=K(t,T3+.05,.5,'out');wall(x,C.petrol,[[950,1500,300,4],[100,1150,220,9]],{col:'#2B8178'});
 const cul=talkD?'culpa':'ok';
 Z(x,1,()=>at(x,470,1420+(1-inS)*300,1.12,0,()=>person(x,'davi',{mood:cul,mouth:aD,look:talkD?(u%1.6<.8?[-.7,.5]:[.4,.6]):[.6,-.8],blink:blink(u),tilt:-.05+aD*.05,bob:-aD*8,sweat:u>s('b2')?((u-s('b2'))*.55)%1:0,front:{s:[205,90],e:[300,150],h:[178,-120],under:()=>at(x,160,-150,.95,.12,()=>phone(x))}})));
 // painel do Beto
 const edge=torn(880,16,5,0,-3.2),y0=(1-inS)*-1000;x.save();x.translate(0,y0);const p=new Path2D();p.moveTo(-20,-20);p.lineTo(W+20,-20);[...edge].reverse().forEach(q=>p.lineTo(q[0],q[1]+15));p.closePath();paper(x,p,C.paper,3);
 const c=new Path2D();c.moveTo(-20,-20);c.lineTo(W+20,-20);[...edge].reverse().forEach((q,i)=>c.lineTo(q[0],q[1]-3-(i%3)*3));c.closePath();x.save();x.clip(c);x.fillStyle=C.pink;x.fillRect(0,0,W,1000);x.fillStyle=L.grain(x);x.fillRect(0,0,W,1000);paper(x,blob(180,350,260,4),'#F7B1C1',.6,{sh:.15});paper(x,blob(960,600,240,7),'#F7B1C1',.6,{sh:.15});
 Z(x,1,()=>at(x,590,760,1.12,0,()=>person(x,'beto',{mood:'esperto',mouth:aB,look:talkD?[-.3,.8]:[-.4,.3],blink:blink(u+1.1),tilt:.05-aB*.07,bob:-aB*10,front:{s:[205,90],e:[300,170],h:[178,-120],under:()=>at(x,160,-150,.95,.12,()=>phone(x))}})));x.restore();x.restore();
 // barbante-telefone vibrando com a voz
 const A=[805,610+y0*.4],B=[700,1330],pts=[],wv=(aB*1+aD*1)*26,dir=aD>0?1:-1;for(let i=0;i<=40;i++){const k=i/40,env=Math.sin(k*Math.PI);pts.push([lerp(A[0],B[0],k)+env*230+Math.sin(k*26+dir*u*30)*wv*env,lerp(A[1],B[1],k)+env*20])}string(x,pts,K(t,T3+.3,.45),{raw:1,w:15});
 const nm=(tx,a,b,c2,r)=>at(x,a,b,1,r,()=>{const wd=tw(x,tx,44)+50;paper(x,box(-wd/2,-36,wd,72,10,3,2),c2,1);text(x,tx,0,3,44,C.ink)});
 nm('Beto, o amigo',250,300+y0,C.paper,-.04);
 const k=K(u,POP-.1,.4,'back'),gone=K(u,f('b3')-.1,.3,'in');if(k>0)at(x,205-gone*50,905+gone*1100,k*(.92),-.12+spring(u,POP,2,4)*.1,()=>folder(x,330,250,{title:'INQUÉRITO',ts:42,draw:s=>{text(x,'o primo do Beto',0,28*s,26*s,C.redD,{w:700})}}))}
const SL2=T3b+.62;
function s3b(x,t){const sh=shake(t,SL2,20);cam={x:sh[0],y:sh[1]+130,z:1.22,r:0};drawerScene(x,t,{open:u=>1-K(u,SL2-.14,.14,'in'),mood:()=>'culpa',look:u=>u<SL2?[0,1]:[-.9,0],inside:u=>dropFolder(x,u,T3b-.1,SL2-.05)})}
function money(x){for(let i=2;i>=0;i--)at(x,i*9,-i*13,1,(i-1)*.07,()=>{paper(x,box(-120,-66,240,132,8,i+2,2),C.green,.9);x.strokeStyle='#D8EBCB';x.lineWidth=5;x.strokeRect(-102,-49,204,98);x.fillStyle='#D8EBCB';x.beginPath();x.arc(0,0,34,0,7);x.fill();text(x,'$',0,3,48,'#477A3A')});paper(x,box(-22,-86,44,166,4,3,2),C.paper,.5)}
function gift(x){paper(x,box(-88,-50,176,140,8,2,2),C.blue,1);paper(x,box(-104,-76,208,48,8,3,2),'#A9C9EA',.8);paper(x,box(-16,-76,32,166,3,3,1),C.yellow,.3);for(const s of[-1,1])at(x,s*34,-98,1,s*.5,()=>paper(x,circ(0,0,38,22),C.yellow,.7));paper(x,circ(0,-88,15),C.yellowD,.5)}
function bubble(x){paper(x,svg('M-120 -80 Q-124 -98 -100 -98 L100 -96 Q122 -96 120 -76 L122 30 Q122 52 98 52 L-20 52 L-62 98 L-60 52 L-98 52 Q-122 52 -120 30 Z'),C.pink,1);paper(x,heart(0,-22,1.05),C.red,.6)}
const heart=(a,b,s)=>{const p=new Path2D(),q=svg('M0 44 C-70 0 -56 -46 -26 -46 C-8 -46 0 -30 0 -24 C0 -30 8 -46 26 -46 C56 -46 70 0 0 44 Z');p.addPath(q,{a:s,b:0,c:0,d:s,e:a,f:b});return p};
function s4(x,t){const u=q15(t);const Q=s('c4')-.12;cam={x:0,y:0,z:lerp(1,1.05,K(t,T4,4,'lin'))-.0,r:0};wall(x,C.ink,[[150,300,280,3],[960,1100,340,6],[200,1650,300,5]],{col:'#262E63'});
 const out=K(u,Q,.4,'in');const R=[['c1',-1,'propina',money],['c2',-1,'presente',gift],['c3',-1,'favor',bubble]];
 R.forEach(([id,i,tx,ic],n)=>{const a=s(id),k=K(u,a-.08,.34,'back');if(k<=0)return;const y=420+n*330;Z(x,.7+n*.15,()=>at(x,540+(1-k)*(n%2?1100:-1100)+out*(n%2?1300:-1300),y,1,(n%2?.018:-.018),()=>{paper(x,box(-430,-135,860,270,20,n+2,4),[C.paper,C.paper,C.yellow][n],2);at(x,-265,4,1.05,-.04,()=>ic(x));text(x,tx,-95,6,112,C.ink,{al:'left',w:900});
   if(n<2)string(x,[[-440,40-n*20],[-150,-22],[120,34],[450,-30+n*20]],K(u,f(id)-.22,.24,'out'),{w:20});else{const e=[];for(let g=0;g<=26;g++){const a2=2.6+g/26*6.9;e.push([48+Math.cos(a2)*(178+g*1.1),6+Math.sin(a2)*(92+g*.6)])}string(x,e,K(u,f(id)-.3,.4,'out'),{w:16})}}))});
 const k=K(t,Q+.2,.75);if(k>0){Z(x,1,()=>{const e=string(x,[[300,620],[330,420],[540,330],[760,430],[770,640],[600,800],[540,920],[540,1040]],k,{w:46});const d=K(u,Q+.85,.25,'back');if(d>0)at(x,540,1190,d,0,()=>{paper(x,circ(0,0,62),C.red,2);for(const a of[-1,1])hole(x,a*20,-4,11,13,[0,0])})})}}
function s5(x,t){const u=q15(t),PR=w('d1',3),NO=w('d2',1);const sh=shake(t,NO+.05,22);cam={x:sh[0],y:sh[1],z:lerp(1,1.07,K(t,T5,4,'lin')),r:0};wall(x,C.pink,[[960,300,260,3],[90,1500,320,6],[80,500,180,8]],{col:'#F7B1C1'});
 Z(x,1,()=>at(x,540,800,1,-.025,()=>{paper(x,box(-440,-500,880,960,14,3,4),C.paper,2.4);paper(x,box(-440,-500,880,120,14,4,3),C.ink,.2);text(x,'QUESTÃO 17',-390,-438,52,C.paper,{al:'left'});for(let i=0;i<5;i++){x.fillStyle=i%2?C.paper:C.yellow;x.fillRect(200+i*40,-452,24,28)}
  text(x,'O crime do Davi foi:',-390,-300,66,C.ink,{al:'left'});
  const op=[['A','Prevaricação'],['B','Corrupção passiva','privilegiada'],['C','Nenhum crime']];op.forEach((o,i)=>{const y=-130+i*205;x.strokeStyle=C.ink;x.lineWidth=7;x.beginPath();x.arc(-330,y,52,0,7);x.stroke();if(i===0){const k=K(u,PR,.5,'lin');if(k>0){x.save();x.beginPath();x.arc(-330,y,46,0,7);x.clip();x.strokeStyle=C.ink;x.lineWidth=17;x.beginPath();for(let j=0;j<=k*14;j++){const q=[-380+j*7.4,y+(j%2?-50:50)];j?x.lineTo(...q):x.moveTo(...q)}x.stroke();x.restore()}}
   text(x,o[0],-330,y+3,54,i===0&&u>PR+.3?C.paper:C.ink);if(o[2]){text(x,o[1],-240,y-32,62,C.ink,{al:'left',w:600});text(x,o[2],-240,y+36,62,C.ink,{al:'left',w:600})}else text(x,o[1],-240,y+3,62,C.ink,{al:'left',w:600})});
  string(x,[[-420,-205],[-150,-120],[150,-150],[400,-50]],K(t,NO-.05,.16,'out'),{w:26});string(x,[[400,-215],[120,-120],[-160,-130],[-425,-45]],K(t,NO+.1,.16,'out'),{w:26});
  // lápis
  const j=K(u,PR-.4,.35,'out')-K(u,PR+.6,.35,'in');if(j>0){const wg=u>PR&&u<PR+.5?Math.sin(u*60)*26:0;at(x,-320+wg*.5+(1-j)*700,-130+wg+(1-j)*500,1,.5,()=>{paper(x,cut([[0,0],[-34,-90],[34,-90]],3,2,0),'#EBC79A',1.4);paper(x,cut([[0,2],[-12,-32],[12,-32]],2,2,0),C.ink,0);paper(x,box(-34,-560,68,474,4,3,1),C.yellow,1.6);x.fillStyle='rgba(120,70,0,.2)';x.fillRect(10,-558,24,470)})}
 }))}
// texto de lei com marca-texto sincronizado: tokens [palavra, grupo]
function law(x,tokens,x0,y0,wd,sz,lh,prog){x.font=`400 ${sz}px Cour`;const sp=sz*.6;let a=x0,b=y0;const pos=[];for(const[wo,g]of tokens){if(wo==='\n'){a=x0;b+=lh*1.25;continue}const q=wo.length*sp;if(a+q>x0+wd){a=x0;b+=lh}pos.push([wo,a,b,q,g]);a+=q+sp}
 const gr={};pos.forEach(p=>{if(p[4])(gr[p[4]]=gr[p[4]]||[]).push(p)});for(const g in gr){const k=prog[g]?prog[g]():0;if(k<=0)continue;const all=gr[g],tot=all.reduce((s,p)=>s+p[3]+sp,0);let m=tot*k;all.forEach((p,i)=>{const n=all[i+1],full=p[3]+(n&&n[2]===p[2]?sp+1:0),q=Math.min(full,m);m-=p[3]+sp;if(q>0){x.fillStyle=g==='r'?'#FBB3BC':'#FFE07A';x.fillRect(p[1]-3,p[2]-sz*.52,q+6,sz*1.02)}})}
 pos.forEach(p=>text(x,p[0],p[1],p[2],sz,C.ink,{f:p[4]?'CourB':'Cour',w:p[4]?700:400,al:'left'}));return pos}
const tk=(str)=>str.split(' ').map(q=>{const m=q.match(/^(.*)~(\w)$/);return m?[m[1],m[2]]:[q,'']});
const L317=tk('Se o funcionário~a pratica, deixa~b de~b praticar~b ou~b retarda~b ato~b de~b ofício,~b com infração de dever funcional, cedendo~r a~r pedido~r ou~r influência~r de~r outrem:~r \n Pena - detenção, de três meses a um ano, ou multa.');
const L319=tk('Retardar ou deixar de praticar, indevidamente, ato de ofício, ou praticá-lo contra disposição expressa de lei, para~r satisfazer~r interesse~r ou~r sentimento~r pessoal:~r');
function s6(x,t){const u=q15(t),ST=w('e4',4)+.08,sh=shake(t,ST,26);cam={x:sh[0],y:sh[1]+lerp(0,30,K(t,s('e3'),1)),z:lerp(1,1.1,K(t,T6,9,'lin')),r:0};wall(x,C.yellow,[[80,260,240,3],[1000,1500,330,6],[960,220,170,8]],{col:'#F8CC61'});const k=K(u,T6,.55,'out');
 Z(x,1,()=>at(x,540,790+(1-k)*300,1,.012,()=>{paper(x,box(-452,-535,904,1050,8,6,4),C.paperD,1.6);at(x,0,0,1,-.022,()=>{paper(x,box(-452,-540,904,1050,8,3,4),C.paper,1.8);for(const y of[-300,250])hole(x,-408,y,17,17,[0,0],false);
  text(x,'CÓDIGO PENAL',-355,-458,58,C.ink,{al:'left',w:900});text(x,'Decreto-Lei nº 2.848/1940',-355,-405,34,C.redD,{al:'left',w:600});const kk=K(u,w('e1',2)-.05,.3,'back');at(x,-355,-300,[Math.max(.01,kk),Math.max(.01,kk)],-.01,()=>{const q=tw(x,'Art. 317, § 2º',88,{w:900});paper(x,box(-14,-58,q+44,116,10,2,2),C.pink,.8);text(x,'Art. 317, § 2º',8,4,88,C.ink,{al:'left',w:900})});
  law(x,L317,-355,-160,770,45,63,{a:()=>K(u,w('e2',1),.3,'lin'),b:()=>K(u,w('e2',2),2.1,'lin'),r:()=>K(u,s('e3'),1.9,'lin')});string(x,[[-440,506],[-160,496],[180,508],[446,494]],k,{w:10})})}));
 Z(x,1.1,()=>stamp(x,u,ST,['CORRUPÇÃO','PASSIVA','PRIVILEGIADA'],530,1040,{sz:114,plate:1,rot:-.07}))}
function s7(x,t){const u=q15(t);cam={x:0,y:lerp(0,-10,K(t,T7,6)),z:lerp(1,1.06,K(t,T7,9,'lin')),r:0};wall(x,C.petrol,[[70,1100,300,4],[1000,1000,280,9]],{col:'#2B8178'});
 const IN=w('f3',8)-.05,SE=w('f3',10)-.05;const k=K(u,T7+.1,.5,'back');
 Z(x,.9,()=>at(x,540,1190,1.06,0,()=>{person(x,'davi',{nobadge:1,mood:u<w('f2',1)?'ok':u<IN?'esperto':'feliz',look:u<s('f2')?[0,-.9]:u<IN?[.9,.9]:[0,.8],blink:blink(u),tilt:Math.sin(u*1.6)*.05});
  }));
 // barbante sai do peito dele
 const it=(st,dx,lab,dr)=>{const e=K(u,st,.45,'back');if(e<=0)return;Z(x,1.05,()=>{const X=540+dx*300,Y=1160+Math.sin(u*2+dx)*6;string(x,[[540+dx*30,1270],[540+dx*160,1320],[X,Y+50]],e,{w:12});at(x,X,Y,e,dx*.06,()=>{paper(x,box(-128,-120,256,236,20,3+dx,3),C.paper,1.8);at(x,0,-26,1.25,0,()=>dr());text(x,lab,0,84,40,C.ink)})})};
 it(IN,-1,'interesse',()=>{paper(x,circ(0,0,46),C.yellow,.8);paper(x,circ(0,0,34),C.yellowD,.1);text(x,'$',0,3,48,C.paper)});it(SE,1,'sentimento',()=>paper(x,heart(0,2,1),C.red,.8));
 Z(x,1,()=>{paper(x,box(-100,1330,1280,900,10,3,3),C.kraft,2);paper(x,box(-100,1330,1280,36,6,4,2),'#DDB07C',.3)});
 Z(x,1,()=>at(x,540,lerp(-500,470,k),1,-.012,()=>{paper(x,box(-460,-240,920,500,12,4,4),C.paper,2);paper(x,box(-460,-240,920,120,12,6,3),C.yellow,.3);const a=K(u,w('f1',4),.25,'back');text(x,'Prevaricação',-415,-178,72,C.ink,{al:'left',w:900});if(a>0)at(x,318,-180,a,.03,()=>{paper(x,box(-120,-44,240,88,12,3,2),C.ink,.8);text(x,'Art. 319',0,3,52,C.paper)});law(x,L319,-410,-68,830,42,56,{r:()=>K(u,w('f3',6),2.6,'lin')})}));
 const z=K(u,s('f2')-.1,.35,'back')*(1-K(u,IN-.25,.2,'in'));if(z>0)at(x,860,1240,z,.06,()=>{phone(x,0);string(x,[[-80,-90],[0,0],[80,92]],K(u,w('f2',1),.2),{w:16});string(x,[[80,-90],[0,0],[-80,92]],K(u,w('f2',1)+.15,.2),{w:16})})}
function s8(x,t){const u=q15(t);cam={x:0,y:0,z:lerp(1.0,1.05,K(t,T8,7,'lin')),r:0};wall(x,C.ink,[[950,260,280,3],[110,900,300,6],[950,1600,300,5]],{col:'#262E63'});
 const cd=(st,y,col,ic,h1,h2,art,pen,pst,sd)=>{const k=K(u,st,.4,'back');if(k<=0)return;
  const pk=K(u,pst,.4,'back');if(pk>0)Z(x,.95,()=>at(x,560,y+lerp(80,262,pk),1,sd*.012,()=>{paper(x,box(-370,-86,740,172,16,3,3),C.paper,1.4);const j=pen[0],bw=tw(x,j,112,{w:900})+50;text(x,'detenção',-330,24,68,C.ink,{al:'left',w:700});const X0=-330+tw(x,'detenção',68,{w:700})+22;const pp=1+.18*Math.max(0,spring(u,pst+.62,2.4,5));at(x,X0+bw/2,20,pp,-.03*sd,()=>{paper(x,box(-bw/2,-52,bw,104,12,4,2),C.red,.9);text(x,j,0,5,96,C.paper,{w:900})});text(x,'multa',X0+bw+20,24,68,C.ink,{al:'left',w:700})}));
  Z(x,1,()=>at(x,540+(1-k)*sd*1200,y,1,sd*-.012,()=>{paper(x,box(-450,-185,900,370,22,5,4),col,2.2);at(x,-300,0,1.35,-.05*sd,()=>ic());text(x,h1,-150,-92,78,C.ink,{al:'left',w:900});h2.forEach((q,i)=>text(x,q,-150,-8+i*54,50,C.ink,{al:'left',w:600}));text(x,art,-150,-8+h2.length*54+10,42,col===C.pink?C.redD:'#7A4A00',{al:'left',w:800})}))};
 cd(s('g1')-.1,405,C.pink,()=>phone(x),'Alguém pediu',['Corrupção passiva','privilegiada'],'Art. 317, § 2º',['ou'],w('g2',-3)-.55,1);
 cd(w('g1',3)-.1,960,C.yellow,()=>paper(x,heart(0,0,1.35),C.red,1),'Ninguém pediu',['Prevaricação'],'Art. 319',['e'],w('g3',2)-.2,-1);
 string(x,[[1010,-40],[1050,240],[985,405],[1050,690],[985,960]],K(t,s('g1'),1.3),{w:15});if(u>s('g1')+.25)brass(x,975,405,16);if(u>w('g1',3)+.25)brass(x,975,960,16)}
const OP=w('i2',2)-.1;
function s9(x,t){const NM=w('i2',4);const sh=shake(t,w('i2',-1),12);cam={x:sh[0],y:sh[1]+lerp(0,70,K(t,OP,1)),z:lerp(1.02,1.2,K(t,OP,1.6)),r:0};
 drawerScene(x,t,{ny:875,open:u=>K(u,OP,.3,'out'),mood:u=>u<OP?'ok':'choque',look:u=>u<OP?[Math.sin(u*3),-.4]:[0,1],bob:u=>-26*Math.max(0,spring(u,OP+.2,1.5,4)),
  inside:(u,op)=>{const k=K(u,OP+.15,.55,'back');if(k>0)at(x,0,lerp(330,62,k),1,-.03+spring(u,OP+.5,1.6,3)*.06,()=>folder(x,560,440,{title:'PROCESSO',ts:36,ty:.155,draw:q=>{at(x,-120,62,.44,-.03,()=>{paper(x,box(-120,-150,240,270,8,3,2),C.blue,.6);x.save();x.beginPath();x.rect(-112,-142,224,254);x.clip();x.translate(0,120);x.scale(.78,.78);person(x,'davi',{mood:'culpa',look:[0,0]});x.restore()});text(x,'DAVI',72,40,92,C.red,{w:900});x.fillStyle=C.paperD;x.fillRect(-20,94,180,12)}}))}})}
// marca: a pasta com dois furos e sorriso de barbante
function logo(x,o={}){const a=o.eyes??1,b=o.smile??1;folder(x,430,350,{face:1,e:o.e??2});for(const sd of[-1,1])if(a>0)hole(x,sd*82,-18,32*Math.min(1,a),o.blink?1:36*Math.min(1,a),o.look||[0,0]);
 string(x,[[-150,52],[-88,104],[0,122],[88,104],[150,52]],b,{w:19});if(b>=1){for(const sd of[-1,1]){string(x,[[sd*150,52],[sd*172,26],[sd*146,16],[sd*136,44],[sd*166,70]],1,{w:12})}}}
const HUN=w('j2',3)+.12,URL=w('j3',3)-.12,TAP=f('j3')+.25;
function s10(x,t){const u=q15(t);const D=T10+.35,EY=D+.36,SM=EY+.22;const s1=shake(t,D,10),s2=shake(t,HUN,20);cam={x:s1[0]+s2[0],y:s1[1]+s2[1],z:1+.03*K(t,T10,8,'lin'),r:0};
 wall(x,C.petrol,[[130,330,300,3],[960,620,330,6],[180,1500,340,9],[950,1600,250,4]],{col:'#2B8178'});const k=K(u,T10+.05,.32,'in');
 Z(x,1,()=>{const sq=spring(u,D,3,7)*.08;at(x,540,lerp(-400,480,k),[1.12*(1+sq),1.12*(1-sq)],-.03+Math.sin(u*2)*.012,()=>{const e=u<EY?0:K(u,EY,.18,'back');logo(x,{eyes:e,smile:K(t,SM,.45),blink:blink(u+.4)&&u>SM+.5,look:u>URL?[0,.9]:[0,0]})});
  const sl=(i,y,a,b,col)=>{const q=K(u,w('j1',i)-.06,.3,'back');if(q<=0)return;x.save();x.globalAlpha=clamp(q*2);const A=tw(x,a+' ',118,{w:700}),B=tw(x,b,118,{w:900}),X=540-(A+B)/2,Y=y+(1-q)*60;text(x,a,X,Y,118,C.paper,{al:'left',w:700});text(x,b,X+A,Y,118,col,{al:'left',w:900});x.restore()};
  sl(0,790,'Estude','livre.',C.yellow);sl(2,915,'Estude','grátis.',C.yellow);
  stamp(x,u,HUN,['MATERIAL 100% GRÁTIS','PARA CONCURSOS'],540,1115,{sz:66,plate:1,rot:-.045});
  const b=K(u,URL,.4,'back');if(b>0){const on=u>=TAP,pr=u>=TAP-.07&&u<TAP+.08?.94:1+.02*Math.max(0,Math.sin((u-TAP)*5))*(on?1:0);at(x,540,1325,b*pr,-.008,()=>{paper(x,box(-465,-78,930,156,34,3,3),C.ink,2.2);const sz=82,P=[['concurso',C.paper],['livre',C.yellow],['.com.br',C.paper]],W0=P.reduce((n,q)=>n+tw(x,q[0],sz,{w:900}),0);let a=-W0/2;P.forEach(q=>{text(x,q[0],a,2,sz,q[1],{al:'left',w:900});a+=tw(x,q[0],sz,{w:900})});if(on)string(x,[[-W0/2,54],[-W0/6,48],[W0/6,56],[W0/2,48]],K(t,TAP,.3,'out'),{w:12,nosh:1})})}
  const h=K(u,TAP-.5,.42,'out')-K(u,TAP+.4,.4,'in');if(h>0)at(x,760+(1-h)*300,1445+(1-h)*600-(u>=TAP-.07&&u<TAP+.08?0:18),1.15,-.35,()=>{paper(x,box(-60,60,150,420,30,3,2),C.blue,1.6);paper(x,box(-56,20,130,150,44,4,2),C.skinA,1);paper(x,box(-46,-86,50,150,25,2,1),C.skinA,.8)})})}
const SC=[[0,s1],[T2,s2],[T3,s3],[T3b,s3b],[T4,s4],[T5,s5],[T6,s6],[T7,s7],[T8,s8],[T9,s9],[T10,s10]];
const END=T.dur;
// legendas
const caps=[];const clen=g=>g.reduce((n,q)=>n+q[0].length+1,-1);for(const l of T.lines){let seg=[],cur=[];for(const o of l.words){cur.push(o);if(/[,.?!:]$/.test(o[0])){seg.push(cur);cur=[]}}if(cur.length)seg.push(cur);
 for(let i=0;i<seg.length-1;)if(clen(seg[i])+clen(seg[i+1])<21&&!/[?!.]$/.test(seg[i][seg[i].length-1][0])){seg[i]=seg[i].concat(seg[i+1]);seg.splice(i+1,1)}else i++;
 for(const g of seg){const n=Math.ceil(clen(g)/21);let best=null;const go=(i,p)=>{if(p.length===n-1){const c=[...p,g.length],parts=[];let q=0;for(const z of c){parts.push(g.slice(q,z));q=z}if(parts.some(z=>!z.length))return;const m=Math.max(...parts.map(clen))+parts.slice(0,-1).filter(z=>/^(a|o|e|de|do|na|é|ou|um|por)$/i.test(z[z.length-1][0])).length*1.5;if(!best||m<best.m)best={m,parts};return}for(let j=i+1;j<g.length;j++)go(j,[...p,j])};go(0,[]);best.parts.forEach(z=>caps.push({v:l.v,ws:z,a:z[0][1],b:0,end:Math.max(z[z.length-1][2],0),id:l.id}))}}
caps.forEach((c,i)=>{const n=caps[i+1];c.b=n&&n.a-c.end<.25?n.a:c.end+.2});
function captions(x,t){const c=caps.find(c=>t>=c.a-.02&&t<c.b);if(!c||c.id==='j1'||c.id==='j3')return;const u=q15(t),sz=70,sp=20;const ws=c.ws.map(o=>o[0]),wd=ws.map(o=>tw(x,o,sz,{w:800})),tot=wd.reduce((a,b)=>a+b,0)+sp*(ws.length-1);const y={s3:1500}[sc(t)]||1440;const k=K(t,c.a-.02,.13,'out');const sc0=Math.min(1,930/tot);
 at(x,540,y,sc0*lerp(.86,1,k),((Math.round(c.a*10)%3)-1)*.012,()=>{paper(x,box(-tot/2-40,-62,tot+80,124,12,Math.round(c.a*7)%50+1,4),c.v==='santa'?C.pink:c.v==='alex'?'#C4DCF3':C.paper,2);let a=-tot/2;ws.forEach((o,i)=>{const on=t>=c.ws[i][1]-.03&&(i===ws.length-1||t<c.ws[i+1][1]-.03);if(on){paper(x,box(a-11,-47,wd[i]+22,94,10,i+3,2),C.red,0,{noedge:1})}text(x,o,a,4,sz,on?C.paper:C.ink,{al:'left'});a+=wd[i]+sp})})}
const sc=t=>{let n=0;SC.forEach((q,i)=>{if(t>=q[0])n=i});return SC[n][1].name};
const off=createCanvas(W,H),ox=off.getContext('2d');const TR=.36;
function frame(x,t){let i=0;SC.forEach((q,j)=>{if(t>=q[0])i=j});x.setTransform(1,0,0,1,0,0);const d=t-SC[i][0];const cutHard=SC[i][1]===s3b;
 if(i>0&&d<TR&&!cutHard){SC[i-1][1](x,t);ox.setTransform(1,0,0,1,0,0);SC[i][1](ox,t);const k=E.io(clamp(d/TR)),up=i%2,y=up?lerp(H+80,-90,k):lerp(-80,H+90,k);const e=torn(y,22,i,0,(1-k)*k*18*(up?1:-1));const mk=o=>{const p=new Path2D();const Y=up?H+60:-60;p.moveTo(-10,Y);e.forEach((q,n)=>p.lineTo(q[0]-(n?0:10)+(n===54?10:0),q[1]+o*(up?1:-1)+(o?((n*7)%5)*3:0)));p.lineTo(W+10,Y);p.closePath();return p};paper(x,mk(0),C.paper,3);x.save();x.clip(mk(20));x.drawImage(off,0,0);x.restore()}
 else SC[i][1](x,t);
 captions(x,t)}
module.exports={caps,frame,END,SC,logo,HIT,SLAM,SL2,RING,TAP,HUN,URL,OP,times:{T2,T3,T3b,T4,T5,T6,T7,T8,T9,T10,ST:w('e4',4)+.08,NO:w('d2',1),PR:w('d1',3),POP,IN:w('f3',8),SE:w('f3',10),X1:f('c1')-.22,X2:f('c2')-.22,CK:f('c3')-.3,QM:s('c4')+.08,OU:w('g2',-3)-.3,EE:w('g3',2)-.0,REC:w('h1',2)-.1,D:T10+.35,NM:w('i2',-1)},w,s,f};
