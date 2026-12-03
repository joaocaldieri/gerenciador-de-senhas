import secrets

LETRAS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
NUMEROS = '1234567890'
SIMBOLOS = '!@#$%&*'


def gerar_senha(total_chars, usar_simbolos=True):
    char_list = LETRAS + NUMEROS
    if usar_simbolos:
        char_list += SIMBOLOS

    new_pass = ''
    for i in range(total_chars):
        new_pass += secrets.choice(char_list)
    return new_pass
