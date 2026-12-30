# Leitor de QR Code

Aplicativo desktop em Python para ler QR Codes pela câmera ou a partir de imagens PNG, JPG, JPEG e BMP. A interface permite copiar o conteúdo, abrir links no navegador e consultar o histórico da sessão sem entradas repetidas.

![Leitor exibindo o endereço do GitHub de Igor Rafael no resultado e no histórico](https://github.com/user-attachments/assets/2471f7e2-8f1d-475b-9466-d2a2db686b08)

## Como executar

Use Python 3 com Tkinter. No Ubuntu ou Debian, instale as dependências do sistema com `sudo apt install python3-tk python3-venv libzbar0`. No Windows, use a instalação do Python com Tcl/Tk.

```bash
git clone https://github.com/igorrafael7/LeitorQR.py.git
cd LeitorQR.py
python -m venv .venv
```

Ative o ambiente com `source .venv/bin/activate` no Linux ou `.venv\Scripts\activate.bat` no Prompt de Comando do Windows. No Linux, use `python3` para criar o ambiente se o comando `python` não estiver disponível.

```bash
python -m pip install opencv-python customtkinter pyzbar pillow
python Leitor.py
```

## Como usar

- **Ler Imagem** abre o seletor de arquivos. Para começar, escolha `qrcode.png` na pasta do projeto.
- **Abrir Câmera** solicita permissão para usar a webcam. Pressione **q** na janela da câmera para encerrar a leitura.
- **Copiar** e **Abrir Link** usam o último resultado detectado.
