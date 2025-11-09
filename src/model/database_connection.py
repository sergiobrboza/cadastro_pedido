import mysql.connector

class DatabaseConnection:
    def __init__(self):
        self.config = {
            'host': 'localhost',
            'user': '',
            'password': '',
            'database': ''
        }

    def conectar(self):
        try:
            cnx = mysql.connector.connect(**self.config)
            return cnx
        except mysql.connector.Error as err:
            print(f"Erro ao conectar no banco: {err}")
            return None