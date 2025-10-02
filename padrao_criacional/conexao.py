import mysql.connector as conn
class Conexao:
    def __init__(self, host, port, database, user, password):
        self.host = host
        self.port = port
        self.database = database
        self.user = user
        self.password = password

    def connection_factory(self, config):
        try:
            connection = conn.connect(config)
            print("conexão estabelecida com sucesso")
            return connection
        except conn.Error as erro:
            print(f"Erro ao conectar: {erro}")

    def fechar(self):
        self.close()