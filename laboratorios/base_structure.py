import os
import threading
import tkinter as tk
from tkinter import messagebox, scrolledtext


class ProcesadorArchivo:
    """Clase principal de la aplicación"""

    # ═══════════════════════════════════════════════════════════
    # SECCIÓN 1: CONFIGURACIÓN DE LA VENTANA
    # ═══════════════════════════════════════════════════════════
    TITULO_VENTANA = "Procesador de Archivos - Laboratorio de Programación"
    ANCHO_VENTANA = 900
    ALTO_VENTANA = 650

    # ═══════════════════════════════════════════════════════════
    # SECCIÓN 2: CONFIGURACIÓN DE ARCHIVOS
    # ═══════════════════════════════════════════════════════════
    RUTA_BASE = "/home/ldordelly/Descargas"
    CHARSET = "utf-8"
    TAMAÑO_BUFFER = 100

    # ═══════════════════════════════════════════════════════════
    # SECCIÓN 3: COLORES (Paleta completa)
    # ═══════════════════════════════════════════════════════════
    # Fondos
    COLOR_FONDO_PRINCIPAL = "#f0f0f0"
    COLOR_FONDO_TEXTO = "#f9f9f9"
    COLOR_FONDO_BLANCO = "#fff"
    COLOR_FONDO_SEPARADOR = "#e0e0e0"

    # Estados
    COLOR_EXITO = "#4CAF50"  # Verde
    COLOR_ERROR = "#f44336"  # Rojo
    COLOR_PROCESANDO = "#ff9800"  # Naranja
    COLOR_INFO = "#2196F3"  # Azul

    # Textos
    COLOR_TEXTO_PRIMARIO = "#333"
    COLOR_TEXTO_SECUNDARIO = "#555"

    # ═══════════════════════════════════════════════════════════
    # SECCIÓN 4: FUENTES (Tipografía)
    # ═══════════════════════════════════════════════════════════
    FONT_TITULO = ("Arial", 24, "bold")
    FONT_ETIQUETA = ("Arial", 11, "bold")
    FONT_BOTONES = ("Arial", 10, "bold")
    FONT_ENTRADA = ("Arial", 11)
    FONT_ESTADO = ("Arial", 10, "bold italic")
    FONT_TEXTO = ("Courier", 9)

    # ═══════════════════════════════════════════════════════════
    # SECCIÓN 5: MENSAJES
    # ═══════════════════════════════════════════════════════════
    MSG_CAMPO_VACIO = "Por favor, ingresa el nombre del archivo a procesar."
    MSG_ARCHIVO_NO_EXISTE = "Archivo no encontrado"
    MSG_PROCESANDO = "Procesando..."
    MSG_COMPLETADO = "Proceso completado"

    def __init__(self, ventana_raiz):
        """Constructor - Inicializa los componentes de la interfaz"""
        self.ventana = ventana_raiz
        self.ventana.title(self.TITULO_VENTANA)
        self.ventana.geometry(f"{self.ANCHO_VENTANA}x{self.ALTO_VENTANA}")
        self.ventana.config(bg=self.COLOR_FONDO_PRINCIPAL)

        self.procesando = False  # Flag para controlar el estado de procesamiento

        # Etiqueta para el título
        self.etiqueta_titulo = tk.Label(
            self.ventana,
            text="Procesador de Archivos",
            font=self.FONT_TITULO,
            bg=self.COLOR_FONDO_PRINCIPAL,
            fg=self.COLOR_TEXTO_PRIMARIO,
        )
        self.etiqueta_titulo.pack(pady=15)

        # Construimos la interfaz
        self.__crear_interfaz()

    def __crear_interfaz(self):
        """Método para crear la interfaz gráfica completa"""

        # ═══════════════════════════════════════════════════════════
        # SECCIÓN 1: ENTRADA (Frame superior - 20%)
        # ═══════════════════════════════════════════════════════════

        frame_entrada = tk.Frame(self.ventana, bg=self.COLOR_FONDO_PRINCIPAL)
        frame_entrada.pack(pady=10, padx=15, fill=tk.X)

        # Etiqueta: "Nombre del archivo"
        etiqueta_archivo = tk.Label(
            frame_entrada,
            text="📁 Nombre del archivo:",
            font=self.FONT_ETIQUETA,
            bg=self.COLOR_FONDO_PRINCIPAL,
            fg=self.COLOR_TEXTO_SECUNDARIO,
        )
        etiqueta_archivo.pack(side=tk.LEFT, padx=5)

        # Campo de entrada (Entry)
        self.entrada_archivo = tk.Entry(
            frame_entrada,
            width=40,
            font=self.FONT_ENTRADA,
            relief=tk.SUNKEN,
            borderwidth=2,
        )
        self.entrada_archivo.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)

        # Hint: presionar Enter también procesa
        self.entrada_archivo.bind("<Return>", lambda e: self.procesar_archivo())

        # ═══════════════════════════════════════════════════════════
        # SECCIÓN 2: BOTONES DE CONTROL
        # ═══════════════════════════════════════════════════════════

        frame_botones = tk.Frame(self.ventana, bg=self.COLOR_FONDO_PRINCIPAL)
        frame_botones.pack(pady=8, padx=15, fill=tk.X)

        # Botón: Procesar
        self.btn_procesar = tk.Button(
            frame_botones,
            text="🔄 Procesar",
            command=self._procesar_en_thread,
            bg=self.COLOR_EXITO,
            fg="white",
            font=self.FONT_BOTONES,
            padx=20,
            pady=8,
            relief=tk.RAISED,
            cursor="hand2",
        )
        self.btn_procesar.pack(side=tk.LEFT, padx=5)

        # Botón: Limpiar
        self.btn_limpiar = tk.Button(
            frame_botones,
            text="🗑️  Limpiar",
            command=self.limpiar_pantalla,
            bg=self.COLOR_INFO,
            fg="white",
            font=self.FONT_BOTONES,
            padx=20,
            pady=8,
            relief=tk.RAISED,
            cursor="hand2",
        )
        self.btn_limpiar.pack(side=tk.LEFT, padx=5)

        # Botón: Salir
        self.btn_salir = tk.Button(
            frame_botones,
            text="❌ Salir",
            command=self.ventana.quit,
            bg=self.COLOR_ERROR,
            fg="white",
            font=self.FONT_BOTONES,
            padx=20,
            pady=8,
            relief=tk.RAISED,
            cursor="hand2",
        )
        self.btn_salir.pack(side=tk.LEFT, padx=5)

        # ═══════════════════════════════════════════════════════════
        # SECCIÓN 3: ÁREA DE CONTENIDO (70% - El núcleo)
        # ═══════════════════════════════════════════════════════════

        # Etiqueta: "Resultado"
        etiqueta_resultado = tk.Label(
            self.ventana,
            text="📄 Resultado del procesamiento:",
            font=self.FONT_ETIQUETA,
            bg=self.COLOR_FONDO_PRINCIPAL,
            fg=self.COLOR_TEXTO_SECUNDARIO,
            justify=tk.LEFT,
        )
        etiqueta_resultado.pack(anchor=tk.W, padx=15, pady=(10, 5))

        # Frame para el área de texto (con bordes)
        frame_texto = tk.Frame(
            self.ventana, bg=self.COLOR_FONDO_BLANCO, relief=tk.SUNKEN, borderwidth=2
        )
        frame_texto.pack(pady=5, padx=15, fill=tk.BOTH, expand=True)

        # Área de texto con scroll
        self.texto_resultado = scrolledtext.ScrolledText(
            frame_texto,
            height=20,
            width=100,
            font=self.FONT_TEXTO,
            bg=self.COLOR_FONDO_TEXTO,
            borderwidth=3,
            fg=self.COLOR_TEXTO_PRIMARIO,
            relief=tk.FLAT,
            state=tk.DISABLED,
        )
        self.texto_resultado.pack(fill=tk.BOTH, expand=True)

        # ═══════════════════════════════════════════════════════════
        # SECCIÓN 4: BARRA DE ESTADO (10% - Información)
        # ═══════════════════════════════════════════════════════════

        # Frame de estado (separador visual)
        frame_estado = tk.Frame(self.ventana, bg=self.COLOR_FONDO_SEPARADOR, height=1)
        frame_estado.pack(fill=tk.X)

        # Etiqueta de estado
        self.etiqueta_estado = tk.Label(
            self.ventana,
            text="✓ Listo para procesar",
            font=self.FONT_ESTADO,
            bg=self.COLOR_FONDO_PRINCIPAL,
            fg=self.COLOR_EXITO,
            justify=tk.LEFT,
        )
        self.etiqueta_estado.pack(anchor=tk.W, padx=15, pady=8)

    def _insertar_texto(self, contenido, limpiar=False):
        """
        Inserta texto de forma segura en el área de resultados.

        PARÁMETROS:
        -----------
        contenido : str
            El texto a insertar
        limpiar : bool
            Si True, limpia antes de insertar (default: False)
        """
        self.texto_resultado.config(state=tk.NORMAL)

        if limpiar:
            self.texto_resultado.delete(1.0, tk.END)

        self.texto_resultado.insert(tk.END, contenido)
        self.texto_resultado.see(tk.END)
        self.ventana.update()
        self.texto_resultado.config(state=tk.DISABLED)

    def _procesar_en_thread(self):
        """
        Envuelve el procesamiento en un hilo para evitar bloquear la interfaz.

        Utiliza threading.Thread en modo daemon para ejecutar procesar_archivo()
        de forma asincrónica y mantener la UI responsiva durante operaciones largas.
        """
        if not self.procesando:
            thread = threading.Thread(target=self.procesar_archivo, daemon=True)
            thread.start()

    def procesar_archivo(self):
        """
        Método principal para procesar el archivo.

        CONCEPTOS IMPLEMENTADOS:
        1. Validación de entrada
        2. Lectura de archivo con buffer
        3. Actualización en tiempo real
        4. Manejo de errores
        """

        # Paso 1: Obtener y validar el nombre del archivo
        self.procesando = True
        self.btn_procesar.config(state=tk.DISABLED)

        nombre_archivo = self.entrada_archivo.get().strip()

        if not nombre_archivo:
            messagebox.showerror("❌ Error", self.MSG_CAMPO_VACIO)
            self.etiqueta_estado.config(
                text="❌ Error: Nombre de archivo vacío", fg=self.COLOR_ERROR
            )
            self.procesando = False
            self.btn_procesar.config(state=tk.NORMAL)
            return

        # Paso 2: Construir la ruta del archivo
        ruta = f"{self.RUTA_BASE}/{nombre_archivo}"
        self._insertar_texto("", limpiar=True)

        try:
            if not os.path.exists(ruta):
                mensaje_error = f"❌ Error: El archivo '{nombre_archivo}' no existe en el directorio actual."
                self._insertar_texto(mensaje_error)
                self.etiqueta_estado.config(
                    text=f"❌ Error: {self.MSG_ARCHIVO_NO_EXISTE}", fg=self.COLOR_ERROR
                )
                self.procesando = False
                self.btn_procesar.config(state=tk.NORMAL)
                messagebox.showerror(
                    "❌ Error", f"Archivo no encontrado en la ruta:\n{ruta}"
                )
                return

            # Paso 3: Actualizar estado a procesando
            self.etiqueta_estado.config(
                text=self.MSG_PROCESANDO,
                fg=self.COLOR_PROCESANDO,
                font=self.FONT_BOTONES,
            )

            # CONCEPTO: Buffer para procesamiento eficiente
            # Acumulamos líneas antes de mostrar (mejor rendimiento)
            buffer = []
            total_lineas = 0

            with open(ruta, "r", encoding=self.CHARSET) as origen:
                for linea in origen:
                    linea_procesada = linea.strip().upper() + "\n"
                    buffer.append(linea_procesada)
                    total_lineas += 1

                    # Mostrar cada 100 líneas procesadas
                    if len(buffer) >= self.TAMAÑO_BUFFER:
                        self._insertar_texto("".join(buffer))
                        buffer.clear()

            if buffer:
                self._insertar_texto("".join(buffer))

            # Paso 4: Mostrar mensaje final de éxito
            mensaje_exito = f"\n{'=' * 50}\n✓ PROCESO COMPLETADO\n{'=' * 50}\n📊 Total de líneas procesadas: {total_lineas}\n"
            self._insertar_texto(mensaje_exito)

            self.etiqueta_estado.config(
                text=f"✓ Completado: {total_lineas} líneas procesadas",
                fg=self.COLOR_EXITO,
            )

            messagebox.showinfo(
                "✓ Éxito",
                f"Archivo procesado correctamente\n{total_lineas} líneas convertidas a mayúsculas",
            )

        except Exception as e:
            mensaje_error = f"❌ Error al procesar el archivo: {str(e)}"
            self._insertar_texto(mensaje_error)
            self.etiqueta_estado.config(
                text="❌ Error durante el procesamiento", fg=self.COLOR_ERROR
            )
            messagebox.showerror(
                "❌ Error", f"Ocurrió un error al procesar el archivo:\n{str(e)}"
            )

        finally:
            self.texto_resultado.config(state=tk.DISABLED)
            self.procesando = False
            self.btn_procesar.config(state=tk.NORMAL)

    def limpiar_pantalla(self):
        """Método para limpiar la pantalla de resultados"""
        self.texto_resultado.config(state=tk.NORMAL)
        self.texto_resultado.delete(1.0, tk.END)
        self.texto_resultado.config(state=tk.DISABLED)
        self.etiqueta_estado.config(text="✓ Pantalla limpiada", fg=self.COLOR_EXITO)


if __name__ == "__main__":
    ventana_raiz = tk.Tk()
    app = ProcesadorArchivo(ventana_raiz)
    ventana_raiz.mainloop()
