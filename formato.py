from config import DECIMALS

def formatear(valor):
    if isinstance(valor, str):
        return valor
    if float(valor).is_integer():
        return int(valor)
    return round(float(valor), DECIMALS)
