# Proyecto Integrador Final: El Arquitecto de la Experiencia

## 1. Diagnóstico Inicial y Planificación Arquitectónica

* **Propósito de la aplicación:** Este software actúa como el contenedor base (Ventana Raíz) para un futuro Dashboard Estratégico de Monitoreo. Su objetivo prioritario en esta etapa es asegurar un ciclo de vida estable, un posicionamiento unificado en cualquier monitor y una arquitectura escalable.
* **Usuario Final y Redimensionamiento:** El usuario final interactuará con múltiples paneles analíticos. Se ha determinado **permitir el redimensionamiento completo** (`self.resizable(True, True)`) combinado con configuraciones de peso en los renglones y columnas (`grid_rowconfigure`). Esto asegura que cuando la ventana crezca en pantallas de alta resolución, los datos se distribuyan proporcionalmente de forma fluida.
* **Identidad Visual:** Siguiendo directrices de diseño moderno y accesibilidad, se configuró una paleta dual basada en un **Modo Oscuro predominante** como estado inicial (reducción de fatiga visual) y un **Modo Claro de alto contraste** alternable mediante atajos.

---

## 2. Respuesta al Micro-Reto de Diagnóstico

> **Diferencia Técnica (Tk vs Toplevel):** `tk.Tk()` instancia el hilo y ventana principal de la aplicación, inicializando el intérprete Tcl/Tk subyacente. `tk.Toplevel()` genera ventanas secundarias que dependen jerárquicamente de la raíz. Solo debe existir una instancia de `Tk` para evitar conflictos en el bucle de eventos (`mainloop`), fugas de memoria y comportamientos erráticos del ciclo de vida. (49 palabras)

---

## 3. Micro-Reto de Innovación Implementado

Se diseñó e integró un **Manejador Dinámico de Temas**. Mediante el uso de un método de escucha de eventos (`self.bind`), el usuario puede alternar la paleta de colores de toda la interfaz en tiempo de ejecución pulsando la combinación de teclas **`Ctrl + T`**, modificando instantáneamente los colores hexadecimales asignados a los contenedores sin reiniciar el script.

---

## 4. Capturas de Pantalla del Sistema

### Modo Oscuro Predeterminado
![Ventana Principal Ejecutándose en Modo Oscuro](assets/screenshot_1.png)

### Modo Claro Alternativo y Protocolo de Cierre Seguro
![Ventana Principal en Modo Claro con Mensaje de Confirmación](assets/screenshot_2.png)

---

## 5. Instrucciones de Execution

1. Asegúrate de tener instalada una versión de Python 3.x.
2. Extrae el contenido del archivo comprimido o clona este repositorio.
3. Abre una terminal en el directorio raíz del proyecto y ejecuta:
   ```bash
   python main.py