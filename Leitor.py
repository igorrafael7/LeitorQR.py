# =========================================================
# IMPORTAÇÃO DAS BIBLIOTECAS
# =========================================================

# OpenCV
# Responsável pela câmera e processamento da imagem
import cv2

# CustomTkinter
# Biblioteca para criar interface moderna
import customtkinter as ctk

# filedialog -> abre explorador de arquivos
# messagebox -> mostra mensagens na tela
from tkinter import filedialog, messagebox

# pyzbar
# Responsável por ler QR Codes
from pyzbar.pyzbar import decode

# Pillow
# Biblioteca de imagens
from PIL import Image

# webbrowser
# Abre links no navegador padrão
import webbrowser


# =========================================================
# CONFIGURAÇÕES DA INTERFACE
# =========================================================

# Define tema escuro
ctk.set_appearance_mode("dark")

# Define cor padrão azul
ctk.set_default_color_theme("blue")


# =========================================================
# CRIAÇÃO DA JANELA PRINCIPAL
# =========================================================

# Cria a aplicação
app = ctk.CTk()

# Define título da janela
app.title("Leitor Profissional de QR Code")

# Define tamanho da janela
app.geometry("700x500")

# Impede redimensionamento
app.resizable(False, False)


# =========================================================
# VARIÁVEIS GLOBAIS
# =========================================================

# Lista que guarda histórico dos QR Codes
historico = []

# Guarda último QR detectado
ultimo_qr = ""


# =========================================================
# FUNÇÃO: ATUALIZAR HISTÓRICO
# =========================================================

def atualizar_historico():

    # Limpa o campo de histórico
    historico_box.delete("1.0", "end")

    # Percorre todos os itens da lista
    for item in historico:

        # Adiciona item na caixa de texto
        historico_box.insert("end", f"{item}\n\n")


# =========================================================
# FUNÇÃO: MOSTRAR QR DETECTADO
# =========================================================

def mostrar_qr(data):

    global ultimo_qr

    # Salva último QR encontrado
    ultimo_qr = data

    # Libera edição da caixa
    resultado_texto.configure(state="normal")

    # Limpa texto anterior
    resultado_texto.delete("1.0", "end")

    # Mostra novo QR
    resultado_texto.insert("end", data)

    # Bloqueia edição novamente
    resultado_texto.configure(state="disabled")

    # Evita repetir no histórico
    if data not in historico:

        # Adiciona no histórico
        historico.append(data)

        # Atualiza interface
        atualizar_historico()


# =========================================================
# FUNÇÃO: ABRIR LINK
# =========================================================

def abrir_link():

    # Verifica se o QR começa com http
    if ultimo_qr.startswith("http"):

        # Abre no navegador
        webbrowser.open(ultimo_qr)

    else:

        # Mostra mensagem
        messagebox.showinfo(
            "QR Code",
            "O conteúdo não é um link."
        )


# =========================================================
# FUNÇÃO: COPIAR QR CODE
# =========================================================

def copiar_qr():

    # Verifica se existe QR lido
    if ultimo_qr:

        # Limpa área de transferência
        app.clipboard_clear()

        # Copia texto
        app.clipboard_append(ultimo_qr)

        # Mensagem de sucesso
        messagebox.showinfo(
            "Copiado",
            "QR Code copiado com sucesso!"
        )


# =========================================================
# FUNÇÃO: LER QR CODE POR IMAGEM
# =========================================================

def ler_imagem():

    # Abre explorador de arquivos
    caminho = filedialog.askopenfilename(

        # Título da janela
        title="Escolha uma imagem",

        # Tipos permitidos
        filetypes=[
            ("Imagens", "*.png *.jpg *.jpeg *.bmp")
        ]
    )

    # Se usuário cancelar
    if not caminho:
        return

    # Lê imagem usando OpenCV
    imagem = cv2.imread(caminho)

    # Detecta QR Codes
    qrcodes = decode(imagem)

    # Se encontrou QR
    if qrcodes:

        # Percorre todos os QR Codes
        for qr in qrcodes:

            # Converte bytes para texto
            data = qr.data.decode("utf-8")

            # Mostra na interface
            mostrar_qr(data)

    else:

        # Caso não encontre QR
        messagebox.showwarning(
            "QR Code",
            "Nenhum QR Code encontrado."
        )


