import FreeSimpleGUI as sg
from cryptography.fernet import InvalidToken

from cripto import criar_salt, gerar_chave, criptografar, descriptografar
from gerador import gerar_senha

sg.theme('Black')


class TelaLogin:
    def __init__(self, banco):
        self.banco = banco
        self.config = banco.pegar_config()

        if self.config:
            texto = 'Digite sua senha mestra'
        else:
            texto = 'Crie uma senha mestra (minimo 8 caracteres)'

        layout = [
            [sg.Text(texto)],
            [sg.Input(key='mestra', password_char='*', size=(35, 1))],
            [sg.Button('Entrar', bind_return_key=True)]
        ]
        self.janela = sg.Window('Gerenciador de Senhas', layout)

    def Iniciar(self):
        chave = None
        while True:
            evento, valores = self.janela.read()
            if evento == sg.WINDOW_CLOSED:
                break
            if evento == 'Entrar':
                chave = self.entrar(valores['mestra'])
                if chave:
                    break
        self.janela.close()
        return chave

    def entrar(self, mestra):
        if not self.config:
            return self.criar_mestra(mestra)

        salt, teste = self.config
        chave = gerar_chave(mestra, salt)
        try:
            descriptografar(teste, chave)
            return chave
        except InvalidToken:
            sg.popup('Senha mestra errada!')
            return None

    def criar_mestra(self, mestra):
        if len(mestra) < 8:
            sg.popup('A senha mestra precisa ter pelo menos 8 caracteres')
            return None

        salt = criar_salt()
        chave = gerar_chave(mestra, salt)
        self.banco.salvar_config(salt, criptografar('ok', chave))
        return chave


class TelaPrincipal:
    def __init__(self, banco, chave):
        self.banco = banco
        self.chave = chave
        self.senhas = banco.listar_senhas()

        layout = [
            [sg.Text('Site/Software', size=(13, 1)), sg.Input(key='site', size=(30, 1))],
            [sg.Text('E-mail/Usuário', size=(13, 1)), sg.Input(key='usuario', size=(30, 1))],
            [sg.Text('Senha', size=(13, 1)), sg.Input(key='senha', password_char='*', size=(30, 1))],
            [sg.Text('Deixe a senha vazia para gerar uma nova')],
            [sg.Text('Quantidade de caracteres'),
             sg.Combo(values=list(range(8, 51)), key='total_chars', default_value=16, size=(3, 1), readonly=True),
             sg.Checkbox('Símbolos', key='simbolos', default=True)],
            [sg.Button('Salvar')],
            [sg.Table(values=self.montar_tabela(), headings=['Site', 'Usuário', 'Senha'], key='tabela',
                      col_widths=[15, 22, 10], auto_size_columns=False, justification='left', num_rows=8)],
            [sg.Button('Copiar Senha'), sg.Button('Apagar')]
        ]
        self.janela = sg.Window('Gerenciador de Senhas', layout)

    def Iniciar(self):
        while True:
            evento, valores = self.janela.read()
            if evento == sg.WINDOW_CLOSED:
                break
            if evento == 'Salvar':
                self.salvar(valores)
            if evento == 'Copiar Senha':
                self.copiar(valores)
            if evento == 'Apagar':
                self.apagar(valores)
        self.janela.close()

    def montar_tabela(self):
        linhas = []
        for id_senha, site, usuario, senha in self.senhas:
            linhas.append([site, usuario, '********'])
        return linhas

    def atualizar_tabela(self):
        self.senhas = self.banco.listar_senhas()
        self.janela['tabela'].update(values=self.montar_tabela())

    def pegar_selecionada(self, valores):
        if not valores['tabela']:
            sg.popup('Selecione uma senha na tabela')
            return None
        return self.senhas[valores['tabela'][0]]

    def salvar(self, valores):
        if not valores['site'] or not valores['usuario']:
            sg.popup('Preencha o site e o usuário')
            return

        nova_senha = valores['senha']
        if not nova_senha:
            nova_senha = gerar_senha(int(valores['total_chars']), valores['simbolos'])

        self.banco.salvar_senha(valores['site'], valores['usuario'], criptografar(nova_senha, self.chave))
        self.janela['site'].update('')
        self.janela['usuario'].update('')
        self.janela['senha'].update('')
        self.atualizar_tabela()

    def copiar(self, valores):
        selecionada = self.pegar_selecionada(valores)
        if selecionada:
            sg.clipboard_set(descriptografar(selecionada[3], self.chave))
            sg.popup('Senha copiada!')

    def apagar(self, valores):
        selecionada = self.pegar_selecionada(valores)
        if selecionada and sg.popup_yes_no(f'Apagar a senha de {selecionada[1]}?') == 'Yes':
            self.banco.apagar_senha(selecionada[0])
            self.atualizar_tabela()
