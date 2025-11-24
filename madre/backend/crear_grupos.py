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
    CREATE TABLE IF NOT EXISTS grupos (
        id SERIAL PRIMARY KEY,
        horario VARCHAR(100) NOT NULL,
        profesor VARCHAR(100) NOT NULL,
        salon VARCHAR(50) NOT NULL
        
    );
    ALTER SEQUENCE grupos_id_seq RESTART WITH 14520;
    """

    cur.execute(sql)
    conn.commit()
    print("Tabla 'grupos' creada correctamente.")

except psycopg2.Error as e:
    print("Error:", e)

finally:
    if cur: cur.close()
    if conn: conn.close()

