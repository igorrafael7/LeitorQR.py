import cv2
from pyzbar.pyzbar import decode
import webbrowser
import numpy as np
import tkinter as tk
from tkinter import filedialog

# controle global para fechar tudo corretamente
rodando_webcam = False


# =========================
# PROCESSAR IMAGEM
# =========================
def processar_imagem(caminho):
    img = cv2.imread(caminho)

    if img is None:
        print("Erro ao carregar imagem")
        return

    historico = []
    ultimo_qr = ""

    qrcodes = decode(img)

    for qr in qrcodes:
        data = qr.data.decode('utf-8')
        ultimo_qr = data

        if data not in historico:
            historico.append(data)

        x, y, w, h = qr.rect

        margin = 18

        x1 = max(0, x - margin)
        y1 = max(0, y - margin)
        x2 = min(img.shape[1], x + w + margin)
        y2 = min(img.shape[0], y + h + margin)

        # 🟢 sombra (efeito profissional)
        cv2.rectangle(img, (x1+2, y1+2), (x2+2, y2+2), (0, 60, 0), 2)

        # 🟢 borda principal
        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 140, 0), 4)

    # =========================
    # CENTRALIZAÇÃO PROFISSIONAL
    # =========================
    altura, largura = img.shape[:2]

    scale = 500 / largura
    img = cv2.resize(img, (500, int(altura * scale)))

    fundo = np.full((800, 800, 3), (230, 230, 230), dtype=np.uint8)

    h, w = img.shape[:2]

    x_offset = (800 - w) // 2
    y_offset = (800 - h) // 2

    fundo[y_offset:y_offset+h, x_offset:x_offset+w] = img

    # título
    cv2.putText(fundo, "RESULTADO QR CODE", (200, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1,
                (60, 60, 60), 2)

    cv2.imshow("Imagem QR", fundo)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    # abrir link seguro
    if ultimo_qr and isinstance(ultimo_qr, str):
        if ultimo_qr.startswith("http"):
            webbrowser.open(ultimo_qr)


# =========================
# WEBCAM (CORRIGIDA + FECHAMENTO REAL)
# =========================
def webcam():
    global rodando_webcam
    rodando_webcam = True

    cap = cv2.VideoCapture(0)

    historico = []
    ultimo_qr = ""

    while rodando_webcam:
        ret, frame = cap.read()
        if not ret:
            break

        qrcodes = decode(frame)

        for qr in qrcodes:
            data = qr.data.decode('utf-8')
            ultimo_qr = data

            if data not in historico:
                historico.append(data)

            x, y, w, h = qr.rect

            margin = 18

            x1 = max(0, x - margin)
            y1 = max(0, y - margin)
            x2 = min(frame.shape[1], x + w + margin)
            y2 = min(frame.shape[0], y + h + margin)

            # sombra
            cv2.rectangle(frame, (x1+2, y1+2), (x2+2, y2+2), (0, 60, 0), 2)

            # borda principal
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 140, 0), 4)

        cv2.imshow("Webcam QR", frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            break

    # FECHAMENTO LIMPO (isso resolve seu problema)
    rodando_webcam = False
    cap.release()
    cv2.destroyAllWindows()

    if ultimo_qr and isinstance(ultimo_qr, str):
        if ultimo_qr.startswith("http"):
            webbrowser.open(ultimo_qr)


# =========================
# ESCOLHER IMAGEM
# =========================
def escolher_imagem():
    caminho = filedialog.askopenfilename(
        filetypes=[("Imagens", "*.png *.jpg *.jpeg")]
    )

    if caminho:
        processar_imagem(caminho)


# =========================
# INTERFACE BONITA
# =========================
def interface():

    janela = tk.Tk()
    janela.title("QR CODE SCANNER")
    janela.geometry("420x320")
    janela.configure(bg="#1e272e")

    titulo = tk.Label(
        janela,
        text="QR CODE SCANNER",
        font=("Arial", 18, "bold"),
        bg="#1e272e",
        fg="white"
    )
    titulo.pack(pady=20)

    tk.Button(
        janela,
        text="📷 Webcam",
        font=("Arial", 12),
        bg="#27ae60",
        fg="white",
        width=22,
        command=webcam
    ).pack(pady=10)

    tk.Button(
        janela,
        text="🖼️ Escolher Imagem",
        font=("Arial", 12),
        bg="#2980b9",
        fg="white",
        width=22,
        command=escolher_imagem
    ).pack(pady=10)

    tk.Button(
        janela,
        text="❌ Sair",
        font=("Arial", 12),
        bg="#c0392b",
        fg="white",
        width=22,
        command=janela.destroy
    ).pack(pady=10)

    janela.mainloop()


# iniciar
interface()