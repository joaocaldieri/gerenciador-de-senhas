import base64
import hashlib
import os

from cryptography.fernet import Fernet


def criar_salt():
    return os.urandom(16)


# transforma a senha mestra em uma chave, a senha mestra nunca e salva
def gerar_chave(senha_mestra, salt):
    chave = hashlib.scrypt(senha_mestra.encode(), salt=salt, n=2**14, r=8, p=1, dklen=32)
    return base64.urlsafe_b64encode(chave)


def criptografar(texto, chave):
    return Fernet(chave).encrypt(texto.encode())


def descriptografar(texto, chave):
    return Fernet(chave).decrypt(texto).decode()
