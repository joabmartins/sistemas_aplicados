import conexao as Conexao
class ConnectionBuilder:
    def __init__(self, config):
        self.config = config
        self.connection = None
        self.cursor = None

    # def build(self):
    def build(self):
        # obter conexão
        self.connection = Conexao.connection_factory(self.config)
        # obter cursor
        self.cursor = self.connection.cursor()
        return self