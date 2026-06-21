# AtividadeVC — Processamento de Imagens

Dois exercícios de Visão Computacional em Python (OpenCV + NumPy).

## Instalação

```bash
pip install -r requirements.txt
```

## Exercício 1 — Clusterização de tons de cinza

Converte uma imagem colorida para tons de cinza e agrupa os tons a cada 4 níveis.
Em uma imagem de 256 tons (0..255), o agrupamento a cada 4 resulta em no máximo
**64 tons de cinza** (`256 / 4 = 64`).

Fórmula do agrupamento por pixel:

```
novo_valor = (tom_cinza // 4) * 4
```

Execução:

```bash
python exercicio1_clusterizacao.py minha_foto.jpg
python exercicio1_clusterizacao.py minha_foto.jpg --grupo 8   # 32 tons
```

Saída: `saida_clusterizada.png` e uma janela comparando cinza original x clusterizada.

## Exercício 2 — Subtração de imagens para detectar o corpo

1. Carrega a imagem de fundo (parede) e a imagem com a pessoa.
2. Converte ambas para tons de cinza.
3. Subtrai as imagens (diferença absoluta).
4. Binariza com um limiar empírico.
5. Desenha um **retângulo vermelho** na região onde o corpo foi detectado.

### Como obter as imagens
- Parede de fundo com pouca variação de cor.
- Câmera fixa (não mova entre as fotos).
- `fundo.jpg`: somente a parede.
- `pessoa.jpg`: você de braços abertos, mesma parede ao fundo.

Capture facilmente pela webcam:

```bash
python capturar_imagens.py
```

Depois processe:

```bash
python exercicio2_subtracao.py fundo.jpg pessoa.jpg
python exercicio2_subtracao.py fundo.jpg pessoa.jpg --limiar 50
```

Saída: `saida_deteccao.png` e janelas com diferença, imagem binarizada e detecção.

> Ajuste `--limiar` empiricamente: valores menores detectam mais (e mais ruído),
> valores maiores detectam menos. Comece em torno de 40.
