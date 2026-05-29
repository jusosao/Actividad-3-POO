import tkinter as tk
import math

class Cilindro:
    def __init__(self, radio, altura):
        self.radio = radio
        self.altura = altura

    def calcular_volumen(self):
        return math.pi * (self.radio ** 2) * self.altura

    def calcular_superficie(self):
        return 2 * math.pi * self.radio * (self.altura + self.radio)


class Esfera:
    def __init__(self, radio):
        self.radio = radio

    def calcular_volumen(self):
        return (4/3) * math.pi * (self.radio ** 3)

    def calcular_superficie(self):
        return 4 * math.pi * (self.radio ** 2)


class Piramide:
    def __init__(self, base, altura, apotema):
        self.base = base
        self.altura = altura
        self.apotema = apotema

    def calcular_volumen(self):
        area_base = self.base ** 2
        return (area_base * self.altura) / 3

    def calcular_superficie(self):
        area_base = self.base ** 2
        perimetro_base = self.base * 4
        area_lateral = (perimetro_base * self.apotema) / 2
        return area_base + area_lateral

class Ventana:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Ejercicio_8.3")
        self.ventana.geometry("550x500")
        
        #Cilindro
        self.titulo = tk.Label(self.ventana, text="Cálculo de Figuras Geométricas", font=("Arial", 12, "bold"))
        self.titulo.pack(pady=10)

        self.texto_cilindro = tk.Label(self.ventana, text="CILINDRO", font=("Arial", 10, "bold"))
        self.texto_cilindro.pack()
        
        self.bloque_cilindro = tk.Frame(self.ventana)
        self.bloque_cilindro.pack(pady=5)
        
        tk.Label(self.bloque_cilindro, text="Radio:").grid(row=0, column=0)
        self.entrada_radio_cilindro = tk.Entry(self.bloque_cilindro, width=8)
        self.entrada_radio_cilindro.grid(row=0, column=1, padx=5)
        
        tk.Label(self.bloque_cilindro, text="Altura:").grid(row=0, column=2)
        self.entrada_altura_cilindro = tk.Entry(self.bloque_cilindro, width=8)
        self.entrada_altura_cilindro.grid(row=0, column=3, padx=5)
        
        self.boton_cilindro = tk.Button(self.bloque_cilindro, text="Calcular", command=self.calcular_cilindro)
        self.boton_cilindro.grid(row=0, column=4, padx=5)

        #Esfera
        self.texto_esfera = tk.Label(self.ventana, text="ESFERA", font=("Arial", 10, "bold"))
        self.texto_esfera.pack(pady=5)
        
        self.bloque_esfera = tk.Frame(self.ventana)
        self.bloque_esfera.pack(pady=5)
        
        tk.Label(self.bloque_esfera, text="Radio:").grid(row=0, column=0)
        self.entrada_radio_esfera = tk.Entry(self.bloque_esfera, width=8)
        self.entrada_radio_esfera.grid(row=0, column=1, padx=5)
        
        self.boton_esfera = tk.Button(self.bloque_esfera, text="Calcular", command=self.calcular_esfera)
        self.boton_esfera.grid(row=0, column=2, padx=5)

        #Piramide
        self.texto_piramide = tk.Label(self.ventana, text="PIRÁMIDE", font=("Arial", 10, "bold"))
        self.texto_piramide.pack(pady=5)
        
        self.bloque_piramide = tk.Frame(self.ventana)
        self.bloque_piramide.pack(pady=5)
        
        tk.Label(self.bloque_piramide, text="Base:").grid(row=0, column=0)
        self.entrada_base_piramide = tk.Entry(self.bloque_piramide, width=8)
        self.entrada_base_piramide.grid(row=0, column=1, padx=5)
        
        tk.Label(self.bloque_piramide, text="Altura:").grid(row=0, column=2)
        self.entrada_altura_piramide = tk.Entry(self.bloque_piramide, width=8)
        self.entrada_altura_piramide.grid(row=0, column=3, padx=5)
        
        tk.Label(self.bloque_piramide, text="Apotema:").grid(row=0, column=4)
        self.entrada_apotema_piramide = tk.Entry(self.bloque_piramide, width=8)
        self.entrada_apotema_piramide.grid(row=0, column=5, padx=5)
        
        self.boton_piramide = tk.Button(self.bloque_piramide, text="Calcular", command=self.calcular_piramide)
        self.boton_piramide.grid(row=0, column=6, padx=5)



        self.mostrar_volumen = tk.Label(self.ventana, text="", font=("Arial", 11))
        self.mostrar_volumen.pack(pady=5)
        
        self.mostrar_superficie = tk.Label(self.ventana, text="", font=("Arial", 11))
        self.mostrar_superficie.pack(pady=5)

        self.ventana.mainloop()


    def calcular_cilindro(self):
        r = float(self.entrada_radio_cilindro.get())
        h = float(self.entrada_altura_cilindro.get())
        cil = Cilindro(r, h)

        self.mostrar_volumen.config(text=f"El volumen del cilindro es: {cil.calcular_volumen():.2f} cm³")
        self.mostrar_superficie.config(text=f"La superficie del cilindro es: {cil.calcular_superficie():.2f} cm²")

    def calcular_esfera(self):
        r = float(self.entrada_radio_esfera.get())
        esf = Esfera(r)
        
        self.mostrar_volumen.config(text=f"El volumen de la esfera es: {esf.calcular_volumen():.2f} cm³")
        self.mostrar_superficie.config(text=f"La superficie de la esfera es: {esf.calcular_superficie():.2f} cm²")

    def calcular_piramide(self):
        b = float(self.entrada_base_piramide.get())
        h = float(self.entrada_altura_piramide.get())
        a = float(self.entrada_apotema_piramide.get())
        pir = Piramide(b, h, a)
        
        self.mostrar_volumen.config(text=f"El volumen de la pirámide es: {pir.calcular_volumen():.2f} cm³")
        self.mostrar_superficie.config(text=f"La superficie de la pirámide es: {pir.calcular_superficie():.2f} cm²")


app = Ventana()