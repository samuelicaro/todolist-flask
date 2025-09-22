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