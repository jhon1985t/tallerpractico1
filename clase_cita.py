from dataclasses import dataclass, field
from functools import total_ordering

from clase_tarifa import TARIFAS
from clase_tipoatencion import TipoAtencion
from clase_tipocliente import TipoCliente
from utilidades import fmt


@total_ordering
@dataclass
class Cita:
    cedula: str
    nombre: str
    tipo_cliente: TipoCliente
    atencion: TipoAtencion
    cantidad: int = field(default=1)

    def __post_init__(self):
        if self.atencion in (TipoAtencion.LIMPIEZA, TipoAtencion.DIAGNOSTICO):
            object.__setattr__(self, "cantidad", 1)
        else:
            if self.cantidad <= 0:
                raise ValueError("La cantidad para Calzas/Extracción debe ser mayor que cero.")

    @property
    def valor_cita(self) -> int:
        return TARIFAS[self.tipo_cliente].valor_cita

    @property
    def valor_unitario_atencion(self) -> int:
        return TARIFAS[self.tipo_cliente].valor_atencion[self.atencion]

    @property
    def valor_atencion_total(self) -> int:
        return self.valor_unitario_atencion * self.cantidad

    @property
    def total_a_pagar(self) -> int:
        return self.valor_cita + self.valor_atencion_total

    def __lt__(self, other: "Cita") -> bool:
        if not isinstance(other, Cita):
            return NotImplemented
        if self.valor_atencion_total == other.valor_atencion_total:
            return self.cedula < other.cedula
        return self.valor_atencion_total > other.valor_atencion_total

    def to_row(self) -> str:
        return f"{self.cedula:<12} | {self.nombre:<18} | {self.tipo_cliente.value:<10} | {self.atencion.value:<11} | {self.cantidad:^8} | {fmt(self.valor_cita):>10} | {fmt(self.valor_unitario_atencion):>10} | {fmt(self.valor_atencion_total):>10} | {fmt(self.total_a_pagar):>11}"
