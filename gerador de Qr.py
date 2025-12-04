import random 
import qrcode as qr
import string
import os

def nome_aleatorio(tamanho=12):
    caracteres = string.ascii_letters + string.digits  # A-Z, a-z, 0-9
    return ''.join(random.choice(caracteres) for _ in range(tamanho))

caminho_pasta = 'GeradorQRcode'
if not os.path.exists(caminho_pasta):
    os.makedirs(caminho_pasta)
os.chdir(caminho_pasta)
    
print(nome_aleatorio(10))

imagem = qr.make(input('Digite o texto ou link para gerar o QR Code: '))
imagem.save(nome_aleatorio() + ".png")