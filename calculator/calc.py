def add(a, b):
    # BUG introducido: por accidente reemplacé la suma por resta
    return a - b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b

if __name__ == "__main__":
    print("Calculadora simple (usa funciones desde el módulo).")
