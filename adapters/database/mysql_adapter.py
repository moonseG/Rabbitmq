import mysql.connector

class MySQLAdapter:
    def __init__(self):
        # Conecta a la base de datos al crear el objeto
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="12345",
            database="vacunacion"
        )
        self.cursor = self.conn.cursor(dictionary=True)  # <-- cursor listo para fetch

    def guardar_dosis(self, paciente, vacuna, lote):
        query = "INSERT INTO registro_vacunacion (paciente, vacuna, lote) VALUES (%s, %s, %s)"
        self.cursor.execute(query, (paciente, vacuna, lote))
        self.conn.commit()
        return True

    def listar_dosis(self):
        query = "SELECT * FROM registro_vacunacion"
        self.cursor.execute(query)
        resultados = self.cursor.fetchall()
        print("Registros en DB:", resultados)  # <- para verificar
        return resultados