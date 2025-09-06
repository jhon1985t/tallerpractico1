from enum import Enum


class TipoCliente(str, Enum):
    PARTICULAR = "Particular"
    EPS = "EPS"
    PREPAGADA = "Prepagada"

    @staticmethod
    def opciones() -> str:
        return "1) Particular  2) EPS  3) Prepagada"

    @staticmethod
    def from_menu(op: str) -> "TipoCliente":
        mapping = {"1": TipoCliente.PARTICULAR, "2": TipoCliente.EPS, "3": TipoCliente.PREPAGADA}
        if op not in mapping:
            raise ValueError("Opción inválida para Tipo de Cliente.")
        return mapping[op]
