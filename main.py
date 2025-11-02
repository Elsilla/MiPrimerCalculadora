from operaciones import *
from formato import formatear
from menu import menu
from interfaz import mostrar_resultado

def calculadora():
    while True:
        menu()
        try:
            opcion = int(input("Ingrese una opcion: "))
        except ValueError:
            print("Error, ingrese una opcion valida")
            continue
        match opcion:
            case 1 | 2 | 3 | 4 | 5 | 6:
                
                try:
                    numero1 = float(input("Ingrese un número: "))
                    numero2 = float(input("Ingrese otro número: "))
                except ValueError:
                    print("Ingrese un número válido")
                    continue

                match opcion:
                    case 1:
                        resultado = sumar(numero1, numero2)
                    case 2:
                        resultado = restar(numero1, numero2)
                    case 3:
                        resultado = multiplicar(numero1, numero2)
                    case 4:
                        resultado = dividir(numero1, numero2)
                    case 5:
                        resultado = potencia(numero1, numero2)
                    case 6:
                        resultado = modulo(numero1, numero2)

                print("Resultado:", formatear(resultado))

            case 7:
             try:
                numero = float(input("Ingrese un número: "))
                resultado = raiz_cuadrada(numero)
                mostrar_resultado(resultado)
             except ValueError:
               print("Ingrese un número válido")
               continue

            case 8:
                try:
                    numero1 = int(input("Ingrese un número entero: "))
                    resultado = factorial(numero1)
                    print("Resultado:", formatear(resultado))
                except ValueError:
                    print("Ingrese un número entero válido")
                    continue

            case 9:
                print("Saliendo...")
                break

            case _:
                print("Opción inválida. Por favor, ingrese un número entre 1 y 9.")
          

if __name__ == "__main__":
    calculadora()