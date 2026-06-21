"""
Utilitário para capturar as duas imagens do Exercício 2 pela webcam,
mantendo a câmera fixa (mesma posição para as duas fotos).

Uso:
    python capturar_imagens.py

Teclas durante a execução:
    f  -> salva o quadro atual como 'fundo.jpg' (só a parede, sem você)
    p  -> salva o quadro atual como 'pessoa.jpg' (você de braços abertos)
    q  -> sair

Importante: NÃO mova a câmera entre as duas capturas.
"""

import cv2


def main() -> None:
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Não foi possível acessar a webcam (índice 0).")

    print("Webcam iniciada.")
    print("  [f] salvar fundo.jpg   [p] salvar pessoa.jpg   [q] sair")

    while True:
        ok, frame = cap.read()
        if not ok:
            print("Falha ao capturar quadro da webcam.")
            break

        cv2.imshow("Captura - [f]undo  [p]essoa  [q]sair", frame)
        tecla = cv2.waitKey(1) & 0xFF

        if tecla == ord("f"):
            cv2.imwrite("fundo.jpg", frame)
            print("Salvo: fundo.jpg")
        elif tecla == ord("p"):
            cv2.imwrite("pessoa.jpg", frame)
            print("Salvo: pessoa.jpg")
        elif tecla == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
