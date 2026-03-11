from fastapi import APIRouter
from domain.dosis import Dosis
from application.dosis_service import DosisService
from adapters.messaging.rabbitmq_adapter import RabbitMQAdapter
from adapters.database.mysql_adapter import MySQLAdapter

router = APIRouter()

rabbit_adapter = RabbitMQAdapter()
db_adapter = MySQLAdapter()  # <-- adaptador de MySQL
service = DosisService(rabbit_adapter, db_adapter)  # <-- se pasa al constructor

@router.post("/registro_dosis")
async def registrar(dosis: Dosis):
    await service.registrar_dosis(dosis.paciente, dosis.vacuna, dosis.lote)
    return {"mensaje": "Dosis enviada a la cola"}

@router.get("/dosis")
async def listar():
    dosis = await service.listar_dosis()
    return dosis