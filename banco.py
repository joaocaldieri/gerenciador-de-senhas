import sqlite3


class Banco:
    def __init__(self, arquivo):
        self.conexao = sqlite3.connect(arquivo)
        self.criar_tabelas()

    def criar_tabelas(self):
        self.conexao.execute('CREATE TABLE IF NOT EXISTS config (salt BLOB, teste BLOB)')
        self.conexao.execute('''
            CREATE TABLE IF NOT EXISTS senhas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                site TEXT,
                usuario TEXT,
                senha BLOB
            )
        ''')
        self.conexao.commit()

    def pegar_config(self):
        return self.conexao.execute('SELECT salt, teste FROM config').fetchone()

    def salvar_config(self, salt, teste):
        self.conexao.execute('INSERT INTO config VALUES (?, ?)', (salt, teste))
        self.conexao.commit()

    def salvar_senha(self, site, usuario, senha):
        self.conexao.execute('INSERT INTO senhas (site, usuario, senha) VALUES (?, ?, ?)', (site, usuario, senha))
        self.conexao.commit()

    def listar_senhas(self):
        return self.conexao.execute('SELECT id, site, usuario, senha FROM senhas ORDER BY site').fetchall()

    def apagar_senha(self, id_senha):
        self.conexao.execute('DELETE FROM senhas WHERE id = ?', (id_senha,))
        self.conexao.commit()

    def fechar(self):
        self.conexao.close()
