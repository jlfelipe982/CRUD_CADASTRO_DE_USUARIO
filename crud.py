from database import conectar
from security import criptografar_senha

#-*- coding: utf-8 -*-


def criar_usuario(nome, email, senha):
    conn = conectar()
    cursor = conn.cursor()
    senha_cripto = criptografar_senha(senha)

    cursor.execute("INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)",
                   (nome, email, senha_cripto))
    conn.commit()
    conn.close()       

def listar_usuarios():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, email FROM usuarios")
    users = cursor.fetchall()
    conn.close()
    return users

def atualizar_usuario(id, nome, email, senha):
    conn = conectar()
    cursor = conn.cursor()
    senha_cripto = criptografar_senha(senha)
    
    cursor.execute("""
        UPDATE usuarios 
        SET nome = ?, email = ?, senha = ?
        WHERE id = ?
    """, (nome, email, senha_cripto, id))

    conn.commit()
    conn.close()

def deletar_usuario(id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM usuarios WHERE id = ?", (id,))
    conn.commit()
    conn.close()
