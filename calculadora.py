def sumar(a, b):
    return a + b


def restar(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        raise ValueError("No se puede dividir por cero")

    return a / b


def calculadora():

    print("=== CALCULADORA ===")

    try:

        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))

        print("\nSeleccione una operación:")
        print("1 - Sumar")
        print("2 - Restar")
        print("3 - Multiplicar")
        print("4 - Dividir")

        opcion = input("Opción: ")

        if opcion == "1":
            resultado = sumar(num1, num2)

        elif opcion == "2":
            resultado = restar(num1, num2)

        elif opcion == "3":
            resultado = multiplicar(num1, num2)

        elif opcion == "4":
            resultado = dividir(num1, num2)

        else:
            print("Opción inválida")
            return

        print(f"\nResultado: {resultado}")

    except ValueError as error:
        print(f"Error: {error}")

    finally:
        print("Programa finalizado")


if __name__ == "__main__":
    calculadora()