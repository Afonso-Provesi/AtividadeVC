"""
Exercício 2 - Subtração entre duas imagens para realçar o corpo.

Fluxo:
    1. Carrega a imagem de fundo (somente parede) e a imagem com a pessoa.
    2. Converte ambas para tons de cinza.
    3. Aplica a subtração (diferença absoluta) entre as duas imagens.
    4. Binariza usando um limiar determinado empiricamente.
    5. Localiza a região onde o corpo foi detectado e desenha um retângulo
       vermelho sobre a imagem da pessoa.

Como obter as imagens (instruções da atividade):
    - Escolha uma parede de fundo com pouca variação de cor.
    - Fixe a câmera (não mova entre as duas fotos).
    - Foto 1 (fundo): apenas a parede.
    - Foto 2 (pessoa): você com os braços abertos, mesma parede ao fundo.
    Dica: use o script 'capturar_imagens.py' para tirar as duas fotos pela webcam.

Uso:
    python exercicio2_subtracao.py fundo.jpg pessoa.jpg
    python exercicio2_subtracao.py fundo.jpg pessoa.jpg --limiar 40
"""

import argparse
import os

import cv2
import numpy as np


def carregar(caminho: str) -> np.ndarray:
    if not os.path.exists(caminho):
        raise FileNotFoundError(f"Imagem não encontrada: {caminho}")
    img = cv2.imread(caminho, cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError(f"Não foi possível ler a imagem: {caminho}")
    return img


def subtrair_imagens(fundo_bgr: np.ndarray, pessoa_bgr: np.ndarray):
    """Converte para cinza e retorna a diferença absoluta entre as imagens."""
    fundo_cinza = cv2.cvtColor(fundo_bgr, cv2.COLOR_BGR2GRAY)
    pessoa_cinza = cv2.cvtColor(pessoa_bgr, cv2.COLOR_BGR2GRAY)

    # Diferença absoluta: |pessoa - fundo|. Evita valores negativos truncados.
    diferenca = cv2.absdiff(pessoa_cinza, fundo_cinza)
    return diferenca, fundo_cinza, pessoa_cinza


def binarizar(diferenca: np.ndarray, limiar: int) -> np.ndarray:
    """Binariza a imagem de diferença com o limiar empírico informado."""
    _, binaria = cv2.threshold(diferenca, limiar, 255, cv2.THRESH_BINARY)

    # Limpeza morfológica: remove ruído (abertura) e preenche buracos (fechamento).
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    binaria = cv2.morphologyEx(binaria, cv2.MORPH_OPEN, kernel, iterations=2)
    binaria = cv2.morphologyEx(binaria, cv2.MORPH_CLOSE, kernel, iterations=3)
    return binaria


def localizar_corpo(binaria: np.ndarray):
    """
    Encontra a região do corpo a partir da imagem binária.

    Retorna a bounding box (x, y, w, h) que engloba as áreas detectadas
    significativas, ou None se nada relevante for encontrado.
    """
    contornos, _ = cv2.findContours(
        binaria, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )
    if not contornos:
        return None

    # Considera apenas contornos com área relevante (filtra ruído residual).
    area_total = binaria.shape[0] * binaria.shape[1]
    area_minima = area_total * 0.005  # 0,5% da imagem
    relevantes = [c for c in contornos if cv2.contourArea(c) >= area_minima]
    if not relevantes:
        relevantes = contornos  # fallback: usa todos se nenhum passou no filtro

    # Bounding box que engloba todos os contornos relevantes.
    pontos = np.vstack(relevantes)
    x, y, w, h = cv2.boundingRect(pontos)
    return x, y, w, h


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Subtração de imagens para detectar e realçar o corpo."
    )
    parser.add_argument("fundo", help="Imagem somente com a parede (background).")
    parser.add_argument("pessoa", help="Imagem com a pessoa de braços abertos.")
    parser.add_argument(
        "--limiar",
        type=int,
        default=40,
        help="Limiar empírico de binarização 0..255 (padrão: 40).",
    )
    parser.add_argument(
        "--saida",
        default="saida_deteccao.png",
        help="Arquivo de saída com o retângulo (padrão: saida_deteccao.png).",
    )
    args = parser.parse_args()

    fundo = carregar(args.fundo)
    pessoa = carregar(args.pessoa)

    if fundo.shape != pessoa.shape:
        # Garante mesmo tamanho (câmera deveria estar fixa, mas por segurança).
        pessoa = cv2.resize(pessoa, (fundo.shape[1], fundo.shape[0]))

    diferenca, _, _ = subtrair_imagens(fundo, pessoa)
    binaria = binarizar(diferenca, args.limiar)
    bbox = localizar_corpo(binaria)

    resultado = pessoa.copy()
    if bbox is not None:
        x, y, w, h = bbox
        # Retângulo vermelho (BGR = 0,0,255).
        cv2.rectangle(resultado, (x, y), (x + w, y + h), (0, 0, 255), 3)
        print(f"Corpo detectado em x={x}, y={y}, largura={w}, altura={h}")
    else:
        print("Nenhuma região relevante detectada. Ajuste o --limiar.")

    cv2.imwrite(args.saida, resultado)
    print(f"Resultado salvo em: {args.saida}")

    # Visualização das etapas.
    cv2.imshow("1 - Diferenca (subtracao)", diferenca)
    cv2.imshow("2 - Binarizada", binaria)
    cv2.imshow("3 - Deteccao (retangulo vermelho)", resultado)
    print("Pressione qualquer tecla nas janelas para encerrar...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
