import pika

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost'))
channel = connection.channel()

channel.queue_declare(queue='lidts')
mensaje = "Hola, soy unach de LIDTS 6M RabbitQMQ"
channel.basic_publish(exchange='', routing_key='lidts', body=mensaje)
print(f" [x] Sent '{mensaje}'")
connection.close()