from abc import ABC, abstractmethod

class DatabasePort(ABC):

    @abstractmethod
    def guardar_dosis(self, paciente: str, vacuna: str, lote: str):
        pass
    
    @abstractmethod
    def listar_dosis(self):
        pass