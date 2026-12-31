# Juízes 3D

Série vertical (Reels/TikTok) em que Hércules, Júpiter e Hermes explicam julgados recentes do STF e do STJ. Os três são 3D; a explicação é pintada no vaso, em 2.5D. **Nome "Plantão do Olimpo" ainda provisório.**

**Episódio 1:** `ep01-dosimetria/ep01-dosimetria.mp4` (1min23, 1080×1920)

**Marca:** `marca/logo-perfil.png` (principal) e `marca/logo-perfil-vaso.png` (versão simples), 1080×1080 para foto de perfil. Refazer: `python marca/retratos.py <pasta> 1400 40 <textura.png> a` e `node marca/logo.js <pasta> <saída> juiz,vaso`.

## Como um episódio é feito

| Passo | Comando (a partir desta pasta) | Resultado |
|---|---|---|
| 1. Roteiro | editar `ep01-dosimetria/roteiro.json` | falas, plano de câmera e pausas |
| 2. Vozes | `python voz.py ep01-dosimetria <pasta dos modelos>` | `voz/*.wav` e `tempo.json` (tempo de cada palavra) |
| 3. Acontecimentos | `python ep01-dosimetria/eventos.py` | `eventos.json`, usado pela pintura e pelo som |
| 4. Som | `python som.py ep01-dosimetria audio.wav` | lira, efeitos e mixagem a -14 LUFS |
| 5. Pintura do vaso | `node pintar.js <pasta>` | `textura.png` (vaso 3D) |
| 6. Filmagem 3D | `python filmar.py ep01-dosimetria quadros 75 8 <pasta>/textura.png h1,h1b,h2,zoom,xh,h8` (depois `j1,j2,j3,j4,j5` e `xm,m1,m4,m6`) | quadros; retoma de onde parou e, se a linha do tempo mudar, reaproveita os quadros de mesma pose |
| 7. Dedo de bronze | `python mao.py 100 24 quadros/dedo.png -88 700 1330` | mão que entra na pintura |
| 8. Montagem | `node montar.js ep01-dosimetria quadros audio.wav episodio.mp4` | MP4 1080×1920, 24 q/s |

Prévia rápida: `filmar.py ... previa` (poses soltas) e `node montar.js ep01-dosimetria quadros - pasta t=5.8,27.4` (quadros soltos).

| Arquivo | Conteúdo |
|---|---|
| `kit.py`, `juizes.py`, `cenario.py` | modelagem, bonecos articulados (4 bocas, pálpebras, olhar, sobrancelhas, braço) e templo |
| `pintura.js` | bonecos, portas, guarda, placas e ornamentos do vaso |
| `filme.js` | planos 3D, legendas, etiquetas, tarja de censura, medalhão, placa final |
| `ep01-dosimetria/cenas.js` | as cenas do vaso deste episódio |
| `<episódio>/tomadas/` (opcional) | falas escolhidas à mão, que substituem a gerada |
| `cena1.py`, `cena2.py`, `quadro-*.jpg` | testes de visual |

## Regras da série

- Fato e número só com fonte primária conferida. O episódio 1 usa a Lei 15.402/2026 e a decisão na EP 169, de 30/12/2026.
- Pessoa real nunca é retratada: só peão sem rosto.
- Palavrão é sempre censurado por trovão ou notificação, com a tarja "SEGREDO DE JUSTIÇA".

## Requisitos

Python 3.13 com `bpy==5.3.1 numpy scipy soundfile edge-tts kokoro-onnx sherpa-onnx`, Node com Playwright e ffmpeg. Vozes: Hércules (`pt-BR-AntonioNeural`) e Hermes (`en-US-BrianMultilingualNeural`, que fala português) pela leitura em voz alta da Microsoft (`edge-tts`); Júpiter pelo Kokoro (`pm_santa`), local.

**Cuidado com as vozes multilíngues:** uma palavra sozinha na frase ("Barrado!") sai com pronúncia de inglês. Ligue à frase anterior com dois-pontos no roteiro: `{distintos.|distintos:} {Barrado!|barrado!}` mostra a primeira forma na legenda e fala a segunda. Fontes Cinzel e Anton: SIL Open Font License.
