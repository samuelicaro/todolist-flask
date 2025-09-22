from banco import Banco
import ast

# Conexão única com o banco
conn = Banco(
    host="localhost",
    port=5432,
    db="todolist",
    user="postgres",   # mantém sempre o mesmo user!
    password="admin"
)

SQL_LISTAR_TAREFAS = 'SELECT * FROM Tarefa'
SQL_NOVA_TAREFA = "INSERT INTO Tarefa(titulo, descricao, data, feito) VALUES (%s, %s, %s, %s)"
SQL_LISTAR_CONCLUIDAS = "SELECT * FROM Tarefa WHERE feito = True"
SQL_CONCLUI_TAREFA = "UPDATE Tarefa SET feito = True WHERE id = %s"
SQL_APAGA_TAREFA = "DELETE FROM Tarefa WHERE id = %s"
SQL_ATUALIZA_TAREFA = "UPDATE Tarefa SET titulo = %s, descricao = %s, data = %s WHERE id = %s"

class Tarefa():
    def __init__(self, titulo, desc, data):
        self.titulo = titulo
        self.desc = desc
        self.data = data
        self.__feito = False

    def concluirTarefa(self):
        self.__feito = True
        return 'Tarefa concluída!'
    
    def get_feito(self):
        return self.__feito

def toDict(resultado):
    lista = []
    for x in range(len(resultado)):
        dicionario = {
            'id': resultado[x][0],
            'titulo': resultado[x][1],
            'desc': resultado[x][2],
            'data': resultado[x][3].isoformat(),
            'feito': resultado[x][4],
        }
        lista.append(dicionario)
    return lista

def listar():
    cursor = conn.connection.cursor()
    cursor.execute(SQL_LISTAR_TAREFAS)
    resultado = cursor.fetchall()
    cursor.close()
    return toDict(resultado)

def listar_concluidas():
    cursor = conn.connection.cursor()
    cursor.execute(SQL_LISTAR_CONCLUIDAS)
    resultado = cursor.fetchall()
    cursor.close()
    return toDict(resultado)

def criarTarefa(tarefa):
    cursor = conn.connection.cursor()
    cursor.execute(SQL_NOVA_TAREFA, (tarefa.titulo, tarefa.desc, tarefa.data, tarefa.get_feito()))
    conn.connection.commit()
    print("Status:", cursor.statusmessage)
    cursor.close()
    return 'Tarefa criada com sucesso!'

def concluiTarefa(tarefa):
    cursor = conn.connection.cursor()
    cursor.execute(SQL_CONCLUI_TAREFA, (tarefa["id"],))
    conn.connection.commit()
    print("Status:", cursor.statusmessage)
    cursor.close()
    return 'Tarefa concluída com sucesso'

def apagaTarefa(tarefa):
    cursor = conn.connection.cursor()
    cursor.execute(SQL_APAGA_TAREFA, (tarefa["id"],))
    conn.connection.commit()
    print("Status:", cursor.statusmessage)
    cursor.close()
    return 'Tarefa deletada com sucesso'

def atualizaTarefa(titulo, desc, data, tarefa):
    cursor = conn.connection.cursor()
    dado = ast.literal_eval(tarefa)
    cursor.execute(SQL_ATUALIZA_TAREFA, (titulo, desc, data, dado["id"],))
    conn.connection.commit()
    print("Status:", cursor.statusmessage)
    cursor.close()
    return 'Tarefa atualizada com sucesso'