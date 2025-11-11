# Esse arquivo conecta o Python ao banco de dados. Funciona como uma ponte. 
import mysql.connector

def conectar():
    conexao = mysql.connector.connect(
        host="localhost",      # onde o banco está rodando
        user="root",           # nome do usuário do MySQL
        password="SUA_SENHA",  # senha do MySQL
        database="biblioteca"  # nome do banco criado
    )
    return conexao
