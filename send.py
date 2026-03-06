#!/usr/bin/env python
import aio_pika
import json
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Usuario(BaseModel):
    nombre: str
    password: str

@app.post("/registro/")
async def registrar(usuario: Usuario):

    connection = await aio_pika.connect_robust("amqp://guest:guest@localhost:5678/")
    
    async with connection:
        channel = await connection.channel()

        mensaje = {
            "accion": "guardar",
            "nombre": usuario.nombre,
            "password": usuario.password
        }

        await channel.default_exchange.publish(
            aio_pika.Message(
                body=json.dumps(mensaje).encode(),
                delivery_mode=aio_pika.DeliveryMode.PERSISTENT
            ),
            routing_key="unachlidts"
        )

    return {"status": "Usuario enviado a la cola"}

@app.get("/usuarios/")
async def obtener_usuarios():

    connection = await aio_pika.connect_robust("amqp://guest:guest@localhost:5678/")
    
    async with connection:
        channel = await connection.channel()

        mensaje = {
            "accion": "listar"
        }

        await channel.default_exchange.publish(
            aio_pika.Message(
                body=json.dumps(mensaje).encode(),
                delivery_mode=aio_pika.DeliveryMode.PERSISTENT
            ),
            routing_key="unachlidts"
        )

    return {"status": "Solicitud de listado enviada"}

@app.delete("/eliminar/{nombre}")
async def eliminar_usuario(nombre: str):

    connection = await aio_pika.connect_robust("amqp://guest:guest@localhost:5678/")
    
    async with connection:
        channel = await connection.channel()

        mensaje = {
            "accion": "eliminar",
            "nombre": nombre
        }

        await channel.default_exchange.publish(
            aio_pika.Message(
                body=json.dumps(mensaje).encode(),
                delivery_mode=aio_pika.DeliveryMode.PERSISTENT
            ),
            routing_key="unachlidts"
        )
    return {"status": f"Solicitud de eliminación enviada para {nombre}"}

@app.put("/editar/{nombre}")
async def editar_usuario(nombre: str, nuevo_password: str):

    connection = await aio_pika.connect_robust("amqp://guest:guest@localhost:5678/")
    
    async with connection:
        channel = await connection.channel()

        mensaje = {
            "accion": "editar",
            "nombre": nombre,
            "nuevo_password": nuevo_password
        }

        await channel.default_exchange.publish(
            aio_pika.Message(
                body=json.dumps(mensaje).encode(),
                delivery_mode=aio_pika.DeliveryMode.PERSISTENT
            ),
            routing_key="unachlidts"
        )
    return {"status": f"Solicitud de edición enviada para {nombre}"}