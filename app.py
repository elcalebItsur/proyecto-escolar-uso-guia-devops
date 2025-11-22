import argparse
from calculator import add, sub, mul, div

def main():
    parser = argparse.ArgumentParser(description="Calculadora simple desde línea de comandos")
    parser.add_argument("op", choices=["add","sub","mul","div"], help="operación")
    parser.add_argument("a", type=float, help="operando A")
    parser.add_argument("b", type=float, help="operando B")
    args = parser.parse_args()

    ops = {
        "add": add,
        "sub": sub,
        "mul": mul,
        "div": div,
    }

    result = ops[args.op](args.a, args.b)
    print(result)

if __name__ == "__main__":
    main()
