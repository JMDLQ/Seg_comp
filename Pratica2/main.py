from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import os

def ajustar_chave(chave_str, tamanho_bits):
    chave = chave_str.encode('utf-8')
    tamanho_bytes = tamanho_bits // 8
    return chave[:tamanho_bytes] if len(chave) > tamanho_bytes else chave.ljust(tamanho_bytes, b'0')

def criptografar_arquivo():
    caminho = input("Arquivo para criptografar: ")
    chave_str = input("Digite a chave: ")
    bits = int(input("Tamanho da chave (128 ou 256): "))
    modo = input("Modo (ECB, CBC, CFB, OFB, CTR): ").upper()

    chave = ajustar_chave(chave_str, bits)

    with open(caminho, 'rb') as f:
        dados = f.read()

    iv = None

    if modo == "ECB":
        cipher = AES.new(chave, AES.MODE_ECB)
        criptografado = cipher.encrypt(pad(dados, AES.block_size))

    elif modo == "CBC":
        iv = get_random_bytes(16)
        cipher = AES.new(chave, AES.MODE_CBC, iv)
        criptografado = cipher.encrypt(pad(dados, AES.block_size))

    elif modo == "CFB":
        iv = get_random_bytes(16)
        cipher = AES.new(chave, AES.MODE_CFB, iv)
        criptografado = cipher.encrypt(dados)

    elif modo == "OFB":
        iv = get_random_bytes(16)
        cipher = AES.new(chave, AES.MODE_OFB, iv)
        criptografado = cipher.encrypt(dados)

    elif modo == "CTR":
        cipher = AES.new(chave, AES.MODE_CTR)
        iv = cipher.nonce
        criptografado = cipher.encrypt(dados)

    else:
        print("Modo inválido")
        return

    pasta = os.path.dirname(caminho)
    nome = os.path.basename(caminho)
    nome_saida = os.path.join(pasta, nome + ".enc")

    with open(nome_saida, "wb") as f:
        header = modo.encode() + b"|"
        if iv:
            header += iv.hex().encode()
        else:
            header += b"NONE"
        header += b"\n"
        f.write(header)
        f.write(criptografado)

    print(f"Salvo em: {nome_saida}")

def descriptografar_arquivo():
    caminho = input("Arquivo criptografado (.enc): ")
    chave_str = input("Digite a chave: ")
    bits = int(input("Tamanho da chave (128 ou 256): "))

    chave = ajustar_chave(chave_str, bits)

    with open(caminho, "rb") as f:
        header = f.readline().strip()
        dados = f.read()

    modo, iv_hex = header.split(b"|")
    modo = modo.decode()

    iv = None
    if iv_hex != b"NONE":
        iv = bytes.fromhex(iv_hex.decode())

    if modo == "ECB":
        cipher = AES.new(chave, AES.MODE_ECB)
        resultado = unpad(cipher.decrypt(dados), AES.block_size)

    elif modo == "CBC":
        cipher = AES.new(chave, AES.MODE_CBC, iv)
        resultado = unpad(cipher.decrypt(dados), AES.block_size)

    elif modo == "CFB":
        cipher = AES.new(chave, AES.MODE_CFB, iv)
        resultado = cipher.decrypt(dados)

    elif modo == "OFB":
        cipher = AES.new(chave, AES.MODE_OFB, iv)
        resultado = cipher.decrypt(dados)

    elif modo == "CTR":
        cipher = AES.new(chave, AES.MODE_CTR, nonce=iv)
        resultado = cipher.decrypt(dados)

    else:
        print("Modo inválido no arquivo")
        return

    pasta = os.path.dirname(caminho)
    nome_base = os.path.basename(caminho)

    if nome_base.endswith(".enc"):
        nome_original = nome_base[:-4]
    else:
        nome_original = nome_base + "_restaurado"

    nome_saida = os.path.join(pasta, nome_original)

    with open(nome_saida, "wb") as f:
        f.write(resultado)

    print(f"Restaurado em: {nome_saida}")

def menu():
    while True:
        print("\n==== MENU AES ====")
        print("1 - Criptografar arquivo")
        print("2 - Descriptografar arquivo")
        print("0 - Sair")

        op = input("Escolha: ")

        if op == "1":
            criptografar_arquivo()
        elif op == "2":
            descriptografar_arquivo()
        elif op == "0":
            break
        else:
            print("Opção inválida")

if __name__ == "__main__":
    menu()
1
