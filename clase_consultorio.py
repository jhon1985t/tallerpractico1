from typing import Optional, List

from clase_cita import Cita
from clase_tipoatencion import TipoAtencion


class Consultorio:
    def __init__(self) -> None:
        self._citas: List[Cita] = []

    def agregar_cita(self, cita: Cita) -> None:
        self._citas.append(cita)

    def listar_citas(self) -> List[Cita]:
        return list(self._citas)

    def total_clientes(self) -> int:
        return len(self._citas)

    def ingresos_totales(self) -> int:
        return sum(c.total_a_pagar for c in self._citas)

    def num_clientes_extraccion(self) -> int:
        return sum(1 for c in self._citas if c.atencion == TipoAtencion.EXTRACCION)

    def ordenar_por_valor_atencion_desc(self) -> List[Cita]:
        return sorted(self._citas)

    def buscar_por_cedula(self, cedula: str, en_lista_ordenada: Optional[List[Cita]] = None) -> Optional[Cita]:
        lista = en_lista_ordenada if en_lista_ordenada is not None else self._citas
        for cita in lista:
            if cita.cedula == cedula:
                return cita
        return None
