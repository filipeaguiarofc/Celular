# Concurso Livre: vídeos verticais (Reels / Shorts)

| Arquivo | Conteúdo |
|---|---|
| `ep01-nenhum-centavo.mp4` | Episódio 1, 1080×1920, 30 fps, 78 s, legendado |
| `ep01-capa.png` | Capa do episódio |
| `identidade/avatar.png` | Foto de perfil (a pasta sorridente) |
| `motor/` | Código que gera desenho, voz, trilha e efeitos |

## Identidade "Papel de Repartição"

- **Mundo:** tudo é papel recortado em camadas: pastas de autos, carimbos, arquivo de aço, fichas.
- **Barbante vermelho:** o fio que amarra os autos atravessa todas as cenas (fio do telefone, risco, interrogação, sorriso da marca).
- **Olhos de furador:** personagens e mascote têm olhos de furo de papel; articulações são colchetes de latão.
- **Movimento:** personagens a 15 quadros/s (ar de stop-motion), câmera a 30. Troca de cena sempre por papel rasgado.
- **Tipografia:** Gabarito (títulos e legendas) e Courier Prime (texto de lei).

| Cor | Hex | Uso |
|---|---|---|
| Petróleo | `#23756D` | história, encerramento |
| Rosa-cartolina | `#F59DB1` | pastas, questão, o "outro lado" |
| Amarelo | `#F6BF3F` | lei |
| Azul-carbono | `#1C2350` | dúvida, comparação, textos |
| Vermelho-barbante | `#E9372C` | barbante, carimbo, palavra falada |
| Papel | `#F9F6EF` | fichas e legendas |

## Encerramento padrão

Slogan "Estude livre. Estude grátis." → selo "Material 100% grátis para concursos" → concursolivre.com.br

## Estrutura de episódio

gancho (0–4 s) → personagem e situação → pergunta → resposta comum riscada → texto da lei → comparação → desfecho → marca.

## Como gerar

`roteiro.json` (falas) → `voz.py` (voz e tempos) → `ep01.js` (cenas) → `marcas.js` + `som.py` (áudio) → `render.js` → ffmpeg.
Os scripts Python e `marcas.js` esperam os arquivos JS em `eng/`. Dependências: `@napi-rs/canvas`,
`edge-tts`, `scipy`, `soundfile`. É preciso liberar o host `speech.platform.bing.com`.

Vozes: neurais pt-BR da Microsoft. Narração: Francisca. Davi e Beto: Antônio, com timbres diferentes.
Para uso comercial contínuo, gerar as mesmas vozes pela conta oficial do Azure Speech. Fontes: SIL OFL. Trilha e efeitos: sintetizados em `som.py`, sem amostras de terceiros.
