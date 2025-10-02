import mysql.connector as conn
class Config:
    def __init__(self, host, port, database, user, password):
        self.host = host
        self.port = port
        self.database = database
        self.user = user
        self.password = password

    def connection_factory(self):
        try:
            connection = conn.connect(
                host=self.host,
                port=self.port,
                database=self.database,
                user=self.user,
                password=self.password
            )
            print("conexão estabelecida com sucesso")
            return connection
        except conn.Error as erro:
            print(f"Erro ao conectar: {erro}")
            return None