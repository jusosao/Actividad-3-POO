import tkinter as tk
import statistics


class Calcular_notas:
    def __init__(self, notas):
        self.notas = notas

    def calcular_promedio(self):
        self.promedio = sum(self.notas) / len(self.notas)
        return self.promedio

    def calcular_desviacion_estandar(self):
        self.desviacion = statistics.stdev(self.notas)
        return self.desviacion
    
    def calcular_mayor_nota(self):
        self.nota_mayor = max(self.notas)
        return self.nota_mayor
    
    def calcular_menor_nota(self):
        self.nota_menor = min(self.notas)
        return self.nota_menor
    
    




class Ventana:
    def __init__(self):
        self.notas = []
   
        self.ventana = tk.Tk()
        self.ventana.title("Ejercicio_8.2")
        self.ventana.geometry("500x400")
        self.ventana.columnconfigure(0, weight=1)


        self.titulo = tk.Label(self.ventana, text="Notas de Estudiante", font=("Arial", 12, "bold"))
        self.titulo.grid(row=0, column=0, columnspan=2, pady=15)

        self.texto = tk.Label(self.ventana, text="Ingresa la nota:", font=("Arial", 11))
        self.texto.grid(row=1, column=0, pady=10)

        self.entrada = tk.Entry(self.ventana, width=20, font=("Arial", 11))
        self.entrada.grid(row=2, column=0, pady=10)

        self.boton = tk.Button(self.ventana, text="Guardar Nota", command=self.guardar_nota, bg="#2196F3", fg="white")
        self.boton.grid(row=3, column=0, pady=15)

        self.mostrar_promedio = tk.Label(self.ventana, text="")
        self.mostrar_promedio.grid(row=4, column=0, pady=10)

        self.mostrar_desviacion = tk.Label(self.ventana, text="")
        self.mostrar_desviacion.grid(row=5, column=0, pady=10)

        self.mostrar_mayor = tk.Label(self.ventana, text="")
        self.mostrar_mayor.grid(row=6, column=0, pady=10)

        self.mostrar_menor = tk.Label(self.ventana, text="")
        self.mostrar_menor.grid(row=7, column=0, pady=10)


        self.ventana.mainloop()

    def guardar_nota(self):
            
        nota = float(self.entrada.get())
        self.notas.append(nota)

        self.entrada.delete(0, tk.END)

        if len(self.notas) == 5:

            self.texto.config(text="Notas guardadas")
            self.entrada.config(state="disabled")
            self.boton.config(state="disabled")

            self.calculos = Calcular_notas(self.notas)    
            self.mostrar()

    def mostrar(self):
        self.mostrar_promedio.config(text=f"El promedio es: {self.calculos.calcular_promedio():.2f}")
        self.mostrar_desviacion.config(text=f"La desviacion estandar es: {self.calculos.calcular_desviacion_estandar():.2f}")
        self.mostrar_mayor.config(text=f"La nota mayor es: {self.calculos.calcular_mayor_nota()}")
        self.mostrar_menor.config(text=f"La notar menor es: {self.calculos.calcular_menor_nota()}")

app = Ventana()




