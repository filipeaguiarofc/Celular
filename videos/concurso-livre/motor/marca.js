// gera capa do episódio e avatar do perfil: node marca.js pasta_saida
const L=require('./lib'),{C,paper,box,at,text,string,brass,person,cabinet,folder,createCanvas}=L,fs=require('fs');const e=require('./'+(process.env.EP||'ep01'));const out=process.argv[2];
const bg=(x,c,w,h)=>{x.fillStyle=c;x.fillRect(0,0,w,h);x.fillStyle=L.grain(x);x.fillRect(0,0,w,h)};
{const c=createCanvas(1080,1080),x=c.getContext('2d');bg(x,C.petrol,1080,1080);at(x,540,560,1.6,-.03,()=>e.logo(x));fs.writeFileSync(out+'/avatar.png',c.toBuffer('image/png'))}
{const c=createCanvas(1080,1920),x=c.getContext('2d');bg(x,C.petrol,1080,1920);
 at(x,540,1130,1.25,.03,()=>person(x,'davi',{nobadge:1,mood:'culpa',look:[-.9,.1],sweat:.4}));at(x,540,1220,1.08,0,()=>cabinet(x,1,{inside:()=>at(x,0,70,1,-.04,()=>folder(x,470,320,{title:'INQUÉRITO'}))}));
 string(x,[[230,-20],[230,300]],1,{w:12});string(x,[[850,-20],[850,300]],1,{w:12});at(x,540,440,1,-.02,()=>{paper(x,box(-450,-190,900,380,20,3,4),C.paper,2.4);brass(x,-310,-150,16);brass(x,310,-150,16);text(x,'Nenhum centavo.',0,-60,108,C.ink,{w:900});text(x,'E é crime?',0,78,150,C.red,{w:900})});fs.writeFileSync(out+'/'+(process.env.EP||'ep01')+'-capa.png',c.toBuffer('image/png'))}
