# 2. Alterar importação de pacotes para importação de classe
# import conexao as Conexao

# 4.2. Mudou o arquivo conexao para config
# from conexao import Conexao
from config import Config

# 6.1. importar o conn para exibir o erro
import mysql.connector as conn

class ConnectionBuilder:
    # 4.7. Não está mais passando o config
    # def __init__(self, config):
    def __init__(self):
        # self.config = config
        self.config = None
        self.connection = None
        self.cursor = None

    def build(self):
        # obter conexão
        # 4.3. config que chama a função e não conexão
        # self.connection = Conexao.connection_factory(self.config)
        # 4.4. criar a config já no builder
        #self.connection = self.config.connection_factory()
        self.config = Config("localhost", 3307, "projeto_db", "root", "admin")
        self.connection = self.config.connection_factory()
        # obter cursor
        # 6. melhorar o cursor tratando exception
        # self.cursor = self.connection.cursor()
        # return self
        if self.connection:
            try:
                self.cursor = self.connection.cursor()
                print("cursor obtido com sucesso")
            except conn.Error as erro:
                print(f"Erro ao obter cursor: {erro}")
                self.cursor = None