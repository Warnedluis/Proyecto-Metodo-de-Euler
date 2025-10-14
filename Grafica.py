#Importamos la libreria para la visualizacion 
import matplotlib.pyplot as plt

def graficar(x, y_estimada, funcion_str):

    plt.figure(figsize=(10, 6))
    plt.plot(x, y_estimada, 'r-o', label=f'dy/dx = {funcion_str}')
    plt.title('Solución por Método de Euler')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.grid(True)
    plt.legend()
    plt.show()
def tabulacion(x, y_estimada):
    print("Tabla de valores")
    print("| {:^7} | {:^15} |".format("x", "y (Estimada)"))
    print("-" * 29)
    for i in range(len(x)):
        print("| {:^7.1f} | {:^15.4f} |".format(x[i], y_estimada[i]))