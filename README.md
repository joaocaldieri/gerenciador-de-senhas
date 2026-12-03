# Gerenciador de Senhas

Em 2024 eu fiz um [gerador de senhas](https://github.com/joaocaldieri/gerador-de-senhas) em Python. Ele funcionava, mas eu tinha menos conhecimento do que tenho hoje, e olhando de novo vi alguns problemas. O maior deles: as senhas ficavam em um arquivo `senhas.txt`, que qualquer pessoa podia abrir e ler.

Estou postando esta versão 2 porque resolvi voltar nesse projeto pessoal e corrigir isso.

## O que mudou

| Antes | Agora |
|---|---|
| Senhas em um `.txt` aberto | Senhas criptografadas em um banco SQLite |
| Qualquer um abria | Precisa da senha mestra |
| Usava `random` | Usa `secrets`, que é o certo para senhas |
| Só gerava senha | Também salva uma senha que você já tem |
| Tudo em um arquivo | Cada parte no seu arquivo |

## Como funciona

Na primeira vez, o programa pede para criar uma senha mestra. Ela não fica salva em lugar nenhum, só serve para criar a chave que abre as outras senhas.

Depois é só preencher o site e o usuário e clicar em **Salvar**. Se deixar a senha vazia, ele gera uma. Para usar, clique na linha e em **Copiar Senha**.

## Como rodar

```
pip install -r requirements.txt
python main.py
```

## Arquivos

- `main.py`: abre o programa
- `telas.py`: tela de login e tela principal
- `gerador.py`: gera a senha
- `cripto.py`: criptografa e descriptografa
- `banco.py`: salva, lista e apaga no SQLite

## O que ainda não é perfeito

- É um projeto de estudo, então não recomendo guardar senhas importantes nele
- Se esquecer a senha mestra, não tem como recuperar as senhas
- Só a senha é criptografada, o site e o usuário não
- A senha copiada continua na área de transferência

## O que quero fazer ainda

- Buscar por site
- Editar uma senha salva
