# import connection_builder as ConnectionBuilder
# import conexao as Conexao
from connection_builder import ConnectionBuilder

if __name__ == "__main__":
    builder = ConnectionBuilder()
    builder.build()

    print("...fazendo as consultas ao banco de dados...")

    if builder.cursor:
        print("fechando o cursor")
        builder.cursor.close()
    if builder.connection:
        print("fechando a conexão")
        builder.connection.close()