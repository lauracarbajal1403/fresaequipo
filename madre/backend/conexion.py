import psycopg2

class conexion:
    def __init__(self):
        self.user="nueva_61o2_user"
        self.password = "NXux3xCUMG2a25MCM81QlipZR1lxiq3J"
        self.database = "nueva_61o2"
        self.host ="dpg-d4i87humcj7s73ceu890-a.oregon-postgres.render.com"
        self.port = "5432"
    def open(self):
        self.conn = psycopg2.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.database,
            port=self.port
        )
        return self.conn
    def close(self):
        self.conn.close()