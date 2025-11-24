import psycopg2

conn = None
cur = None
try:
    conn = psycopg2.connect(
        user="nueva_61o2_user",
        password="NXux3xCUMG2a25MCM81QlipZR1lxiq3J",
        database="nueva_61o2",
        host="dpg-d4i87humcj7s73ceu890-a.oregon-postgres.render.com",
        port=5432
    )
    cur = conn.cursor()

    sql = """
    CREATE TABLE IF NOT EXISTS profesores (
        id SERIAL PRIMARY KEY,
        nombre VARCHAR(100) NOT NULL,
        perfil VARCHAR(100) NOT NULL,
        horario VARCHAR(100) NOT NULL,
        contrasenia VARCHAR(12) NOT NULL,
        contacto VARCHAR(12) NOT NULL
    );
    ALTER SEQUENCE profesores_id_seq RESTART WITH 25640;
    """

    cur.execute(sql)
    conn.commit()
    print("Tabla 'profesores' creada correctamente.")

except psycopg2.Error as e:
    print("Error:", e)

finally:
    if cur: cur.close()
    if conn: conn.close()
