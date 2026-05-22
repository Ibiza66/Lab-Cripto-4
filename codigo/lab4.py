
from Crypto.Cipher import DES, DES3, AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import base64


def ajustar_clave(clave, longitud):
    clave_bytes = clave.encode()

    if len(clave_bytes) < longitud:
        faltan = longitud - len(clave_bytes)
        clave_bytes += get_random_bytes(faltan)

    elif len(clave_bytes) > longitud:
        clave_bytes = clave_bytes[:longitud]

    return clave_bytes


def cifrar_descifrar(algoritmo, clave_len, iv_len):

    texto = input("Ingrese texto: ")
    clave = input("Ingrese clave: ")
    iv = input("Ingrese IV: ")

    clave_final = ajustar_clave(clave, clave_len)

    iv_bytes = iv.encode()

    if len(iv_bytes) < iv_len:
        iv_bytes += b'0' * (iv_len - len(iv_bytes))

    elif len(iv_bytes) > iv_len:
        iv_bytes = iv_bytes[:iv_len]

    print("\nClave final utilizada:", clave_final)
    print("IV final:", iv_bytes)

    texto_bytes = texto.encode()

    cipher = algoritmo.new(clave_final, algoritmo.MODE_CBC, iv_bytes)

    cifrado = cipher.encrypt(
        pad(texto_bytes, algoritmo.block_size)
    )

    cifrado_b64 = base64.b64encode(cifrado)

    print("\nTexto cifrado:")
    print(cifrado_b64.decode())

    decipher = algoritmo.new(clave_final, algoritmo.MODE_CBC, iv_bytes)

    descifrado = unpad(
        decipher.decrypt(cifrado),
        algoritmo.block_size
    )

    print("\nTexto descifrado:")
    print(descifrado.decode())


while True:

    print("\n=== LABORATORIO 4 ===")
    print("1. DES")
    print("2. 3DES")
    print("3. AES-256")
    print("4. Salir")

    opcion = input("Seleccione algoritmo: ")

    if opcion == "1":
        cifrar_descifrar(DES, 8, 8)

    elif opcion == "2":
        cifrar_descifrar(DES3, 24, 8)

    elif opcion == "3":
        cifrar_descifrar(AES, 32, 16)

    elif opcion == "4":
        break

    else:
        print("Opción inválida")
