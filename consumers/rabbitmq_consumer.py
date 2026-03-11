# consumer.py
import asyncio
import aio_pika
import json
from adapters.database.mysql_adapter import MySQLAdapter

QUEUE = "vacuna"
RABBIT_URL = "amqp://guest:guest@localhost:5678/"

db = MySQLAdapter()

async def callback(message: aio_pika.IncomingMessage):
    async with message.process():
        msg = json.loads(message.body)
        print("Mensaje recibido:", msg)
        db.guardar_dosis(msg["nombre"], msg["vacuna"], msg["lote"])

async def main():
    connection = await aio_pika.connect_robust(RABBIT_URL)
    async with connection:
        channel = await connection.channel()
        queue = await channel.declare_queue(QUEUE, durable=True)
        await queue.consume(callback)
        print("Esperando mensajes...")
        await asyncio.Future()  # Mantener corriendo

asyncio.run(main())