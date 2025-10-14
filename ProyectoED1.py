#Proyecto de ecuaciones diferenciales 1 Departamental. Metodo de Euler

import numpy as np #Importamos una libreria para poder realizar calculos matematicos 

#Funcion que evalua la entrada del usuario de manera correcta
def calcularfuncion(funcion_str, x0,y0,xf,h):
    def f(x,y):
        try:
            entorno_seguro = {
                'x' : x,
                'y' : y,
                'np' : np
            }

            return eval(funcion_str, {}, entorno_seguro)
        except Exception as e:

            raise ValueError("Error en la sintaxis de la formula")
        
    try:
        n = (xf - x0)/h #El numero de iteraciones que habra en la aproximacion de pasos\
        x = np.linspace(x0, xf, int(n+1)) #Creamos un arreglo de x que contendra los valores de x desde x0 hasta xf, de forma que la distancia entre estos sera la misma
        y_estimada = np.zeros(int(n +1))
        y_estimada[0] = y0
        #Establecemos un ciclo para determinar la derivada de cada uno de los puntos establecidos, ademas de los valores de y final
        for i in range (int(n)):
            y_estimada[i+1] = y_estimada[i] + h *f(x[i],y_estimada[i])             #Establecemos que la y inicial se vaya realizando
        return x,y_estimada
    except Exception as e:
        raise e




