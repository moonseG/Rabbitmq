import aio_pika
import json
from ports.message_port import MessagePort

RABBIT_URL = "amqp://guest:guest@localhost:5678/"
QUEUE = "vacuna"

class RabbitMQAdapter(MessagePort):

    async def enviar(self, mensaje: dict):

        connection = await aio_pika.connect_robust(RABBIT_URL)

        async with connection:
            channel = await connection.channel()

            await channel.declare_queue(QUEUE, durable=True)

            print("Enviando mensaje:", mensaje)

            await channel.default_exchange.publish(
                aio_pika.Message(
                    body=json.dumps(mensaje).encode(),
                    delivery_mode=aio_pika.DeliveryMode.PERSISTENT
                ),
                routing_key=QUEUE
            )