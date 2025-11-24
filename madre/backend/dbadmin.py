
# ---------------------------
#  READ (TODOS LOS REGISTROS)
# ---------------------------

def ver_registros():
    try:
        conn = get_connection()
        cur = conn.cursor()

        sql = "SELECT * FROM administracion;"
        cur.execute(sql)

        filas = cur.fetchall()
        for fila in filas:
            print(fila)

    except psycopg2.Error as e:
        print("Error al leer registros:", e)
    finally:
        cur.close()
        conn.close()

# ---------------------------
#  READ (POR ID)
# ---------------------------

def ver_registro_por_id(id_registro):
    try:
        conn = get_connection()
        cur = conn.cursor()

        sql = "SELECT * FROM administracion WHERE id = %s;"
        cur.execute(sql, (id_registro,))

        fila = cur.fetchone()
        if fila:
            print(fila)
        else:
            print("No existe un registro con ese ID.")

    except psycopg2.Error as e:
        print("Error al consultar registro:", e)
    finally:
        cur.close()
        conn.close()

# ---------------------------
#  UPDATE
# ---------------------------

def actualizar_registro(id_registro, ingresos, gastos_fijos, gastos_variables):
    try:
        conn = get_connection()
        cur = conn.cursor()

        sql = """
        UPDATE administracion
        SET ingresos = %s,
            gastos_fijos = %s,
            gastos_variables = %s
        WHERE id = %s
        RETURNING ganancia;
        """

        cur.execute(sql, (ingresos, gastos_fijos, gastos_variables, id_registro))
        conn.commit()

        resultado = cur.fetchone()
        if resultado:
            print(f"Registro actualizado. Nueva ganancia: {resultado[0]}")
        else:
            print("No existe un registro con ese ID.")

    except psycopg2.Error as e:
        print("Error al actualizar registro:", e)
    finally:
        cur.close()
        conn.close()

# ---------------------------
#  DELETE
# ---------------------------

def eliminar_registro(id_registro):
    try:
        conn = get_connection()
        cur = conn.cursor()

        sql = "DELETE FROM administracion WHERE id = %s RETURNING id;"
        cur.execute(sql, (id_registro,))
        conn.commit()

        if cur.fetchone():
            print("Registro eliminado correctamente.")
        else:
            print("No existe un registro con ese ID.")

    except psycopg2.Error as e:
        print("Error al eliminar registro:", e)
    finally:
        cur.close()
        conn.close()
