import onnxruntime as ort, numpy as np, re, espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
from phonemizer.backend import EspeakBackend
EspeakWrapper.set_library(espeakng_loader.get_library_path()); EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
K='dl/m/kokoro-multi-lang-v1_0/'
S=ort.InferenceSession(K+'model.onnx')
tok={}
for l in open(K+'tokens.txt',encoding='utf8'):
    l=l.rstrip('\n'); a,b=l.rsplit(' ',1); tok[a if a else ' ']=int(b)
VO=np.fromfile(K+'voices.bin',np.float32).reshape(-1,510,1,256)
V={'dora':42,'alex':43,'santa':44}
B=EspeakBackend('pt-br',preserve_punctuation=True,with_stress=True,tie='^',words_mismatch='ignore')
M=[('t^ʃ','ʧ'),('d^ʒ','ʤ'),('a^ɪ','aɪ'),('a^ʊ','aʊ'),('^','')]
def ph(t):
    p=B.phonemize([t],strip=True)[0]
    for a,b in M: p=p.replace(a,b)
    return p
def say(t,v,speed=1.,phon=None):
    p=phon or ph(t); ids=[tok[c] for c in p if c in tok]; miss={c for c in p if c not in tok}
    if miss: print('faltam',miss)
    o=S.run(None,{'tokens':np.array([[0]+ids+[0]],np.int64),'style':VO[V[v]][len(ids)],'speed':np.array([speed],np.float32)})
    return np.asarray(o[0]).ravel(),p
