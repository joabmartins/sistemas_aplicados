# 1. Alterar importação de pacotes para importação de classe
# import connection_builder as ConnectionBuilder
#import conexao as Conexao
from connection_builder import ConnectionBuilder
# 4.5. remover o conexão que esta sendo feito agora no builder
# from conexao import Conexao
if __name__ == "__main__":
    # 4.6. remover o conexão que esta sendo feito agora no builder
    # config = Conexao("localhost", 3307, "projeto_db", "root", "admin")
    # 3. Add instanciar o builder
    # builder = ConnectionBuilder.build(config)
    # builder = ConnectionBuilder(config)
    builder = ConnectionBuilder()
    builder.build()

    # 7. fazer algo e fechar ambos
    print("...fazendo as consultas ao banco de dados...")

    if builder.cursor:
        print("fechando o cursor")
        builder.cursor.close()
    if builder.connection:
        print("fechando a conexão")
        builder.connection.close()

