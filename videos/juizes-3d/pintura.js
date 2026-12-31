// Pintura de vaso grego em 2.5D (Canvas 2D): é o plano da explicação, separado do plano 3D dos juízes
const C={barro:'#C9672F',barroC:'#DB7F42',preto:'#17100E',creme:'#F1DDB2',vinho:'#7C1D16'},F='Cinzel',W=1080,H=1920;
const R=s=>{let a=s;return()=>{a=(a+0x6D2B79F5)|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
const tela0=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
function argila(x,w,h){x.fillStyle=C.barro;x.fillRect(0,0,w,h);const r=R(5);
 for(let i=0;i<70;i++){const a=r()*w,b=r()*h,q=90+r()*260,g=x.createRadialGradient(a,b,0,a,b,q),c=r()>.5?'232,140,80':'140,60,25';g.addColorStop(0,`rgba(${c},.16)`);g.addColorStop(1,`rgba(${c},0)`);x.fillStyle=g;x.fillRect(a-q,b-q,2*q,2*q)}
 for(let i=0;i<h/7;i++){x.fillStyle=r()>.5?'rgba(255,190,130,.05)':'rgba(70,20,5,.06)';x.fillRect(0,r()*h,w,1+r()*3)}
 for(let i=0;i<w*h/260;i++){x.fillStyle=r()>.5?'rgba(255,210,160,.10)':'rgba(50,15,5,.12)';x.fillRect(r()*w,r()*h,1.6,1.6)}
 x.strokeStyle='rgba(50,18,8,.20)';x.lineWidth=1.3;for(let i=0;i<w*h/52000;i++){let a=r()*w,b=r()*h,t=r()*6.3;x.beginPath();x.moveTo(a,b);for(let k=0;k<7;k++){t+=(r()-.5)*1.3;a+=Math.cos(t)*(14+r()*22);b+=Math.sin(t)*(14+r()*22);x.lineTo(a,b)}x.stroke()}}
function curvatura(x){const g=x.createLinearGradient(0,0,W,0);[[0,'25,8,4,.60'],[.2,'25,8,4,.10'],[.38,'255,205,150,.18'],[.6,'25,8,4,.02'],[1,'25,8,4,.62']].forEach(([p,c])=>g.addColorStop(p,`rgba(${c})`));x.fillStyle=g;x.fillRect(0,0,W,H)}
function grega(x,a,b,w,h,cor,fundo){if(fundo){x.fillStyle=fundo;x.fillRect(a,b,w,h)}const u=h*.124,m=h*.19,n=Math.ceil(w/(6.6*u)),s=w/n;x.save();x.beginPath();x.rect(a,b,w,h);x.clip();x.strokeStyle=cor;x.lineWidth=u*.82;x.lineJoin='miter';
 for(let i=0;i<n;i++){const X=q=>a+i*s+(q+.6)*u,Y=q=>b+m+q*u;x.beginPath();[[-.6,5],[0,5],[0,0],[5,0],[5,3.4],[1.8,3.4],[1.8,1.7],[3.6,1.7]].forEach(([p,q],k)=>x[k?'lineTo':'moveTo'](X(p),Y(q)));x.stroke();x.beginPath();x.moveTo(X(0),Y(5));x.lineTo(a+(i+1)*s+u,Y(5));x.stroke()}x.restore()}
function linhas(x,a,y,w,k=1){x.fillStyle=C.preto;x.fillRect(a,y,w,9*k);x.fillRect(a,y+15*k,w,3.5*k);x.fillRect(a,y+23*k,w,3.5*k)}
function raios(x,a,y,w,h,n){x.fillStyle=C.preto;const s=w/n;for(let i=0;i<n;i++){x.beginPath();x.moveTo(a+i*s+s*.08,y+h);x.lineTo(a+(i+.5)*s,y);x.lineTo(a+(i+1)*s-s*.08,y+h);x.fill()}}
function linguas(x,a,y,w,h,n){const s=w/n;for(let i=0;i<n;i++){x.fillStyle=i%2?C.vinho:C.preto;x.beginPath();x.moveTo(a+i*s+3,y);x.lineTo(a+(i+1)*s-3,y);x.lineTo(a+(i+1)*s-3,y+h-s/2);x.arc(a+(i+.5)*s,y+h-s/2,s/2-3,0,Math.PI);x.fill()}}
function losangos(x,a,b,k=1){x.fillStyle=C.preto;for(let j=0;j<3;j++){const y=b+j*26*k;x.beginPath();x.moveTo(a,y-13*k);x.lineTo(a+9*k,y);x.lineTo(a,y+13*k);x.lineTo(a-9*k,y);x.fill()}}
const PASSOS=[[[[.12,-.25],[.10,-.02]],[[-.03,-.24],[-.17,-.02]]],[[[.09,-.26],[.02,-.02]],[[.07,-.27],[-.05,-.10]]]],PARADO=[[[.05,-.25],[.05,-.02]],[[-.04,-.25],[-.07,-.02]]];
// boneco geométrico: torso em triângulo, cintura fina, pernas fortes; pés em (0,0)
function figura(x,a,b,h,o={}){x.save();x.translate(a,b);x.scale((o.dir||1)*h,h);const L=o.lean||0,Q=[0,-.47],u=[Math.sin(L),-Math.cos(L)],v=[-u[1],u[0]],S=[Q[0]+u[0]*.28,Q[1]+u[1]*.28],p=(k,q)=>[S[0]+v[0]*k+u[0]*q,S[1]+v[1]*k+u[1]*q],cl=C.barroC;
 x.fillStyle=x.strokeStyle=C.preto;x.lineCap=x.lineJoin='round';
 const seg=(A,B,w0,w1,w2)=>{const l=Math.hypot(B[0]-A[0],B[1]-A[1]);x.save();x.translate(...A);x.rotate(Math.atan2(B[1]-A[1],B[0]-A[0]));x.beginPath();x.moveTo(0,-w0);x.quadraticCurveTo(l*.35,-w1*1.5,l,-w2);x.lineTo(l,w2);x.quadraticCurveTo(l*.35,w1*1.1,0,w0);x.fill();x.restore();x.beginPath();x.arc(...B,w2*1.02,0,7);x.fill()};
 for(const[k,t]of(o.legs||PASSOS[0])){seg(Q,k,.045,.062,.026);seg(k,t,.028,.052,.017);x.beginPath();x.moveTo(t[0]-.022,t[1]-.012);x.lineTo(t[0]+.10,t[1]+.022);x.lineTo(t[0]-.03,t[1]+.022);x.fill()}
 const A=p(-.165,0),B=p(.165,0);x.beginPath();x.moveTo(Q[0]-.035,Q[1]+.02);x.lineTo(...A);x.quadraticCurveTo(...p(0,.045),...B);x.lineTo(Q[0]+.035,Q[1]+.02);x.fill();
 const c=p(o.pesc||0,.125);x.lineWidth=.045;x.beginPath();x.moveTo(...S);x.lineTo(...c);x.stroke();x.beginPath();x.arc(...c,.066,0,7);x.fill();x.beginPath();x.moveTo(c[0]+.045,c[1]-.035);x.lineTo(c[0]+.115,c[1]+.018);x.lineTo(c[0]+.05,c[1]+.055);x.fill();
 if(o.cap){x.beginPath();x.moveTo(c[0]-.10,c[1]-.02);x.quadraticCurveTo(c[0]-.05,c[1]-.17,c[0]+.09,c[1]-.10);x.lineTo(c[0]+.06,c[1]-.04);x.fill();x.beginPath();x.moveTo(c[0]+.10,c[1]-.15);x.bezierCurveTo(c[0]+.02,c[1]-.27,c[0]-.20,c[1]-.24,c[0]-.20,c[1]+.04);x.lineTo(c[0]-.13,c[1]+.02);x.bezierCurveTo(c[0]-.13,c[1]-.13,c[0]-.02,c[1]-.17,c[0]+.07,c[1]-.11);x.fill()}
 x.lineWidth=.036;(o.arms||[]).forEach((m,i)=>{x.beginPath();x.moveTo(...(i?B:A));m.forEach(q=>x.lineTo(...q));x.stroke()});
 if(o.palma){const q=o.arms[1].at(-1);x.lineWidth=.017;for(const d of[-.045,-.015,.015,.045]){x.beginPath();x.moveTo(...q);x.lineTo(q[0]+d,q[1]-.065);x.stroke()}}
 x.fillStyle=cl;x.beginPath();x.arc(c[0]+.022,c[1]-.012,.024,0,7);x.fill();x.fillStyle=C.preto;x.beginPath();x.arc(c[0]+.027,c[1]-.012,.010,0,7);x.fill();
 x.strokeStyle=cl;x.lineWidth=.007;for(const d of[0,.02]){x.beginPath();x.moveTo(Q[0]-.04,Q[1]-.01-d);x.lineTo(Q[0]+.04,Q[1]-.01-d);x.stroke()}
 if(o.escudo){const e=[-.03,-.55];x.fillStyle=C.preto;x.beginPath();x.arc(...e,.185,0,7);x.fill();x.lineWidth=.011;x.beginPath();x.arc(...e,.155,0,7);x.stroke();x.lineWidth=.013;x.beginPath();x.moveTo(e[0],e[1]-.10);x.lineTo(e[0],e[1]+.09);x.moveTo(e[0]-.09,e[1]-.07);x.lineTo(e[0]+.09,e[1]-.07);x.moveTo(e[0]-.045,e[1]+.09);x.lineTo(e[0]+.045,e[1]+.09);x.stroke();for(const s of[-1,1]){x.beginPath();x.arc(e[0]+s*.09,e[1]-.01,.04,0,Math.PI);x.stroke();x.beginPath();x.moveTo(e[0]+s*.09-.04,e[1]-.01);x.lineTo(e[0]+s*.09,e[1]-.07);x.lineTo(e[0]+s*.09+.04,e[1]-.01);x.stroke()}}
 else{x.beginPath();x.moveTo(...p(-.09,-.045));x.lineTo(...p(0,-.02));x.lineTo(...p(.09,-.045));x.stroke()}
 x.restore()}
function pedra(x,a,b,r,g=0){const z=R(12),n=11;x.save();x.translate(a,b);x.rotate(g);x.beginPath();for(let i=0;i<n;i++){const t=i/n*6.283,q=r*(.90+z()*.17);x.lineTo(Math.cos(t)*q*1.14,Math.sin(t)*q)}x.closePath();x.fillStyle=C.creme;x.fill();x.lineWidth=r*.075;x.strokeStyle=C.preto;x.lineJoin='round';x.stroke();x.fillStyle=C.preto;x.textAlign='center';x.textBaseline='middle';x.font=`900 ${r*.40}px ${F}`;x.fillText('27 ANOS',0,-r*.17);x.font=`900 ${r*.29}px ${F}`;x.fillText('E 3 MESES',0,r*.26);x.restore()}
// condenado carregando a pena: peão sem rosto, de propósito
function carregador(x,a,b,h,fase=0,parado=0){const q=fase%2,y=q&&!parado?-h*.016:0;figura(x,a,b+y,h,{lean:.42,pesc:.05,legs:parado?PASSOS[0]:PASSOS[q],arms:[[[-.10,-.90],[-.06,-1.0]],[[.43,-.80],[.20,-1.02]]]});pedra(x,a-h*.22,b+y-h*1.15,h*.42,(q&&!parado?.05:-.03))}
function guarda(x,a,b,h,alto=0){x.fillStyle=C.preto;x.fillRect(a+h*.27,b-h*1.16,h*.03,h*1.16);x.beginPath();x.moveTo(a+h*.285,b-h*1.32);x.lineTo(a+h*.33,b-h*1.14);x.lineTo(a+h*.24,b-h*1.14);x.fill();figura(x,a,b,h,{dir:-1,cap:1,escudo:1,legs:PARADO,palma:alto,arms:[[[-.24,-.66],[-.28,-.62]],alto?[[.34,-.70],[.40,-.92]]:[[.24,-.60],[.22,-.44]]]})}
function porta(x,a,b,w,h,ab=0){x.save();x.translate(a,b);const p=w*.12;x.fillStyle=C.preto;x.fillRect(-w/2-p*.4,-h*.80,w+p*.8,p*.9);x.beginPath();x.moveTo(-w/2-p*.8,-h*.80);x.lineTo(0,-h*1.02);x.lineTo(w/2+p*.8,-h*.80);x.fill();x.fillRect(-w/2,-h*.78,p,h*.78);x.fillRect(w/2-p,-h*.78,p,h*.78);x.fillStyle=C.creme;x.beginPath();x.arc(0,-h*.875,h*.030,0,7);x.fill();
 const E=-w/2+p,Lg=w-2*p,T=-h*.78+p*.9,A=-T,g=x.createLinearGradient(0,T,0,0);g.addColorStop(0,'#FFF6DC');g.addColorStop(1,C.creme);x.fillStyle=g;x.fillRect(E,T,Lg,A);
 for(const s of[-1,1]){const X=s<0?E:E+Lg,l=Lg/2*(1-ab*.80),d=A*.06*ab;x.fillStyle=C.vinho;x.beginPath();x.moveTo(X,T);x.lineTo(X-s*l,T+d);x.lineTo(X-s*l,-d*.35);x.lineTo(X,0);x.fill();x.strokeStyle=C.preto;x.lineWidth=4;x.beginPath();x.moveTo(X-s*l,T+d);x.lineTo(X-s*l,-d*.35);x.stroke();x.fillStyle=C.creme;for(const j of[.10,.30,.70,.90])for(const k of[.18,.82]){x.beginPath();x.arc(X-s*l*k,T+A*j,w*.017*(1-ab*.5),0,7);x.fill()}}x.restore()}
function selo(x,a,b,txt,z,k=1){if(!k)return;x.save();x.translate(a,b);x.rotate(-.09);x.scale(k,k);x.globalAlpha=Math.min(1,2.4-k);x.font=`900 ${z}px ${F}`;x.textAlign='center';x.textBaseline='middle';const m=x.measureText(txt).width+z*.5;x.fillStyle=C.creme;x.fillRect(-m/2,-z*.80,m,z*1.44);x.strokeStyle=C.preto;x.lineWidth=z*.055;x.strokeRect(-m/2+z*.075,-z*.725,m-z*.15,z*1.29);x.fillStyle=txt==='SIM'?C.preto:C.vinho;x.fillText(txt,0,z*.03);x.restore()}
const Y=[650,1100,1550],TIT=['MESMO CONTEXTO?','SEM LIDERANÇA?','PROGRESSÃO COM 1/6?'];
const FINAL=[{x:235,p:0,s:1,g:1},{x:235,p:0,s:1,g:1},{x:500,p:1,s:1}];
function camera(x,c,p=1){const z=1+(c.z-1)*p;x.translate(540+(c.dx||0),960+(c.dy||0));x.scale(z,z);x.translate(-540-(c.x-540)*p,-960-(c.y-960)*p)}
// três planos: argila ao fundo, desenho no meio (sombra própria), mão 3D na frente
function tela(x,{S=FINAL,cam={x:540,y:960,z:1},mao=null,m=null}={}){
 if(!tela.barro){tela.barro=tela0(W*1.5,H*1.5);argila(tela.barro.getContext('2d'),W*1.5,H*1.5);tela.q=tela0(W,H)}
 x.save();camera(x,cam,.92);x.drawImage(tela.barro,-60,-107,W+120,H+214);losangos(x,56,545);losangos(x,56,995);losangos(x,56,1445);x.restore();
 x.save();camera(x,cam);x.fillStyle=C.preto;x.fillRect(-200,-200,W+400,410);grega(x,0,16,W,74,C.barroC);x.fillStyle=C.creme;x.textAlign='center';x.textBaseline='middle';x.font=`900 82px ${F}`;x.fillText('LEI 15.402/2026',540,152);
 Y.forEach((y,i)=>{linhas(x,-200,y,W+400);x.fillStyle=C.preto;x.textAlign='left';x.font=`900 56px ${F}`;x.fillText(TIT[i],52,y-384)});raios(x,-120,1597,W+240,340,11);x.restore();
 const q=tela.q.getContext('2d');q.setTransform(1,0,0,1,0,0);q.clearRect(0,0,W,H);camera(q,cam);
 S.forEach((s,i)=>{const y=Y[i],px=770;porta(q,px,y,272,335,s.p);if(i<2)guarda(q,520,y,205,s.g);carregador(q,s.x,y,215,s.f||0,s.f==null);i<2?selo(q,px+4,y-128,'NÃO',88,s.s):selo(q,px,y-262,'SIM',84,s.s)});
 x.save();x.shadowColor='rgba(35,8,2,.55)';x.shadowBlur=20*cam.z;x.shadowOffsetX=11*cam.z;x.shadowOffsetY=14*cam.z;x.drawImage(tela.q,0,0);x.restore();
 if(mao&&m){x.save();camera(x,cam);x.shadowColor='rgba(20,4,0,.55)';x.shadowBlur=40*cam.z;x.shadowOffsetX=26*cam.z;x.shadowOffsetY=44*cam.z;const k=.74;x.drawImage(mao,m.x-1300*k,m.y-110*k,1400*k,1400*k);x.restore()}
 curvatura(x)}
// arte que envolve a ânfora 3D: 4096 px = 360 graus
function textura(x,w,h){const m=w/2;argila(x,w,h);x.fillStyle=C.preto;x.fillRect(0,0,w,150);grega(x,0,160,w,120,C.preto);x.fillRect(0,290,w,40);linguas(x,0,335,w,110,56);linhas(x,0,452,w,1.3);const y=1130;linhas(x,0,y,w,1.4);grega(x,0,y+45,w,90,C.barroC,C.preto);raios(x,0,y+150,w,170,40);x.fillStyle=C.preto;x.fillRect(0,y+318,w,h);
 porta(x,m+330,y,430,560,0);guarda(x,m-30,y,345,0);carregador(x,m-420,y,350,0,1);losangos(x,m+640,y-330,1.9);losangos(x,m-720,y-330,1.9);for(const s of[-1,1])guarda(x,m+s*1010,y,380,0);
 for(const o of[0,w]){x.textAlign='center';x.textBaseline='middle';x.fillStyle=C.preto;x.font=`900 172px ${F}`;x.fillText('ESTUDE',o,590);x.fillText('LIVRE',o,752);x.fillStyle=C.vinho;x.fillText('ESTUDE',o,914);x.fillText('GRÁTIS',o,1062)}}
