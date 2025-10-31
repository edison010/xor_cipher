import random
def xor_cipher ():
    mensaje = input("Ingrese el texto: ")
    llave = [random.randint(0, 1) for _ in mensaje]
    cifrado = "".join(chr(ord(letra) ^ llave[i]) for i, letra in enumerate(mensaje))
    descifrado = "".join(chr(ord(letra) ^ llave[i]) for i, letra in enumerate(cifrado))
    print("Llave:", llave)
    print("Cifrado:", cifrado)
    print("Original:", descifrado)
xor_cipher()