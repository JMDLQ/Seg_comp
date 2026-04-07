from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
import os

def ajustar_chave(chave):
    chave = chave.encode('utf-8')
    return chave[:8].ljust(8, b'0')

def criptografar_dados(dados, chave):
    chave = ajustar_chave(chave)
    cipher = DES.new(chave, DES.MODE_ECB)
    return cipher.encrypt(pad(dados, DES.block_size))

def descriptografar_dados(dados, chave):
    chave = ajustar_chave(chave)
    cipher = DES.new(chave, DES.MODE_ECB)
    return unpad(cipher.decrypt(dados), DES.block_size)

def texto_fixo():
    texto = "Este é um texto fixo para teste."
    chave = input("Digite a chave: ")

    criptografado = criptografar_dados(texto.encode(), chave)
    print("Criptografado:", criptografado)

    descriptografado = descriptografar_dados(criptografado, chave)
    print("Descriptografado:", descriptografado.decode())

def texto_console():
    texto = input("Digite o texto: ")
    chave = input("Digite a chave: ")

    criptografado = criptografar_dados(texto.encode(), chave)
    print("Criptografado:", criptografado)

    descriptografado = descriptografar_dados(criptografado, chave)
    print("Descriptografado:", descriptografado.decode())

def arquivo_texto():
    caminho = input("Digite o caminho do arquivo txt: ")
    chave = input("Digite a chave: ")

    with open(caminho, 'r', encoding='utf-8') as f:
        dados = f.read().encode()

    criptografado = criptografar_dados(dados, chave)

    with open("criptografado.txt", 'wb') as f:
        f.write(criptografado)

    print("Arquivo criptografado salvo como criptografado.txt")

    descriptografado = descriptografar_dados(criptografado, chave)

    with open("descriptografado.txt", 'wb') as f:
        f.write(descriptografado)

    print("Arquivo descriptografado salvo como descriptografado.txt")

def arquivo_binario():
    caminho = input("Digite o caminho do arquivo (imagem/pdf/etc): ")
    chave = input("Digite a chave: ")

    with open(caminho, 'rb') as f:
        dados = f.read()

    criptografado = criptografar_dados(dados, chave)

    with open("arquivo_criptografado.bin", 'wb') as f:
        f.write(criptografado)

    print("Arquivo criptografado salvo como arquivo_criptografado.bin")

    descriptografado = descriptografar_dados(criptografado, chave)

    with open("arquivo_restaurado", 'wb') as f:
        f.write(descriptografado)

    print("Arquivo restaurado salvo como arquivo_restaurado")

def menu():
    while True:
        print("\n==== MENU ====")
        print("1 - Texto fixo")
        print("2 - Texto do console")
        print("3 - Arquivo texto")
        print("4 - Arquivo binário")
        print("0 - Sair")

        opcao = input("Escolha: ")

        if opcao == '1':
            texto_fixo()
        elif opcao == '2':
            texto_console()
        elif opcao == '3':
            arquivo_texto()
        elif opcao == '4':
            arquivo_binario()
        elif opcao == '0':
            break
        else:
            print("Opção inválida!")


if __name__ == "__main__":
    menu()
