"""
Módulo: Fundamentos de interfaces gráficas y widgets básicos
Proyecto: El Arquitecto de la Experiencia - Dominio de la Ventana Raíz
Autor: Nayib (Refaccionaria Nayib)
Descripción: Ventana principal robusta estructurada en POO con centrado dinámico,
             protocolo de cierre seguro y gestión de temas (Claro/Oscuro).
"""

import tkinter as tk
from tkinter import messagebox
import os


class Application(tk.Tk):
    """Clase principal de la aplicación que hereda de tk.Tk (Ventana Raíz)."""

    def __init__(self):
        super().__init__()

        # --- 1. IDENTIDAD VISUAL Y CONFIGURACIÓN BASE ---
        self.title("Sistema de Gestión SSR - v1.0")

        # Paletas de colores profesionales (Muestrario UX)
        self.themes = {
            "dark": {"bg_root": "#121212", "bg_container": "#1E1E1E", "fg": "#FFFFFF"},
            "light": {"bg_root": "#F5F5F5", "bg_container": "#FFFFFF", "fg": "#000000"}
        }
        self.current_theme = "dark"  # Modo oscuro predominante por defecto

        # --- 2. GEOMETRÍA Y POSICIONAMIENTO CENTRAL ---
        self.init_geometry(width=800, height=600)
        self.resizable(True, True)  # Permitimos redimensionamiento para diseño responsivo

        # --- 3. ESTRUCTURA INTERNA (CONTENEDOR MAESTRO) ---
        self.main_container = tk.Frame(self)
        # Se utiliza grid para un control preciso y escalable del Layout
        self.main_container.grid(row=0, column=0, sticky="nsew")

        # Configuración de pesos para garantizar la responsividad del Frame Maestro
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.main_container.grid_rowconfigure(0, weight=1)
        self.main_container.grid_columnconfigure(0, weight=1)

        # Etiqueta informativa provisional dentro del contenedor
        self.lbl_info = tk.Label(
            self.main_container,
            text="Panel de Control Inicial\nPresiona [Ctrl + T] para cambiar el tema visual",
            font=("Helvetica", 14, "bold")
        )
        self.lbl_info.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

        # Aplicar colores iniciales
        self.apply_theme()

        # --- 4. ASIGNACIÓN DE ICONO (Soporte ICO y PNG) ---
        self.load_icon()

        # --- 5. GESTIÓN DEL CICLO DE VIDA (INTERCEPCIÓN DE CIERRE) ---
        self.protocol("WM_DELETE_WINDOW", self.on_closing)

        # --- 6. MICRO-RETO DE INNOVACIÓN (BIND DE TECLADO) ---
        self.bind("<Control-t>", lambda event: self.toggle_theme())
        self.bind("<Control-T>", lambda event: self.toggle_theme())

    def init_geometry(self, width, height):
        """Calcula las coordenadas de la pantalla para centrar la ventana de forma dinámica."""
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        pos_x = int((screen_width / 2) - (width / 2))
        pos_y = int((screen_height / 2) - (height / 2))

        self.geometry(f"{width}x{height}+{pos_x}+{pos_y}")

    def load_icon(self):
        """Carga el icono del sistema de manera segura buscando formatos válidos."""
        ico_path = os.path.join("assets", "icon.ico")
        png_path = os.path.join("assets", "icon.png")

        try:
            if os.path.exists(ico_path):
                self.iconbitmap(ico_path)
            elif os.path.exists(png_path):
                img = tk.PhotoImage(file=png_path)
                self.iconphoto(False, img)
        except Exception:
            # Fallback silencioso si el entorno operativo restringe la carga de iconos
            pass

    def apply_theme(self):
        """Aplica la paleta de colores activa a los componentes del sistema."""
        theme = self.themes[self.current_theme]
        self.configure(bg=theme["bg_root"])
        self.main_container.configure(bg=theme["bg_container"])
        self.lbl_info.configure(bg=theme["bg_container"], fg=theme["fg"])

    def toggle_theme(self):
        """Intercambia dinámicamente el estado del tema (Micro-reto de Innovación)."""
        self.current_theme = "light" if self.current_theme == "dark" else "dark"
        self.apply_theme()

    def on_closing(self):
        """Intercepta el evento de cierre para asegurar la persistencia o confirmación."""
        if messagebox.askyesno("Confirmar Salida",
                               "¿Estás seguro de que deseas salir?\nSe guardarán los cambios de configuración."):
            self.destroy()


if __name__ == "__main__":
    app = Application()
    app.mainloop()