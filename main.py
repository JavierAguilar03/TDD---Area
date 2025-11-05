from rectangulo import Rectangulo

if __name__ == '__main__':
    lado = float(input("Introduce el lado del rectángulo: "))
    altura = float(input("Introduce la altura del rectángulo: "))

    try:
        rectangulo = Rectangulo(lado, altura)
        area = rectangulo.calc_area()
        print(f"Área del rectángulo: {area}")
    except ValueError as e:
        print(f"Error: {e}")