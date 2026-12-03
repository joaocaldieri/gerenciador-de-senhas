from banco import Banco
from telas import TelaLogin, TelaPrincipal

banco = Banco('senhas.db')

login = TelaLogin(banco)
chave = login.Iniciar()

if chave:
    principal = TelaPrincipal(banco, chave)
    principal.Iniciar()

banco.fechar()
