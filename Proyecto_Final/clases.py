class Usuario:
    def __init__(self, conn, id_user,acceso = 0):
        self.conn = conn
        self.id_user = id_user
        self.acceso = acceso
        self.cursor = conn.cursor()

        # Objetos relacionados ya con id_user
        self.agua = Agua(conn, id_user)
        self.ejercicio = Ejercicio(conn, id_user)
        self.paso = Paso(conn, id_user)
        self.suenyo = Suenyo(conn, id_user)   

    def datos_usuario(self):
        self.cursor.execute("SELECT * FROM usuario WHERE id_user=?", (self.id_user,))
        return self.cursor.fetchone()

    def resumen_por_dia(self, fecha):
        return {
            "agua": self.agua.buscar_por_dia(fecha),
            "ejercicio": self.ejercicio.buscar_por_dia(fecha),
            "paso": self.paso.buscar_por_dia(fecha),
            "suenyo": self.suenyo.buscar_por_dia(fecha)
        }



class Agua:
    def __init__(self, conn, id_user):
        self.conn = conn
        self.cursor = conn.cursor()
        self.id_user = id_user

    def insertar(self, fecha, cantidad_litros):
        self.cursor.execute(
            "INSERT INTO agua (id_user_agua, fecha, cantidad_litros) VALUES (?, ?, ?)",
            (self.id_user, fecha, cantidad_litros)
        )
        self.conn.commit()

    def buscar_por_dia(self, fecha):
        self.cursor.execute(
            "SELECT * FROM agua WHERE id_user_agua=? AND fecha=?",
            (self.id_user, fecha)
        )
        return self.cursor.fetchall()
    
    def modifica_por_dia(self, fecha, cantidad_litros):
        self.cursor.execute(
            "UPDATE agua SET cantidad_litros =?  WHERE id_user_agua=? AND fecha=?",
             (cantidad_litros, self.id_user, fecha)
        )
        self.conn.commit()       


class Ejercicio:
    def __init__(self, conn, id_user):
        self.conn = conn
        self.cursor = conn.cursor()
        self.id_user = id_user

    def insertar(self, fecha, id_actividad, duracion, id_intensidad):
        self.cursor.execute(
            """INSERT INTO ejercicio 
               (id_user_ejer, fecha, id_actividad, duracion_minutos, id_intensidad) 
               VALUES (?, ?, ?, ?, ?)""",
            (self.id_user, fecha, id_actividad, duracion, id_intensidad)
        )
        self.conn.commit()

    def buscar_por_dia(self, fecha):
        self.cursor.execute(
            "SELECT * FROM ejercicio WHERE id_user_ejer=? AND fecha=?",
            (self.id_user, fecha)
        )
        return self.cursor.fetchall()
    
    def buscar_por_dia(self, fecha):
        self.cursor.execute("""
            SELECT e.id,
                   e.id_user_ejer,
                   e.fecha,
                   e.duracion_minutos,
                   e.id_actividad,
                   a.actividad,
                   e.id_intensidad,
                   i.intensidad
              FROM ejercicio e, actividad a, intensidad i
             WHERE e.id_actividad = a.id_actividad
               AND e.id_intensidad = i.id_intensidad
               AND e.id_user_ejer = ?
               AND e.fecha = ?;
        """, 
        (self.id_user, fecha))
        return self.cursor.fetchall()
    
    def modifica_por_dia(self, fecha, id_actividad, duracion, id_intensidad):
        self.cursor.execute(
            """UPDATE ejercicio 
               SET id_actividad=?, duracion_minutos=?, id_intensidad=? 
               WHERE id_user_ejer=? AND fecha=?""",
             (id_actividad, duracion, id_intensidad, self.id_user, fecha)
        )
        self.conn.commit()

class Paso:
    def __init__(self, conn, id_user):
        self.conn = conn
        self.cursor = conn.cursor()
        self.id_user = id_user

    def insertar(self, fecha, pasos, distancia):
        self.cursor.execute(
            "INSERT INTO paso (id_user_paso, fecha, pasos, distancia) VALUES (?, ?, ?, ?)",
            (self.id_user, fecha, pasos, distancia)
        )
        self.conn.commit()

    def buscar_por_dia(self, fecha):
        self.cursor.execute(
            "SELECT * FROM paso WHERE id_user_paso=? AND fecha=?",
            (self.id_user, fecha)
        )
        return self.cursor.fetchall()
    

    def modifica_por_dia(self, fecha, pasos, distancia):
        self.cursor.execute(
            "UPDATE paso SET pasos =? , distancia =? WHERE id_user_paso=? AND fecha=?",
             (pasos, distancia, self.id_user, fecha)
        )
        self.conn.commit()   
        
class Suenyo:
    def __init__(self, conn, id_user):
        self.conn = conn
        self.cursor = conn.cursor()
        self.id_user = id_user

    def insertar(self, fecha, horas, id_calidad):
        self.cursor.execute(
            "INSERT INTO suenyo (id_user_suenyo, fecha, horas, id_calidad) VALUES (?, ?, ?, ?)",
            (self.id_user, fecha, horas, id_calidad)
        )
        self.conn.commit()

    def buscar_por_dia(self, fecha):
        self.cursor.execute("""
            SELECT  s.id,
                    s.id_user_suenyo,
                    s.fecha,
                    s.horas,
                    s.id_calidad,
                    c.calidad
               FROM suenyo s, calidad c
              WHERE s.id_calidad = c.id_calidad
                AND s.id_user_suenyo = ?
                AND s.fecha = ?;
                """,
            (self.id_user, fecha)
        )
        return self.cursor.fetchall()

    def modifica_por_dia(self, fecha, horas, id_calidad):
        self.cursor.execute(
            "UPDATE suenyo SET horas=?, id_calidad=? WHERE id_user_suenyo=? AND fecha=?",
            (horas, id_calidad, self.id_user, fecha)
        )
        self.conn.commit()
  

