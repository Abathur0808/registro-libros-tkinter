import tkinter as tk
from tkinter import ttk, messagebox
import random
import string

class BibliotecaSaberX:
    def __init__(self, master):
        self.master = master
        master.title("Registro de Libros - Biblioteca SaberX")
        master.geometry("700x750") # Ajusta el tamaño inicial de la ventana
        master.resizable(True, True) # Permite redimensionar la ventana

        # 1. Variables para almacenar los datos
        self.titulo_var = tk.StringVar()
        self.autor_var = tk.StringVar()
        self.anio_var = tk.StringVar()
        self.genero_var = tk.StringVar(value="Ficción") # Valor por defecto
        self.disponibilidad_var = tk.StringVar(value="Disponible") # Valor por defecto
        self.copias_var = tk.StringVar(value="1") # Valor por defecto
        self.idioma_var = tk.StringVar(value="Español") # Valor por defecto

        self.categorias_seleccionadas = {
            "Novela": tk.BooleanVar(),
            "Ciencia": tk.BooleanVar(),
            "Historia": tk.BooleanVar(),
            "Biografía": tk.BooleanVar(),
            "Fantasía": tk.BooleanVar(),
            "Thriller": tk.BooleanVar(),
            "Poesía": tk.BooleanVar()
        }

        # 2. Configurar estilos (opcional, pero mejora la apariencia)
        self._configurar_estilos()

        # 3. Crear y organizar los widgets
        self._crear_widgets()

    def _configurar_estilos(self):
        """Configura los estilos para los widgets ttk."""
        style = ttk.Style()
        style.theme_use('clam') # Un tema más moderno y plano
        style.configure('TFrame', background='#e0f7fa')
        style.configure('TLabel', background='#e0f7fa', font=('Helvetica', 10))
        style.configure('TEntry', font=('Helvetica', 10))
        style.configure('TButton', font=('Helvetica', 10, 'bold'))
        style.configure('TRadiobutton', background='#e0f7fa', font=('Helvetica', 10))
        style.configure('TCheckbutton', background='#e0f7fa', font=('Helvetica', 10))
        style.configure('TMenubutton', font=('Helvetica', 10)) # Para OptionMenu

    def _crear_widgets(self):
        """Crea y organiza todos los widgets de la interfaz."""

        # --- Frame para Detalles del Libro ---
        frame_detalles = ttk.LabelFrame(self.master, text="Detalles del Libro", padding="10 10 10 10")
        frame_detalles.grid(row=0, column=0, padx=10, pady=10, sticky="ew")

        ttk.Label(frame_detalles, text="Título:").grid(row=0, column=0, sticky="w", pady=2, padx=5)
        ttk.Entry(frame_detalles, textvariable=self.titulo_var, width=50).grid(row=0, column=1, sticky="ew", pady=2, padx=5)

        ttk.Label(frame_detalles, text="Autor:").grid(row=1, column=0, sticky="w", pady=2, padx=5)
        ttk.Entry(frame_detalles, textvariable=self.autor_var, width=50).grid(row=1, column=1, sticky="ew", pady=2, padx=5)

        ttk.Label(frame_detalles, text="Año de Publicación:").grid(row=2, column=0, sticky="w", pady=2, padx=5)
        ttk.Entry(frame_detalles, textvariable=self.anio_var, width=10).grid(row=2, column=1, sticky="w", pady=2, padx=5)

        # --- Frame para Género y Categoría ---
        frame_genero_categoria = ttk.LabelFrame(self.master, text="Género y Categoría", padding="10 10 10 10")
        frame_genero_categoria.grid(row=1, column=0, padx=10, pady=10, sticky="ew")

        # Género
        ttk.Label(frame_genero_categoria, text="Género:").grid(row=0, column=0, sticky="nw", pady=5, padx=5)
        ttk.Radiobutton(frame_genero_categoria, text="Ficción", variable=self.genero_var, value="Ficción").grid(row=0, column=1, sticky="w", padx=5)
        ttk.Radiobutton(frame_genero_categoria, text="No Ficción", variable=self.genero_var, value="No Ficción").grid(row=0, column=2, sticky="w", padx=5)

        # Categoría
        ttk.Label(frame_genero_categoria, text="Categorías:").grid(row=1, column=0, sticky="nw", pady=5, padx=5)
        col = 1
        row = 1
        for i, (cat, var) in enumerate(self.categorias_seleccionadas.items()):
            ttk.Checkbutton(frame_genero_categoria, text=cat, variable=var).grid(row=row, column=col, sticky="w", padx=5)
            col += 1
            if col > 3: # 3 columnas de checkbuttons
                col = 1
                row += 1
        
        # --- Frame para Estado de Disponibilidad ---
        frame_disponibilidad = ttk.LabelFrame(self.master, text="Estado de Disponibilidad", padding="10 10 10 10")
        frame_disponibilidad.grid(row=2, column=0, padx=10, pady=10, sticky="ew")

        ttk.Radiobutton(frame_disponibilidad, text="Disponible", variable=self.disponibilidad_var, value="Disponible").grid(row=0, column=0, sticky="w", padx=5)
        ttk.Radiobutton(frame_disponibilidad, text="Prestado", variable=self.disponibilidad_var, value="Prestado").grid(row=0, column=1, sticky="w", padx=5)

        # --- Frame para Número de Copias ---
        frame_copias = ttk.LabelFrame(self.master, text="Número de Copias", padding="10 10 10 10")
        frame_copias.grid(row=3, column=0, padx=10, pady=10, sticky="ew")

        ttk.Label(frame_copias, text="Copias Disponibles:").grid(row=0, column=0, sticky="w", pady=2, padx=5)
        ttk.Entry(frame_copias, textvariable=self.copias_var, width=5).grid(row=0, column=1, sticky="w", pady=2, padx=5)

        # --- Frame para Resumen del Libro ---
        frame_resumen = ttk.LabelFrame(self.master, text="Resumen del Libro", padding="10 10 10 10")
        frame_resumen.grid(row=4, column=0, padx=10, pady=10, sticky="ew")

        ttk.Label(frame_resumen, text="Resumen:").grid(row=0, column=0, sticky="nw", pady=5, padx=5)
        self.resumen_text = tk.Text(frame_resumen, width=60, height=8, wrap="word", font=('Helvetica', 10))
        self.resumen_text.grid(row=1, column=0, sticky="ew", pady=5, padx=5)
        
        # Barra de desplazamiento para el resumen
        resumen_scrollbar = ttk.Scrollbar(frame_resumen, command=self.resumen_text.yview)
        resumen_scrollbar.grid(row=1, column=1, sticky="ns")
        self.resumen_text.config(yscrollcommand=resumen_scrollbar.set)

        # --- Menú desplegable para Idioma ---
        frame_idioma = ttk.Frame(self.master, padding="10 10 10 10")
        frame_idioma.grid(row=5, column=0, padx=10, pady=10, sticky="ew")

        ttk.Label(frame_idioma, text="Idioma:").grid(row=0, column=0, sticky="w", pady=5, padx=5)
        idiomas = ["Español", "Inglés", "Francés", "Alemán", "Italiano", "Portugués", "Japonés", "Chino"]
        self.idioma_menu = ttk.OptionMenu(frame_idioma, self.idioma_var, self.idioma_var.get(), *idiomas)
        self.idioma_menu.grid(row=0, column=1, sticky="w", padx=5)

        # --- Botones de Acción ---
        frame_botones = ttk.Frame(self.master, padding="10 10 10 10")
        frame_botones.grid(row=6, column=0, padx=10, pady=10, sticky="ew")

        ttk.Button(frame_botones, text="Registrar Libro", command=self.registrar_libro).grid(row=0, column=0, padx=10, pady=5)
        ttk.Button(frame_botones, text="Limpiar", command=self.limpiar_formulario).grid(row=0, column=1, padx=10, pady=5)
        ttk.Button(frame_botones, text="Datos Aleatorios", command=self.insertar_datos_aleatorios).grid(row=0, column=2, padx=10, pady=5)

        # Configurar las columnas para expandirse con la ventana
        self.master.grid_columnconfigure(0, weight=1)
        frame_detalles.grid_columnconfigure(1, weight=1) # Permite que el Entry de detalles se expanda
        frame_genero_categoria.grid_columnconfigure(1, weight=1)
        frame_resumen.grid_columnconfigure(0, weight=1) # Permite que el Text de resumen se expanda

    def registrar_libro(self):
        """Recopila y muestra la información del libro."""
        titulo = self.titulo_var.get()
        autor = self.autor_var.get()
        anio = self.anio_var.get()
        genero = self.genero_var.get()
        disponibilidad = self.disponibilidad_var.get()
        copias = self.copias_var.get()
        resumen = self.resumen_text.get("1.0", tk.END).strip()
        idioma = self.idioma_var.get()

        categorias_seleccionadas_list = [cat for cat, var in self.categorias_seleccionadas.items() if var.get()]

        # Validación básica de campos
        if not all([titulo, autor, anio, copias, resumen]):
            messagebox.showwarning("Error de Entrada", "Por favor, complete todos los campos obligatorios (Título, Autor, Año, Copias, Resumen).")
            return
        
        try:
            int(anio)
            int(copias)
        except ValueError:
            messagebox.showwarning("Error de Entrada", "El Año de Publicación y el Número de Copias deben ser números enteros válidos.")
            return

        print("\n--- Detalles del Libro Registrado ---")
        print(f"Título: {titulo}")
        print(f"Autor: {autor}")
        print(f"Año de Publicación: {anio}")
        print(f"Género: {genero}")
        print(f"Categorías: {', '.join(categorias_seleccionadas_list) if categorias_seleccionadas_list else 'Ninguna seleccionada'}")
        print(f"Disponibilidad: {disponibilidad}")
        print(f"Número de Copias: {copias}")
        print(f"Idioma: {idioma}")
        print(f"Resumen: {resumen}")
        print("-------------------------------------")

        messagebox.showinfo("Registro Exitoso", f"El libro '{titulo}' ha sido registrado correctamente.")

    def limpiar_formulario(self):
        """Reinicia todos los campos del formulario a sus valores predeterminados."""
        self.titulo_var.set("")
        self.autor_var.set("")
        self.anio_var.set("")
        self.genero_var.set("Ficción") # Restablecer a valor por defecto
        self.disponibilidad_var.set("Disponible") # Restablecer a valor por defecto
        self.copias_var.set("1") # Restablecer a valor por defecto
        self.resumen_text.delete("1.0", tk.END) # Limpiar el Text widget
        self.idioma_var.set("Español") # Restablecer a valor por defecto

        for var in self.categorias_seleccionadas.values():
            var.set(False) # Desmarcar todos los checkbuttons

        messagebox.showinfo("Formulario Limpiado", "Todos los campos han sido reiniciados.")

    def insertar_datos_aleatorios(self):
        """Inserta datos de ejemplo aleatorios en el formulario para facilitar las pruebas."""
        titulos_ejemplo = [
            "El Último Aliento", "Crónicas de la Estrella Perdida", "El Jardín del Silencio",
            "La Sombra del Cuervo", "Código Aurora", "Más Allá del Horizonte",
            "Los Secretos del Río", "El Vuelo del Dragón", "Cuentos de la Medianoche",
            "El Misterio de la Mansión Abandonada", "La Noche Eterna", "Las Mil Caras del Tiempo"
        ]
        autores_ejemplo = [
            "Ana García", "Carlos Rodríguez", "Elena Pérez", "Miguel Sánchez",
            "Laura Fernández", "Javier López", "Sofía Martínez", "Diego González",
            "Isabel Ruiz", "Pablo Herrera"
        ]
        resumenes_ejemplo = [
            "Una historia épica de amor y aventura en un mundo distópico, donde la esperanza es la última luz.",
            "Descubre los misterios de un antiguo artefacto y su impacto en la humanidad, cambiando el curso de la historia.",
            "Un thriller psicológico que te mantendrá al borde del asiento hasta la última página, con giros inesperados.",
            "La biografía fascinante de un pionero en la ciencia moderna, cuyas ideas revolucionaron el pensamiento de su época.",
            "Un viaje a través del tiempo para desentrañar los secretos de una civilización olvidada y sus misteriosos ritos.",
            "Una colección de poemas que exploran la condición humana y la belleza de la naturaleza, inspirando profunda reflexión.",
            "Novela de misterio ambientada en un pueblo costero, donde cada habitante guarda un secreto oscuro.",
            "Exploración profunda de la inteligencia artificial y su impacto ético en la sociedad futura."
        ]
        
        self.titulo_var.set(random.choice(titulos_ejemplo))
        self.autor_var.set(random.choice(autores_ejemplo))
        self.anio_var.set(str(random.randint(1950, 2024)))
        self.genero_var.set(random.choice(["Ficción", "No Ficción"]))
        self.disponibilidad_var.set(random.choice(["Disponible", "Prestado"]))
        self.copias_var.set(str(random.randint(1, 10)))
        
        self.resumen_text.delete("1.0", tk.END)
        self.resumen_text.insert("1.0", random.choice(resumenes_ejemplo))
        
        self.idioma_var.set(random.choice(["Español", "Inglés", "Francés", "Alemán"]))

        # Seleccionar algunas categorías aleatorias
        for var in self.categorias_seleccionadas.values():
            var.set(False) # Desmarcar todas primero
        
        num_categorias_a_seleccionar = random.randint(1, 3) # Selecciona entre 1 y 3 categorías
        categorias_disponibles = list(self.categorias_seleccionadas.keys())
        categorias_a_seleccionar = random.sample(categorias_disponibles, num_categorias_a_seleccionar)
        for cat in categorias_a_seleccionar:
            self.categorias_seleccionadas[cat].set(True)

        messagebox.showinfo("Datos Aleatorios Insertados", "Se han rellenado los campos con datos aleatorios para prueba.")

# --- Punto de entrada principal de la aplicación ---
if __name__ == "__main__":
    root = tk.Tk()
    app = BibliotecaSaberX(root)
    root.mainloop()