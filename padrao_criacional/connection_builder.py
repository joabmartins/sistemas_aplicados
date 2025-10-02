# import conexao as Conexao
from config import Config
import mysql.connector as conn

class ConnectionBuilder:
    def __init__(self):
        self.config = None
        self.connection = None
        self.cursor = None

    def build(self):
        # obter conexão
        self.config = Config("localhost", 3307, "projeto_db", "root", "admin")
        self.connection = self.config.connection_factory()
        # obter cursor
        if self.connection:
            try:
                self.cursor = self.connection.cursor()
                print("cursor obtido com sucesso")
            except conn.Error as erro:
                print(f"Erro ao obter cursor: {erro}")
                self.cursor = None