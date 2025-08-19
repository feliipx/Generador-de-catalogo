import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import Image
import os
from tkinter import Tk, Button, filedialog, Label, messagebox, IntVar, Checkbutton, Frame, Entry
import glob

class GeneradorCatalogos:
    def __init__(self, master):
        self.master = master
        master.title("Generador de Catálogos de Distribuidora San Fermín")
        master.geometry("700x800")
        
        # Configuración del catálogo
        self.columnas = 3
        self.filas = 6
        self.productos_por_pagina = self.columnas * self.filas
        
        # Variables
        self.csv_file = None
        self.txt_file = None
        self.imagenes_folder = None
        self.productos_filtrados = []
        
        self.crear_interfaz()
    
    def crear_interfaz(self):
        # Título
        titulo = Label(self.master, text="Generador de Catálogos de Distribuidora San Fermín", font=("Arial", 16, "bold"))
        titulo.pack(pady=20)
        
        # Botones para seleccionar archivos
        self.btn_csv = Button(self.master, text="Seleccionar Base de Datos CSV", 
                             command=self.seleccionar_csv, width=25, height=2)
        self.btn_csv.pack(pady=10)
        
        self.btn_txt = Button(self.master, text="Seleccionar Lista de Códigos (.txt)", 
                             command=self.seleccionar_txt, width=25, height=2)
        self.btn_txt.pack(pady=10)
        
        self.btn_imagenes = Button(self.master, text="Seleccionar Carpeta de Imágenes", 
                                  command=self.seleccionar_imagenes, width=25, height=2)
        self.btn_imagenes.pack(pady=10)

        # Etiquetas de estado
        self.lbl_csv = Label(self.master, text="CSV: No seleccionado", fg="red")
        self.lbl_csv.pack()
        
        self.lbl_txt = Label(self.master, text="TXT: No seleccionado", fg="red")
        self.lbl_txt.pack()
        
        self.lbl_imagenes = Label(self.master, text="Imágenes: No seleccionado", fg="red")
        self.lbl_imagenes.pack()
        
        self.lbl_productos = Label(self.master, text="Productos encontrados: 0")
        self.lbl_productos.pack(pady=10)
        
        # Frame para opciones del catálogo
        opciones_frame = Label(self.master, text="Opciones del Catálogo", 
                              font=("Arial", 12, "bold"), fg="darkblue")
        opciones_frame.pack(pady=10)
        
        # Frame para configuración de filas y columnas
        layout_frame = Label(self.master, text="Configuración de Páginas", 
                            font=("Arial", 10, "bold"), fg="darkgreen")
        layout_frame.pack(pady=5)
        
        # Frame para filas y columnas
        grid_frame = Frame(self.master)
        grid_frame.pack(pady=5)
        
        # Configuración de filas
        Label(grid_frame, text="Filas:", font=("Arial", 9)).grid(row=0, column=0, padx=5)
        self.filas_var = IntVar()
        self.filas_var.set(6)  # Por defecto 6 filas
        self.entry_filas = Entry(grid_frame, textvariable=self.filas_var, width=5, font=("Arial", 9))
        self.entry_filas.grid(row=0, column=1, padx=5)
        
        # Configuración de columnas
        Label(grid_frame, text="Columnas:", font=("Arial", 9)).grid(row=0, column=2, padx=5)
        self.columnas_var = IntVar()
        self.columnas_var.set(3)  # Por defecto 3 columnas
        self.entry_columnas = Entry(grid_frame, textvariable=self.columnas_var, width=5, font=("Arial", 9))
        self.entry_columnas.grid(row=0, column=3, padx=5)
        
        # Botón para actualizar configuración
        self.btn_actualizar = Button(grid_frame, text="Actualizar", 
                                    command=self.actualizar_configuracion, 
                                    font=("Arial", 8), bg="lightgreen")
        self.btn_actualizar.grid(row=0, column=4, padx=10)
        
        # Vincular eventos para validación en tiempo real
        self.entry_filas.bind('<KeyRelease>', self.validar_entrada)
        self.entry_columnas.bind('<KeyRelease>', self.validar_entrada)
        
        # Etiqueta para mostrar productos por página
        self.lbl_productos_pagina = Label(self.master, text="Productos por página: 18", 
                                         font=("Arial", 9, "bold"), fg="darkgreen")
        self.lbl_productos_pagina.pack(pady=5)
        
        # Checkbox para incluir código
        self.include_codigo = IntVar()
        self.include_codigo.set(1)  # Por defecto incluir código
        
        self.check_codigo = Checkbutton(self.master, text="Incluir Código del Producto", 
                                       variable=self.include_codigo, font=("Arial", 10),
                                       fg="darkblue", selectcolor="lightblue")
        self.check_codigo.pack(pady=5)
        
        # Checkbox para incluir precio
        self.include_precio = IntVar()
        self.include_precio.set(1)  # Por defecto incluir precio
        
        self.check_precio = Checkbutton(self.master, text="Incluir Precio en el Catálogo", 
                                       variable=self.include_precio, font=("Arial", 10),
                                       fg="darkblue", selectcolor="lightblue")
        self.check_precio.pack(pady=5)
        
        # Botón para generar catálogo
        self.btn_generar = Button(self.master, text="Generar Catálogo PDF", 
                                 command=self.generar_catalogo, width=25, height=2, 
                                 state="disabled", bg="lightgreen")
        self.btn_generar.pack(pady=20)
        
        
        
        
    
    def seleccionar_csv(self):
        self.csv_file = filedialog.askopenfilename(
            title="Seleccionar Base de Datos CSV",
            filetypes=[("CSV files", "*.csv")]
        )
        if self.csv_file:
            self.lbl_csv.config(text=f"CSV: {os.path.basename(self.csv_file)}", fg="green")
            self.verificar_archivos()
    
    def seleccionar_txt(self):
        self.txt_file = filedialog.askopenfilename(
            title="Seleccionar Lista de Códigos",
            filetypes=[("Text files", "*.txt")]
        )
        if self.txt_file:
            self.lbl_txt.config(text=f"TXT: {os.path.basename(self.txt_file)}", fg="green")
            self.verificar_archivos()
    
    def seleccionar_imagenes(self):
        self.imagenes_folder = filedialog.askdirectory(
            title="Seleccionar Carpeta de Imágenes"
        )
        if self.imagenes_folder:
            self.lbl_imagenes.config(text=f"Imágenes: {os.path.basename(self.imagenes_folder)}", fg="green")
            self.verificar_archivos()
    
    def verificar_archivos(self):
        if all([self.csv_file, self.txt_file, self.imagenes_folder]):
            self.btn_generar.config(state="normal")
            self.cargar_y_filtrar_productos()
    
    def actualizar_configuracion(self):
        """Actualiza la configuración de filas y columnas"""
        try:
            # Obtener valores de los campos de entrada
            nuevas_filas = int(self.filas_var.get())
            nuevas_columnas = int(self.columnas_var.get())
            
            # Validar valores mínimos y máximos
            if nuevas_filas < 1 or nuevas_filas > 10:
                messagebox.showerror("Error", "Las filas deben estar entre 1 y 10")
                return
            if nuevas_columnas < 1 or nuevas_columnas > 5:
                messagebox.showerror("Error", "Las columnas deben estar entre 1 y 5")
                return
            
            # Actualizar configuración
            self.filas = nuevas_filas
            self.columnas = nuevas_columnas
            self.productos_por_pagina = self.filas * self.columnas
            
            # Actualizar etiqueta
            self.lbl_productos_pagina.config(text=f"Productos por página: {self.productos_por_pagina}")
            
            messagebox.showinfo("Éxito", f"Configuración actualizada: {self.filas} filas x {self.columnas} columnas = {self.productos_por_pagina} productos por página")
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese números válidos para filas y columnas")
    
    def validar_entrada(self, event=None):
        """Valida la entrada en tiempo real y actualiza la etiqueta de productos por página"""
        try:
            filas = int(self.filas_var.get())
            columnas = int(self.columnas_var.get())
            
            if filas > 0 and columnas > 0:
                productos = filas * columnas
                self.lbl_productos_pagina.config(text=f"Productos por página: {productos}")
            else:
                self.lbl_productos_pagina.config(text="Productos por página: --")
                
        except ValueError:
            self.lbl_productos_pagina.config(text="Productos por página: --")
    
    def cargar_y_filtrar_productos(self):
        try:
            # Leer la base de datos CSV
            df = pd.read_csv(self.csv_file, sep=';', encoding='utf-8')
            
            # Leer la lista de códigos
            with open(self.txt_file, 'r', encoding='utf-8') as f:
                codigos_buscar = [line.strip() for line in f.readlines() if line.strip()]
            
            # Filtrar productos por códigos
            self.productos_filtrados = df[df['CODIGO'].isin(codigos_buscar)].copy()
            
            # Verificar que existan las imágenes
            productos_con_imagen = []
            for _, producto in self.productos_filtrados.iterrows():
                codigo = producto['CODIGO']
                imagen_path = os.path.join(self.imagenes_folder, f"{codigo}.jpg")
                if os.path.exists(imagen_path):
                    productos_con_imagen.append(producto)
                else:
                    print(f"Advertencia: No se encontró imagen para {codigo}")
            
            # Convertir la lista de productos a DataFrame para mantener la funcionalidad de iterrows
            if productos_con_imagen:
                self.productos_filtrados = pd.DataFrame(productos_con_imagen)
            else:
                self.productos_filtrados = pd.DataFrame()
            
            # Actualizar etiqueta
            self.lbl_productos.config(text=f"Productos encontrados: {len(self.productos_filtrados)}")
            
            if len(self.productos_filtrados) == 0:
                messagebox.showwarning("Advertencia", "No se encontraron productos con imágenes")
                self.btn_generar.config(state="disabled")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar archivos: {str(e)}")
    
    def generar_catalogo(self):
        if len(self.productos_filtrados) == 0:
            messagebox.showwarning("Advertencia", "No hay productos para generar el catálogo")
            return
        
        # Seleccionar ubicación para guardar el PDF
        pdf_file = filedialog.asksaveasfilename(
            title="Guardar Catálogo PDF",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")]
        )
        
        if not pdf_file:
            return
        
        try:
            self.crear_pdf_catalogo(pdf_file)
            messagebox.showinfo("Éxito", f"Catálogo generado exitosamente en:\n{pdf_file}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar el catálogo: {str(e)}")
    
    def crear_pdf_catalogo(self, pdf_file):
        
        # Crear canvas PDF
        c = canvas.Canvas(pdf_file, pagesize=letter)
        ancho_pagina, alto_pagina = letter
        
        # Configuración de márgenes y espaciado
        margen_x = 0.5 * inch
        margen_y = 0.5 * inch
        ancho_producto = (ancho_pagina - 2 * margen_x) / self.columnas
        alto_producto = (alto_pagina - 2 * margen_y) / self.filas
        
        # Tamaño de imagen - AHORA OCUPA TODO EL ALTO DEL RECUADRO
        ancho_imagen = ancho_producto * 0.35  # Reducido para dar más espacio al texto
        alto_imagen = alto_producto - 10  # Imagen llega hasta abajo del recuadro
        
        productos_por_pagina = self.productos_por_pagina
        pagina_actual = 0
        
        for i, (_, producto) in enumerate(self.productos_filtrados.iterrows()):
            # Calcular posición en la página
            posicion_en_pagina = i % productos_por_pagina
            columna = posicion_en_pagina % self.columnas
            fila = posicion_en_pagina // self.columnas
            
            # Calcular coordenadas
            x = margen_x + columna * ancho_producto
            y = alto_pagina - margen_y - (fila + 1) * alto_producto
            
            # Dibujar borde del producto
            c.setStrokeColor(colors.black)
            c.setLineWidth(1)
            c.rect(x, y, ancho_producto, alto_producto)
            
            # Cargar y dibujar imagen - AHORA DESDE ARRIBA HASTA ABAJO
            codigo = producto['CODIGO']
            imagen_path = os.path.join(self.imagenes_folder, f"{codigo}.jpg")
            
            if os.path.exists(imagen_path):
                try:
                    # Dibujar imagen desde arriba hasta abajo del recuadro
                    c.drawImage(imagen_path, x + 5, y + 5, 
                               width=ancho_imagen, height=alto_imagen, preserveAspectRatio=True)
                except:
                    # Si hay error con la imagen, dibujar un rectángulo placeholder
                    c.setFillColor(colors.lightgrey)
                    c.rect(x + 5, y + 5, ancho_imagen, alto_imagen)
                    c.setFillColor(colors.black)
                    c.drawString(x + 10, y + 20, "Sin imagen")
            
            # Configurar fuente para el texto
            c.setFont("Helvetica", 8)
            c.setFillColor(colors.black)
            
            # Dibujar información del producto - AHORA CON MEJOR POSICIONAMIENTO
            texto_x = x + ancho_imagen + 10
            texto_y = y + alto_producto - 15
            
            # Código del producto (OPCIONAL)
            if self.include_codigo.get() == 1:  # Si el checkbox está marcado
                c.setFont("Helvetica-Bold", 10)
                c.drawString(texto_x, texto_y, f"{codigo}")
                # Si hay código, la descripción empieza más abajo
                descripcion_y = texto_y - 20
            else:
                # Si no hay código, la descripción empieza más arriba
                descripcion_y = texto_y
            
            # Descripción del producto - AHORA CON MEJOR MANEJO DE TEXTO
            c.setFont("Helvetica", 8)
            descripcion = str(producto['DESCRIPCION'])
            
            # Calcular ancho máximo disponible para el texto
            ancho_texto_disponible = ancho_producto - ancho_imagen - 20
            
            # Función para dividir texto en líneas que quepan
            def dividir_texto_en_lineas(texto, ancho_maximo):
                palabras = texto.split()
                lineas = []
                linea_actual = ""
                
                for palabra in palabras:
                    # Calcular ancho aproximado de la línea actual + nueva palabra
                    ancho_linea_actual = len(linea_actual + " " + palabra) * 4.5  # Aproximación de ancho de caracteres
                    
                    if ancho_linea_actual <= ancho_maximo:
                        linea_actual += " " + palabra if linea_actual else palabra
                    else:
                        if linea_actual:
                            lineas.append(linea_actual)
                        linea_actual = palabra
                
                if linea_actual:
                    lineas.append(linea_actual)
                
                return lineas
            
            # Dividir descripción en líneas que quepan
            lineas = dividir_texto_en_lineas(descripcion, ancho_texto_disponible)
            
            # Dibujar descripción (máximo 4 líneas para aprovechar mejor el espacio)
            for j, linea in enumerate(lineas[:4]):
                c.drawString(texto_x, descripcion_y - (j * 12), linea)
            
            # Precio - POSICIONADO AL FINAL DEL RECUADRO (OPCIONAL)
            if self.include_precio.get() == 1:  # Si el checkbox está marcado
                precio = str(producto['PRECIO'])
                if precio and precio != 'nan':
                    c.setFont("Helvetica-Bold", 10)
                    c.drawString(texto_x, y + 15, f"Precio: {precio}")
            
            # Verificar si necesitamos nueva página
            if (i + 1) % productos_por_pagina == 0 and (i + 1) < len(self.productos_filtrados):
                c.showPage()
                pagina_actual += 1
        
        # Guardar PDF
        c.save()

if __name__ == "__main__":
    root = Tk()
    app = GeneradorCatalogos(root)
    root.mainloop()
