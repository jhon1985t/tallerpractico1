from enum import Enum


class TipoAtencion(str, Enum):
    LIMPIEZA = "Limpieza"
    CALZAS = "Calzas"
    EXTRACCION = "Extracción"
    DIAGNOSTICO = "Diagnóstico"

    @staticmethod
    def opciones() -> str:
        return "1) Limpieza  2) Calzas  3) Extracción  4) Diagnóstico"

    @staticmethod
    def from_menu(op: str) -> "TipoAtencion":
        mapping = {"1": TipoAtencion.LIMPIEZA, "2": TipoAtencion.CALZAS,
                   "3": TipoAtencion.EXTRACCION, "4": TipoAtencion.DIAGNOSTICO}
        if op not in mapping:
            raise ValueError("Opción inválida para Tipo de Atención.")
        return mapping[op]
