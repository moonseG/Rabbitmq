#!/usr/bin/env python
import pika
import json
import mysql.connector

def guardar_usuario(nombre, password):

    conexion = mysql.connector.connect(
        host="localhost",
        user="appuser",
        password="12345",
        database="registro_db"
    )
    cursor = conexion.cursor()

    cursor.execute(
        "INSERT INTO usuarios (nombre, password) VALUES (%s, %s)",
        (nombre, password)
    )

    conexion.commit()
    cursor.close()
    conexion.close()

def listar_usuarios():
    conexion = mysql.connector.connect(
        host="localhost",
        user="appuser",
        password="12345",
        database="registro_db"
    )
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall() #lista de tuplas
    cursor.close()
    conexion.close()
    return usuarios

def eliminar_usuario(nombre):
    conexion = mysql.connector.connect(
        host="localhost",
        user="appuser",
        password="12345",
        database="registro_db"
    )
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM usuarios WHERE nombre = %s", (nombre,))
    conexion.commit()
    cursor.close()
    conexion.close()

def editar_usuario(nombre, nuevo_password):
    conexion = mysql.connector.connect(
        host="localhost",
        user="appuser",
        password="12345",
        database="registro_db"
    )
    cursor = conexion.cursor()
    cursor.execute("UPDATE usuarios SET password = %s WHERE nombre = %s", (nuevo_password, nombre))
    conexion.commit()
    cursor.close()
    conexion.close()

def main():
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host='localhost', port=5678)
    )
    channel = connection.channel()

    channel.queue_declare(queue='unachlidts')

    def callback(ch, method, properties, body):
        mensaje = body.decode('utf-8')
        datos = json.loads(mensaje)

        accion = datos.get("accion")
        print("Mensaje recibido: ", datos)
        print("Acción: ", accion)
        if accion == "guardar":
            nombre = datos["nombre"]
            password = datos["password"]
            guardar_usuario(nombre, password)
            print(f" [x] Usuario guardado en MySQL: {nombre}")

        elif accion == "listar":
            usuarios = listar_usuarios()
            print('Usuarios registrados: ', usuarios)

        elif accion == "eliminar":
            nombre = datos["nombre"]
            eliminar_usuario(nombre)
            print(f" [x] Usuario eliminado de MySQL: {nombre}")
        
        elif accion == "editar":
            nombre = datos["nombre"]
            nuevo_password = datos["nuevo_password"]
            editar_usuario(nombre, nuevo_password)
            print(f" [x] Usuario editado en MySQL: {nombre}")

    channel.basic_consume(
        queue='unachlidts',
        on_message_callback=callback,
        auto_ack=True
    )

    print(' [*] Esperando registros...')
    channel.start_consuming()


if __name__ == '__main__':
    main()