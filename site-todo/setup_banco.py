import psycopg2

class Banco():
    def __init__(self, host, user, password, db, port):
        self.connection = psycopg2.connect(
            host=host,
            user=user,
            password=password,
            database=db,
            port=port,
        )

print("Conectando...")

# conecta no banco "postgres" só para criar/dropar
conn = Banco(
    host="localhost",
    port=5432,
    db="postgres",
    user="postgres",
    password="admin"
)

conn.connection.autocommit = True

try:
    cur = conn.connection.cursor()
    print("Conexão feita com sucesso!")
except:
    print("Conexão não realizada.")


# derruba e recria o banco todolist
cur.execute("""
    SELECT pg_terminate_backend(pid)
    FROM pg_stat_activity
    WHERE datname = 'todolist'
      AND pid <> pg_backend_pid();
""")
cur.execute("DROP DATABASE IF EXISTS todolist;")
cur.execute("CREATE DATABASE todolist WITH ENCODING 'UTF8';")

cur.close()
conn.connection.close()

# agora abre uma nova conexão, mas para o banco "todolist"
conn2 = Banco(
    host="localhost",
    port=5432,
    db="todolist",
    user="postgres",   
    password="admin"
)
cur2 = conn2.connection.cursor()

# cria tabela dentro do todolist
cur2.execute("""
CREATE TABLE Tarefa (
    id SERIAL PRIMARY KEY,
    titulo VARCHAR(100) NOT NULL,
    descricao VARCHAR(255) NOT NULL,
    data DATE NOT NULL,
    feito BOOLEAN NOT NULL
);
""")

cur2.execute("INSERT INTO Tarefa(titulo, descricao, data, feito) VALUES ('terminar todolist', 'preciso terminar logo', '2025-09-17', FALSE)")
conn2.connection.commit()

cur2.close()
conn2.connection.close()
