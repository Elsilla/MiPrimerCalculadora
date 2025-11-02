import math

# ---- Operaciones Aritmeticas --- 

def sumar(a, b):
	return a + b

def restar(a, b):
	return a - b

def multiplicar(a, b):
	return a * b

def dividir(a, b):
	if b == 0:
		return print("Error: division por 0")
	return a / b

# --- Operaciones Algebraicas ---

def potencia(a, b):
	return a ** b

def modulo(a, b):
	return a % b

# --- Operaciones con Raices ---

def raiz_cuadrada(a):
	if a < 0:
		return "Error: raíz negativa"
	return math.sqrt(a)

def raiz_n_esima(a, n):
    if n == 0: return "Error: raíz de orden cero no válida"
    if a < 0 and n % 2 == 0: return "Error: raíz par de número negativo"
    return a ** (1/n)

# --- Operaciones Especiales ---

def	factorial(n):
	if n <= 0:
		return print("Error: solo numeros enteros")
	return math.factorial(n)
