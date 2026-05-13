import cv2
from pyzbar.pyzbar import decode
import numpy as np
import webbrowser

# carrega imagem
img = cv2.imread("qrcode.png")

if img is None:
    print("Erro: imagem não encontrada")
    exit()

historico = []
ultimo_qr = ""

qrcodes = decode(img)

for qr in qrcodes:
    data = qr.data.decode('utf-8')
    ultimo_qr = data

    if data not in historico:
        historico.append(data)
        print("QR detectado:", data)

    x, y, w, h = qr.rect

    margin = 15

    x1 = max(0, x - margin)
    y1 = max(0, y - margin)
    x2 = min(img.shape[1], x + w + margin)
    y2 = min(img.shape[0], y + h + margin)

    # contorno profissional
    cv2.rectangle(img, (x1, y1), (x2, y2), (0, 140, 0), 10)

# redimensiona
altura, largura = img.shape[:2]
nova_largura = 500
proporcao = nova_largura / largura
nova_altura = int(altura * proporcao)

img = cv2.resize(img, (nova_largura, nova_altura))

# fundo profissional
fundo = np.full((800, 800, 3), (235, 235, 235), dtype=np.uint8)

h, w = img.shape[:2]

x_offset = (800 - w) // 2
y_offset = (800 - h) // 2

fundo[y_offset:y_offset+h, x_offset:x_offset+w] = img

cv2.putText(fundo, "TESTE QR CODE", (240, 60),
            cv2.FONT_HERSHEY_SIMPLEX, 1,
            (60, 60, 60), 2)

cv2.putText(fundo, "Pressione qualquer tecla para continuar", (120, 750),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6,
            (100, 100, 100), 1)

# título
cv2.putText(fundo, "TESTE QR CODE", (240, 60),
            cv2.FONT_HERSHEY_SIMPLEX, 1,
            (60, 60, 60), 2)

cv2.imshow("QR Code Teste", fundo)

cv2.putText(
    fundo,
    "Pressione qualquer tecla para continuar",
    (140, 750),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.6,
    (80, 80, 80),
    2
)

print("\nPressione qualquer tecla para continuar")
cv2.waitKey(0)
cv2.destroyAllWindows()

# validação segura
if ultimo_qr and isinstance(ultimo_qr, str):
    if ultimo_qr.startswith("http"):
        webbrowser.open(ultimo_qr)
    else:
        print("QR não é link válido:", ultimo_qr)
else:
    print("Nenhum QR válido.")

# histórico
print("\nHistórico:")
for item in historico:
    print("-", item)