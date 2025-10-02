import mysql.connector as conn

# 4. Transformar o Conexão em config (alterar o nome do arquivo)
# class Conexao:
class Config:
    def __init__(self, host, port, database, user, password):
        self.host = host
        self.port = port
        self.database = database
        self.user = user
        self.password = password

    # 4.1. não precisa de config porque ele é o config
    # def connection_factory(self, config):
    def connection_factory(self):
        try:
            # 5. passar item por item
            # connection = conn.connect(self)
            connection = conn.connect(
                host=self.host,
                port=self.port,
                database=self.database,
                user=self.user,
                password=self.password,
            )
            print("conexão estabelecida com sucesso")
            return connection
        except conn.Error as erro:
            print(f"Erro ao conectar: {erro}")

    # 4.1. se não é conexão a gente não fecha aqui
    # def fechar(self):
    #    self.close()