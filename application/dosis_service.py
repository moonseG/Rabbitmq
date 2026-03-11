class DosisService:

    def __init__(self, message_port, db_adapter):
        self.message_port = message_port
        self.db_adapter = db_adapter  # <-- inicializamos el adaptador de DB

    async def registrar_dosis(self, paciente, vacuna, lote):
        mensaje = {
            "accion": "Registrar dosis",
            "nombre": paciente,
            "vacuna": vacuna,
            "lote": lote
        }
        await self.message_port.enviar(mensaje)

    async def listar_dosis(self):
        return self.db_adapter.listar_dosis()  # ahora sí funciona