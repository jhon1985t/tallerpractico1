from typing import List


def fmt(x: int) -> str:
    return f"${x:,.0f}".replace(",", ".")


def input_no_vacio(msg: str) -> str:
    s = input(msg).strip()
    while not s:
        print("No puede estar vacío.")
        s = input(msg).strip()
    return s
