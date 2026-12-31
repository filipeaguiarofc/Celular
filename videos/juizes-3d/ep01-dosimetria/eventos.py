# Momento de cada acontecimento, preso às palavras das falas. Serve à animação do vaso e ao som
import json, os; D=os.path.dirname(os.path.abspath(__file__)); T=json.load(open(D+'/tempo.json')); F={f['id']:f for f in T['falas']}; C={c['id']:c for c in T['cortes']}
w=lambda i,k: F[i]['w'][k][1]
E=dict(v1=dict(a=C['h3']['a'],b=C['h3']['b'],titulo=w('h3',5),para=w('h3',7)+.25,pedras=w('h3',8),corta=w('h3',12),maior=w('h3',15),aumento=w('h3',18),moraes=w('m2',1),distintos=w('m2',3),bate=w('m2',5)+.31),
 v2=dict(a=C['m3']['a'],b=C['m3']['b'],titulo=w('m3',0)+.2,multidao=w('m3',1),desconto=w('m3',8),menos=w('m3',14),fin=w('m3',16),lid=w('m3',18),viu=w('h4',3),bate=w('h4',4)+.05),
 v3=dict(a=C['h5']['a'],b=C['h5']['b'],titulo=w('h5',0)+.2,mudar=w('h5',2),regime=w('h5',4),primeiro=w('h6',1),coluna=w('h5',5),um=w('h5',8),abre=w('h5',12)-.05,corre=w('h5',13)+.25,dedo=w('h6',0)+.02,conta=w('h6',3)-.05,dias=w('m5',4)),
 placar=dict(a=C['h7']['a'],b=C['h7']['b'],igual=w('h7',2),muda=w('h7',8),conta=w('h7',13)),
 tags=dict(jup=[C['j1']['a']+.12,C['j1']['b']-.25],hem=[C['m1']['a']+.12,C['m1']['a']+2.9],her=[.30,C['h1']['b']-.05]),
 recurso=w('m6',3),cta=w('h8',4)-.05,placa=w('h8',5)-.15,boi=F['j5']['t1']+.06,civil=F['m4']['t1'],vaso=w('h2',1),gira=C['h8']['a'],zoom=[C['zoom']['a'],C['zoom']['b']])
json.dump(E,open(D+'/eventos.json','w'),indent=1); print({k:(v if not isinstance(v,dict) else {a:round(b,2) for a,b in v.items() if not isinstance(b,list)}) for k,v in E.items()})
