import psycopg2

conn = None
cur = None
try:
    # Conexión a la base de datos
    conn = psycopg2.connect(
        user="nueva_61o2_user",
        password="NXux3xCUMG2a25MCM81QlipZR1lxiq3J",
        database="nueva_61o2",
        host="dpg-d4i87humcj7s73ceu890-a.oregon-postgres.render.com",
        port=5432
    )
    cur = conn.cursor()

    # Sentencia SQL para crear la tabla "modulos"
    sql = """
    CREATE TABLE IF NOT EXISTS administracion (
        ingresos INT,
        gastos_fijos INT,
        gastos_variables INT,
        ganancia INT
    );
    """

    # Ejecutar SQL
    cur.execute(sql)
    conn.commit()
    print("Tabla 'administracion' creada correctamente.")

except psycopg2.Error as e:
    print("Error al crear la tabla:", e)

finally:
    if cur:
        cur.close()
    if conn:
        conn.close()