# =========================================================
# FUNÇÃO: ABRIR CÂMERA
# =========================================================

def abrir_camera():

    # Pergunta permissão ao usuário
    resposta = messagebox.askyesno(
        "Permissão",
        "Deseja permitir acesso à câmera?"
    )

    # Se usuário negar
    if not resposta:
        return

    # Inicia webcam
    cap = cv2.VideoCapture(0)

    # Loop infinito da câmera
    while True:

        # Captura frame da câmera
        ret, frame = cap.read()

        # Se não conseguir capturar
        if not ret:
            break

        # Procura QR Codes no frame
        qrcodes = decode(frame)

        # Percorre QR Codes encontrados
        for qr in qrcodes:

            # Converte conteúdo
            data = qr.data.decode("utf-8")

            # Mostra na interface
            mostrar_qr(data)

            # Pega posição do QR
            x, y, w, h = qr.rect

            # Desenha retângulo verde
            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                3
            )

            # Mostra texto acima do QR
            cv2.putText(
                frame,
                data,
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 255, 0),
                2
            )

        # Texto auxiliar na tela
        cv2.putText(
            frame,
            "Pressione Q para sair",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        # Mostra câmera
        cv2.imshow("Camera QR Code", frame)

        # Fecha ao apertar Q
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    # Libera câmera
    cap.release()

    # Fecha janelas OpenCV
    cv2.destroyAllWindows()


# =========================================================
# TÍTULO PRINCIPAL
# =========================================================

titulo = ctk.CTkLabel(
    app,
    text="Leitor Profissional de QR Code",
    font=("Arial", 28, "bold")
)

titulo.pack(pady=20)


# =========================================================
# FRAME DOS BOTÕES
# =========================================================

frame_botoes = ctk.CTkFrame(app)
frame_botoes.pack(pady=10)


# =========================================================
# BOTÃO: ABRIR CÂMERA
# =========================================================

btn_camera = ctk.CTkButton(
    frame_botoes,
    text="📷 Abrir Câmera",
    width=200,
    height=45,
    command=abrir_camera
)

btn_camera.grid(row=0, column=0, padx=10, pady=10)


# =========================================================
# BOTÃO: LER IMAGEM
# =========================================================

btn_imagem = ctk.CTkButton(
    frame_botoes,
    text="📁 Ler Imagem",
    width=200,
    height=45,
    command=ler_imagem
)

btn_imagem.grid(row=0, column=1, padx=10, pady=10)


# =========================================================
# TEXTO: ÚLTIMO QR
# =========================================================

resultado_label = ctk.CTkLabel(
    app,
    text="Último QR Detectado:",
    font=("Arial", 18, "bold")
)

resultado_label.pack(pady=(20, 5))


# =========================================================
# CAIXA DE RESULTADO
# =========================================================

resultado_texto = ctk.CTkTextbox(
    app,
    width=600,
    height=80,
    font=("Arial", 14)
)

resultado_texto.pack()

# Bloqueia edição manual
resultado_texto.configure(state="disabled")


# =========================================================
# FRAME DOS BOTÕES DE AÇÃO
# =========================================================

frame_acoes = ctk.CTkFrame(app)
frame_acoes.pack(pady=15)


# =========================================================
# BOTÃO: ABRIR LINK
# =========================================================

btn_abrir = ctk.CTkButton(
    frame_acoes,
    text="🌐 Abrir Link",
    width=180,
    command=abrir_link
)

btn_abrir.grid(row=0, column=0, padx=10)


# =========================================================
# BOTÃO: COPIAR QR
# =========================================================

btn_copiar = ctk.CTkButton(
    frame_acoes,
    text="📋 Copiar",
    width=180,
    command=copiar_qr
)

btn_copiar.grid(row=0, column=1, padx=10)


# =========================================================
# TEXTO: HISTÓRICO
# =========================================================

historico_label = ctk.CTkLabel(
    app,
    text="Histórico",
    font=("Arial", 18, "bold")
)

historico_label.pack(pady=(20, 5))


# =========================================================
# CAIXA DO HISTÓRICO
# =========================================================

historico_box = ctk.CTkTextbox(
    app,
    width=600,
    height=120,
    font=("Arial", 13)
)

historico_box.pack()


# =========================================================
# INICIA O SISTEMA
# =========================================================

app.mainloop()