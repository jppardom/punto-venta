import sqlite3

class conexion:
    db_name = "tienda.db"

    @classmethod
    def ejecutar_consultas (self, sql, parametros=()):
        with sqlite3.connect(self.db_name) as con:
            cursor = con.cursor()
            resultado = cursor.execute(sql,parametros)
            con.commit
        if sql.strip().upper().startswith("SELECT"):
            data = resultado.fetchall()
            con.close()
            return data
        else:
            con.close()
            return resultado