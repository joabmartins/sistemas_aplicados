import connection_builder as ConnectionBuilder
import conexao as Conexao
if __name__ == "__main__":
    config = Conexao("localhost", 3307, "projeto_db", "root", "admin")
    builder = ConnectionBuilder.build(config)