# Gerenciador de Senhas

Em 2024 fiz um [gerador de senhas](https://github.com/joaocaldieri/gerador-de-senhas) que salvava tudo em um arquivo de texto aberto. Eu sabia bem menos na época, então voltei no projeto para corrigir isso.

## Como funciona

Na primeira vez, você cria uma senha mestra. É com ela que o programa abre as outras, que ficam criptografadas em um banco SQLite.

- **Salvar:** preencha site, usuário e senha. Com a senha em branco, ele gera uma
- **Copiar:** clique na linha e em **Copiar Senha**
- **Apagar:** clique na linha e em **Apagar**

## Como rodar

```
pip install -r requirements.txt
python main.py
```

## Arquivos

- `main.py`: abre o programa
- `telas.py`: as telas
- `gerador.py`: gera a senha
- `cripto.py`: criptografia
- `banco.py`: SQLite

A senha mestra não tem como ser recuperada. É um projeto de estudo.

## Falta fazer

- [ ] buscar por site
- [ ] editar senha
