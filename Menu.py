import tkinter as tk
from tkinter import messagebox #Para mostrar mensaje de error 
import ProyectoED1
import Grafica


def interfaz():
    #Creamos la ventana
    ventana = tk.Tk()
    ventana.title = ("Calculadora del metodo de euler")
    ventana.geometry("350x250")

    #Asignamos un marco para la organizacion
    frame = tk.Frame(ventana, padx = 10, pady = 10)
    frame.pack(expand = True)

    #Ahora los campos de entrada
    #Etiqueta y campo para la funcion
    tk.Label(frame, text = "Funcion dy/dx =").grid(row=0, column=0,sticky="w",pady=2)
    entry_funcion = tk.Entry(frame, width=30)
    entry_funcion.grid(row = 0, column = 1, pady = 2)

    #Etiqueta y campo para x_0
    tk.Label(frame, text = "Punto inicial x0:").grid(row = 1, column = 0, sticky = "w", pady = 2)
    entry_x0 = tk.Entry(frame, width = 30)
    entry_x0.grid(row = 1, column = 1, pady = 2)

    
    #Etiqueta para campo y0
    tk.Label(frame, text = "Punto inicial y0:").grid(row = 2, column =0, sticky = "w", pady = 2)
    entry_y0 = tk.Entry(frame, width = 30)
    entry_y0.grid(row =2, column =1)

    #Etiqueta y campo para xf (x final)
    tk.Label(frame, text = "Punto final:").grid(row = 3, column =0, sticky = "w", pady = 2)
    entry_xf= tk.Entry(frame, width=30)
    entry_xf.grid(row = 3, column = 1, pady = 2)
    
    #Etiqueta para el paso h
    tk.Label(frame, text ="Tamanio del paso (h):").grid(row = 4, column = 0, sticky = "w", pady = 2)
    entry_h = tk.Entry(frame, width = 30)
    entry_h.grid(row = 4, column = 1, pady = 2)
    
    def PresionarBoton():
        try:
            funcion_str = entry_funcion.get()
            x0 = float(entry_x0.get())
            y0 = float(entry_y0.get())
            xf = float(entry_xf.get())
            h = float(entry_h.get())

            #Mandar llamar a la funcion del calculo
            x_vals,y_vals = ProyectoED1.calcularfuncion(funcion_str, x0,y0,xf,h)

            #Mandar llamar a la visualizacion para que muestre los resultados
            Grafica.tabulacion(x_vals, y_vals)
            Grafica.graficar(x_vals,y_vals,funcion_str)
            #Pendiente de escirbir

        except Exception as e:
            messagebox.showerror("Error")

    #Boton para calcular la funcion
    boton_calcular = tk.Button(frame , text ="Calcular y mostrar", command = PresionarBoton)
    boton_calcular.grid(row = 5, column =0, columnspan = 2,pady=15)

    ventana.mainloop()

#Inicializacion del programa
if __name__ == "__main__":
    interfaz()

