#Proyecto de ecuaciones diferenciales 1 Departamental. Metodo de Euler

import numpy as np #Importamos una libreria para poder realizar calculos matematicos 
import matplotlib.pyplot as plt # Importamos una libereria para la graficacion de tablas 

#Definimos la funcion de la ecuacion diferencial, la predimos mediante la terminal
print("Introduce la eucacion diferencial")
print("Puedes usar 'x', 'y' o agregar una funcion de la libreria de numpy")

funcion = input()

#Funcion que evalua la entrada del usuario de manera correcta
def f(x,y):
    try:
        entorno_seguro = {
            'x' : x,
            'y' : y,
            'np' : np
        }

        return eval(funcion, {}, entorno_seguro)
    except (SyntaxError, NameError, TypeError) as e:

        print(" Error en al formula introducida")
        print("Intente de nuevo")

        exit()

#Valores iniciales del problema
x0 = 1 #Primer valor de x
y0 = -3 #Primer valor de y
xf  = 2 #Ultimo valor de x
h = 0.1 #Tamanio del paso que habra entre una x a otra x

n = (xf - x0)/h #El numero de iteraciones que habra en la aproximacion de pasos\
x = np.linspace(x0, xf, int(n+1)) #Creamos un arreglo de x que contendra los valores de x desde x0 hasta xf, de forma que la distancia entre estos sera la misma

yf = [] #Establecemos un arreglo para y final, de forma en que esta este vacia para ocupar menos espacio al inicio 
yf.append(y0) #Agregamos el primer valor al arreglo de y final, pero primero agregamos el valor inicial y0

fi = [] #Establecemos un arreglo para las funciones, de forma que este vacia para ocupar menos espacio al inicio
fi.append(f(x0, y0)) #Agregamos los valores de la derivada que definimos en un inicio

#Establecemos un ciclo para determinar la derivada de cada uno de los puntos establecidos, ademas de los valores de y final
for i in range (int(n)):
    fi.append(f(x[i],yf[i]))
    yf.append(y0 + fi[i]*h)     #Establecemos la formula de euler para que la y final se vaya llenando
    y0 = yf[i+1]                #Establecemos que la y inicial se vaya realizando

#Graficacion
plt.plot(x, yf, 'r') #Se realiza la grafica
plt.show() #Se muestra la grafica

#Tabla de valores
print("---Tabla de valores---") #Encabezado de la tabla
print("| {:^7} | {:^15} |".format("x","y (Estimada)"))
print("-"*29)

for i in range(len(x)):
    print("| {:^7.1f} | {:^15.4f} |".format(x[i],yf[i]))
    



