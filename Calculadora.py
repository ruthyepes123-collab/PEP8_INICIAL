def sumar(a, b):
    return a + b


def restar(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    return a / b


def main():
    print("Calculadora")
    print("1→ Sumar")
    print("2→ Restar")
    print("3→ Multiplicar")
    print("4→ Dividir")
    print("0→ Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "0":
        print("¡Hasta luego!")
        return

    num1 = float(input("Primer número: "))
    num2 = float(input("Segundo número: "))

    if opcion == "1":
        print(sumar(num1, num2))
    elif opcion == "2":
        print(restar(num1, num2))
    elif opcion == "3":
        print(multiplicar(num1, num2))
    elif opcion == "4":
        if num2 != 0:
            print(dividir(num1, num2))
        else:
            print("Error: división entre cero")
    else:
        print("Opción inválida")


if __name__ == "__main__":
    main()
