from typing import List

from clase_cita import Cita
from clase_consultorio import Consultorio
from clase_tipoatencion import TipoAtencion
from clase_tipocliente import TipoCliente
from utilidades import input_no_vacio, fmt


def leer_cita_interactiva() -> Cita:
    print("\n=== Nueva cita ===")
    cedula = input_no_vacio("Cédula: ")
    nombre = input_no_vacio("Nombre: ")
    print("Tipo de cliente:", TipoCliente.opciones())
    tc = None
    while tc is None:
        try:
            tc = TipoCliente.from_menu(input("Opción: ").strip())
        except Exception as e:
            print(e)

    print("Tipo de atención:", TipoAtencion.opciones())
    ta = None
    while ta is None:
        try:
            ta = TipoAtencion.from_menu(input("Opción: ").strip())
        except Exception as e:
            print(e)

    cantidad = 1
    if ta in (TipoAtencion.CALZAS, TipoAtencion.EXTRACCION):
        while True:
            try:
                cantidad = int(input("Cantidad (mayor que 0): ").strip())
                if cantidad <= 0:
                    raise ValueError
                break
            except Exception:
                print("Ingrese un entero > 0.")

    return Cita(cedula=cedula, nombre=nombre, tipo_cliente=tc, atencion=ta, cantidad=cantidad)


def imprimir_tabla(citas: List[Cita]) -> None:
    if not citas:
        print("No hay citas registradas.")
        return
    header = f"{'Cédula':<12} | {'Nombre':<18} | {'Cliente':<10} | {'Atención':<11} | {'Cant.':^8} | {'Valor cita':>10} | {'Vlr. unit':>10} | {'Vlr. aten':>10} | {'Total':>11}"
    print(header)
    print("-" * len(header))
    for c in citas:
        print(c.to_row())


def mostrar_kpis(cons: Consultorio) -> None:
    print("\n== Indicadores ==")
    print("Total clientes        :", cons.total_clientes())
    print("Ingresos totales      :", fmt(cons.ingresos_totales()))
    print("Clientes con extracción:", cons.num_clientes_extraccion())


def menu():
    cons = Consultorio()

    # 1) Lectura inicial de datos por entrada
    print("=== Registro inicial de citas ===")
    while True:
        try:
            n = int(input("¿Cuántas citas desea ingresar? ").strip())
            if n < 0: raise ValueError
            break
        except Exception:
            print("Ingrese un entero válido (>= 0).")

    for _ in range(n):
        try:
            cons.agregar_cita(leer_cita_interactiva())
        except Exception as e:
            print("Error al registrar la cita:", e)

    # 2) Menú interactivo (sin generar reportes a disco)
    while True:
        print("\n=== MENÚ ===")
        print("1) Listar todas las citas")
        print("2) Mostrar indicadores (KPIs)")
        print("3) Ver lista ordenada por valor de atención (desc)")
        print("4) Buscar un cliente por cédula (sobre la lista ordenada)")
        print("5) Agregar una nueva cita")
        print("0) Salir")
        op = input("Opción: ").strip()

        if op == "1":
            imprimir_tabla(cons.listar_citas())
        elif op == "2":
            mostrar_kpis(cons)
        elif op == "3":
            ordenada = cons.ordenar_por_valor_atencion_desc()
            imprimir_tabla(ordenada)
        elif op == "4":
            ordenada = cons.ordenar_por_valor_atencion_desc()
            ced = input_no_vacio("Cédula a buscar: ")
            res = cons.buscar_por_cedula(ced, en_lista_ordenada=ordenada)
            if res:
                imprimir_tabla([res])
            else:
                print("No se encontró la cédula", ced)
        elif op == "5":
            try:
                cons.agregar_cita(leer_cita_interactiva())
                print("Cita agregada correctamente.")
            except Exception as e:
                print("Error:", e)
        elif op == "0":
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    menu()
