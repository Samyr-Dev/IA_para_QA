import sys

def calcular_media(lista):
    if not lista:
        return 0
    return sum(lista) / len(lista)

if __name__ == "__main__":
        if len(sys.argv) > 1:
            try:
                numeros = [float(x) for x in sys.argv[1:]]
            except ValueError:
                print("Erro: passe somente números como argumentos.")
                sys.exit(1)
        else:
            numeros = [8, 7.5, 9]  # exemplo
        resultado = calcular_media(numeros)
        print("Média:", resultado)