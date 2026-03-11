from abc import ABC, abstractmethod

class MessagePort(ABC):

    @abstractmethod
    async def enviar(self, mensaje: dict):
        pass