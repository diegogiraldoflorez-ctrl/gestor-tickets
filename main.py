from database import crear_base
import sqlite3


def conectar():
    return sqlite3.connect("tickets.db")


def agregar_ticket(titulo):
    con = conectar()
    con.execute("INSERT INTO tickets (titulo) VALUES (?)", (titulo,))
    con.commit()
    con.close()
    print("Ticket agregado.")


def listar_tickets():
    con = conectar()
    filas = con.execute("SELECT id, titulo, estado, creado FROM tickets").fetchall()
    con.close()
    if not filas:
        print("No hay tickets.")
    for id_, titulo, estado, creado in filas:
        print(f"[{id_}] {titulo} | {estado} | {creado}")


def menu():
    crear_base()
    while True:
        print("\n1. Agregar ticket")
        print("2. Ver tickets")
        print("0. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            titulo = input("Describe el problema: ")
            agregar_ticket(titulo)
        elif opcion == "2":
            listar_tickets()
        elif opcion == "0":
            print("Hasta luego.")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    menu()