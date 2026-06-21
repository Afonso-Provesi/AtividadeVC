"""
Exercício 1 - Transformação de tons de cinza baseada em clusterização.

Converte uma imagem colorida para tons de cinza e agrupa (clusteriza) os tons
a cada 4 níveis. Em uma imagem de 256 tons de cinza (0..255), o agrupamento a
cada 4 tons reduz a imagem para no máximo 64 tons de cinza distintos.

Funcionamento do agrupamento:
    grupo  = tom_cinza // 4          -> índice do grupo (0..63)
    novo   = (tom_cinza // 4) * 4    -> valor representante do grupo (0,4,8,...,252)

Uso:
    python exercicio1_clusterizacao.py caminho/para/imagem.jpg
    python exercicio1_clusterizacao.py caminho/para/imagem.jpg --grupo 8

Se nenhum caminho for informado, o script tenta usar 'entrada.jpg'.
"""

import argparse
import os

import cv2
import numpy as np


def converter_para_cinza(imagem_bgr: np.ndarray) -> np.ndarray:
    """Converte uma imagem BGR para tons de cinza (256 níveis, 0..255)."""
    return cv2.cvtColor(imagem_bgr, cv2.COLOR_BGR2GRAY)


def clusterizar_tons(imagem_cinza: np.ndarray, tamanho_grupo: int = 4) -> np.ndarray:
    """
    Agrupa os tons de cinza em grupos de 'tamanho_grupo' níveis.

    Com tamanho_grupo = 4 e 256 níveis de entrada, a saída terá no máximo
    256 / 4 = 64 tons de cinza distintos.

    Cada pixel recebe o valor do início do seu grupo:
        novo_valor = (valor // tamanho_grupo) * tamanho_grupo
    """
    if tamanho_grupo < 1:
        raise ValueError("tamanho_grupo deve ser >= 1")

    # Trabalha em inteiro para evitar estouro e mantém o valor representante do grupo.
    img = imagem_cinza.astype(np.int32)
    agrupada = (img // tamanho_grupo) * tamanho_grupo
    return np.clip(agrupada, 0, 255).astype(np.uint8)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Clusterização de tons de cinza (agrupamento a cada N níveis)."
    )
    parser.add_argument(
        "imagem",
        nargs="?",
        default="entrada.jpg",
        help="Caminho da imagem colorida de entrada (padrão: entrada.jpg).",
    )
    parser.add_argument(
        "--grupo",
        type=int,
        default=4,
        help="Tamanho do grupo de clusterização (padrão: 4 -> 64 tons).",
    )
    parser.add_argument(
        "--saida",
        default="saida_clusterizada.png",
        help="Caminho do arquivo de saída (padrão: saida_clusterizada.png).",
    )
    args = parser.parse_args()

    if not os.path.exists(args.imagem):
        raise FileNotFoundError(
            f"Imagem não encontrada: {args.imagem}\n"
            "Informe um caminho válido, ex.: "
            "python exercicio1_clusterizacao.py minha_foto.jpg"
        )

    imagem_bgr = cv2.imread(args.imagem, cv2.IMREAD_COLOR)
    if imagem_bgr is None:
        raise ValueError(f"Não foi possível ler a imagem: {args.imagem}")

    cinza = converter_para_cinza(imagem_bgr)
    clusterizada = clusterizar_tons(cinza, args.grupo)

    tons_originais = len(np.unique(cinza))
    tons_resultantes = len(np.unique(clusterizada))
    max_tons = (255 // args.grupo) + 1

    print(f"Imagem de entrada......: {args.imagem}")
    print(f"Tamanho do grupo.......: {args.grupo}")
    print(f"Tons de cinza (original): {tons_originais}")
    print(f"Tons de cinza (saída)..: {tons_resultantes} (máximo possível: {max_tons})")

    cv2.imwrite(args.saida, clusterizada)
    print(f"Imagem clusterizada salva em: {args.saida}")

    # Visualização lado a lado (cinza original x clusterizada).
    comparacao = np.hstack([cinza, clusterizada])
    cv2.imshow("Cinza original (esq.)  x  Clusterizada (dir.)", comparacao)
    print("Pressione qualquer tecla na janela para encerrar...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
