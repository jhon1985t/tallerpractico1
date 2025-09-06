from dataclasses import dataclass
from typing import Dict

from clase_tipoatencion import TipoAtencion
from clase_tipocliente import TipoCliente


@dataclass(frozen=True)
class Tarifa:
    valor_cita: int
    valor_atencion: Dict[TipoAtencion, int]


TARIFAS: Dict[TipoCliente, Tarifa] = {
    TipoCliente.PARTICULAR: Tarifa(
        valor_cita=80000,
        valor_atencion={
            TipoAtencion.LIMPIEZA: 60000,
            TipoAtencion.CALZAS: 80000,
            TipoAtencion.EXTRACCION: 100000,
            TipoAtencion.DIAGNOSTICO: 50000,
        },
    ),
    TipoCliente.EPS: Tarifa(
        valor_cita=5000,
        valor_atencion={
            TipoAtencion.LIMPIEZA: 0,
            TipoAtencion.CALZAS: 40000,
            TipoAtencion.EXTRACCION: 40000,
            TipoAtencion.DIAGNOSTICO: 0,
        },
    ),
    TipoCliente.PREPAGADA: Tarifa(
        valor_cita=30000,
        valor_atencion={
            TipoAtencion.LIMPIEZA: 0,
            TipoAtencion.CALZAS: 10000,
            TipoAtencion.EXTRACCION: 10000,
            TipoAtencion.DIAGNOSTICO: 0,
        },
    ),
}
