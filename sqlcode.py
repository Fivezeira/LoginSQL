import sqlite3
import os

pasta_atual = os.path.dirname(__file__)

caminho_banco = os.path.join(pasta_atual, "login.db")

conexao = sqlite3.connect(caminho_banco)

cursor = conexao.cursor()

def salvardados():
    usuario = registraruser()
    if usuario is None:
        return
    nick = usuario["nick"]
    senha = usuario["password"]
    cursor.execute("""INSERT INTO users (nick, password) VALUES (?, ?)
""", (nick, senha))
    conexao.commit()
    print("Registro criado!")


def registraruser():
    nick = input("Digite o nick que você quer registrar:")
    password = input("Digite a password para seu login:")
    repassword = input("Digite a password novamente:")
    if repassword != password:
        print("Você digitou a senha errado!")
        return None
    dados_usuario = {
            "nick" : nick,
            "password": password
        }
    if nickexiste(dados_usuario):
        print("Esse nick já existe!")
        return None
    return dados_usuario

def verificardados(usuario):
    nick = usuario["nick"]
    senha = usuario["password"]
    cursor.execute("""
SELECT * FROM users WHERE nick = ? AND password = ?""", (nick, senha))
    resultado = cursor.fetchone()

    if resultado:
        return True
    
    return False


def nickexiste(usuario):
    nick = usuario["nick"]
    cursor.execute("""
SELECT * FROM users WHERE nick = ?""", (nick,))
    resultado = cursor.fetchone()
    if resultado:
        return True
    
    return False

def loginuser():
    nome = input("Digite seu nick para logar:")
    senha = input("Digite seu password pra logar:")
    dados_login = {
        "nick" : nome,
        "password": senha
    }
    if verificardados(dados_login):
        print("Você logou!")
    else:
        print("Seu login está incorreto!")