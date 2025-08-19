# Generador de Catálogos de Vinos

Este programa genera catálogos de vinos en formato PDF basándose en una base de datos CSV y una lista de códigos específicos.

## Características

- **Formato de página**: Tamaño carta (Letter)
- **Distribución**: 6 filas x 3 columnas = 21 productos por página, se puede modificar la distribución desde la interfaz
- **Información mostrada**: Código, descripción, precio e imagen del producto
- **Paginación automática**: Si hay más del limite de productos, se crean nuevas páginas automáticamente

## Requisitos

- Python 3.6 o superior
- Las siguientes librerías Python:
  - pandas
  - reportlab
  - tkinter (incluido con Python)

## Instalación de dependencias

```bash
pip install pandas reportlab
```

## Estructura de archivos requerida

### 1. Base de Datos CSV (`DB COMPLETA.csv`)
Debe contener las siguientes columnas:
- `CODIGO`: Código único del producto
- `DESCRIPCION`: Descripción del producto
- `PRECIO`: Precio del producto

### 2. Lista de Códigos (archivo .txt)
Archivo de texto con un código por línea, por ejemplo:
```
VIN5252
VIN5253
VIN6694
```

### 3. Carpeta de Imágenes
Carpeta que contenga las imágenes de los productos con el formato:
- Nombre del archivo: `CODIGO.jpg`
- Ejemplo: `VIN5252.jpg`, `VIN5253.jpg`

## Uso del programa

1. **Ejecutar el programa**:
   ```bash
   python opa.py
   ```
2. **Generar build para programa ejecutable**:
   ```bash
   python -m PyInstaller --onefile --windowed --name="GeneradorCatalogos" opa.py
   ```
3. **Seleccionar archivos**:
   - Hacer clic en "Seleccionar Base de Datos CSV" y elegir el archivo `DB COMPLETA.csv`
   - Hacer clic en "Seleccionar Lista de Códigos (.txt)" y elegir el archivo con los códigos
   - Hacer clic en "Seleccionar Carpeta de Imágenes" y elegir la carpeta con las imágenes

4. **Generar catálogo**:
   - Una vez seleccionados todos los archivos, el botón "Generar Catálogo PDF" se habilitará
   - Hacer clic en "Generar Catálogo PDF"
   - Elegir ubicación para guardar el archivo PDF

## Formato del catálogo generado

Cada producto en el catálogo incluye:
- **Imagen**: Fotografía del producto (lado izquierdo)
- **Código**: Código único del producto
- **Descripción**: Nombre y descripción del producto
- **Precio**: Precio del producto

## Ejemplo de uso

1. El programa ya incluye un archivo de ejemplo `codigos_vinos.txt` con códigos de vinos
2. Usar la base de datos `DB COMPLETA.csv` que ya está en el proyecto
3. Seleccionar la carpeta `21 - VINO 750` que contiene las imágenes de los vinos
4. Generar el catálogo

## Solución de problemas

- **"No se encontraron productos con imágenes"**: Verificar que los códigos en el archivo .txt coincidan exactamente con los códigos en la base de datos y que existan las imágenes correspondientes
- **Error al generar PDF**: Verificar que se tengan permisos de escritura en la carpeta de destino
- **Imágenes no se muestran**: Verificar que las imágenes estén en formato JPG y que los nombres coincidan exactamente con los códigos

## Notas técnicas

- El programa filtra automáticamente solo los productos que tienen imágenes disponibles
- Las descripciones largas se truncan automáticamente para ajustarse al espacio disponible
- El formato PDF se optimiza para impresión en tamaño carta
- Se incluyen bordes negros alrededor de cada producto para mejor presentación


