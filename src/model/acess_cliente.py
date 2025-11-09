from .database_connection import DatabaseConnection
import mysql.connector

class AcessCliente:
    def __init__(self):
        self.db = DatabaseConnection()
        self.conexao = self.db.conectar()
        self.cursor = self.conexao.cursor()

    def cadastrar_cliente(self, nome: str, telefone: str):
        try:
            sql_nome = "INSERT INTO cliente (nomecliente) VALUES (%s)"
            self.cursor.execute(sql_nome,(nome,))
            self.conexao.commit()

            codcliente_gerado = self.cursor.lastrowid

            sql_telefone = "INSERT INTO telefone (numtelefone, codCliente) VALUES (%s, %s)"
            self.cursor.execute(sql_telefone, (telefone, codcliente_gerado))
            self.conexao.commit()
            return codcliente_gerado
        
        except mysql.connector.Error as err:
            print(f"Erro ao cadastrar cliente: {err}")

    def buscar_cliente(self, nome):
        nome = str(nome).strip()
        termo_busca = f"%{nome}%"

        sql_buscar = """
        SELECT c.codcliente, c.nomecliente, f.numtelefone
            FROM cliente AS c
            LEFT JOIN telefone AS f ON c.codcliente = f.codcliente
            WHERE c.is_ativo = 1
            AND c.nomecliente LIKE %s;
            """
        self.cursor.execute(sql_buscar, (termo_busca,))
        resultado = self.cursor.fetchall()
        return resultado
    
    def apagar_cliente(self, codcliente):
        sql = "UPDATE cliente SET is_ativo = 0 WHERE codcliente = %s"
        self.cursor.execute(sql, (codcliente,))
        self.conexao.commit()

    def editar_nome(self, codcliente, nome):
        sql = "UPDATE cliente SET nomecliente = %s WHERE codcliente = %s"
        self.cursor.execute(sql, (nome, codcliente))
        self.conexao.commit()

    def editar_telefone(self, codcliente, telefone):
        sql = "UPDATE telefone SET numtelefone = %s WHERE codcliente = %s"
        self.cursor.execute(sql, (telefone, codcliente))
        self.conexao.commit()
