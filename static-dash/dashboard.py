from staticdash import Dashboard, Directory, Page
import plotly.express as px
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# --- 1. Create the Dashboard ---
dashboard = Dashboard("Dashboard using StaticDash")

# --- 2. Page Datos ---
page_intro = Page("intro", "Datos")
page_intro.add_text("""

#Datos: 
| Archivo | Descripción |
|---|---|
|**clientes.csv**| Catálogo de clientes (distribuidores): región, canal y fecha de alta. |
|**productos.csv**| Catálogo de productos: categoría, precio de lista y si está activo.|
|**pedidos.csv**| Encabezado de pedidos: cliente, fecha, estatus, total y fecha de cancelación.|
|**lineas_pedido.csv**| Detalle de cada pedido: producto, cantidad, precio, descuento y monto de la línea. |
""")
dashboard.add_page(page_intro)

# --- 3. Data Overview ---

overview = Page("main", "Datos")
overview.add_text("Data Overview.")

tab1 = Page("clientes", "Clientes")
tab1.add_text("""

#TABLA: CLIENTES
Registros: 200 | Columnas: 5
Filas involucradas en duplicados completos: 0 (0.00%)

##ANÁLISIS POR COLUMNA
1. **customer_id** | Identificador de cliente
   Tipo esperado: cadena nominal | Formato: C####
   Rango: C0001 - C0200
   IDs duplicados: 0 (0.00%)
   Nulos: 0 (0.00%)
2. **customer_name** | Nombre del cliente
   Tipo esperado: cadena nominal
   Longitud: 19 - 27 caracteres
   Nombres duplicados: 0 (0.00%)
   Nulos: 0 (0.00%)
3. **region** | Región
   Tipo esperado: cadena categórica | Catálogo esperado: Sureste, Occidente, Centro, Norte, Sur
   Catálogo observado: Sureste, Occidente, Centro, Norte, SURESTE, Sur, nan, NORTE
   Nulos: 5 **(2.50%)**
4. **channel** | Canal de distribución
   Tipo esperado: cadena categórica
   Catálogo: Conveniencia, Foodservice, Mayorista, Autoservicio
   Nulos: 0 (0.00%)
5. **signup_date** | Fecha de registro
   Tipo esperado: fecha | Formato: YYYY-MM-DD
   Fechas con formato inconsistente: 0 (0.00%)
   Rango: 2022-01-03 00:00:00 - 2024-06-18 00:00:00
   Nulos: 0 (0.00%)

##SUPUESTOS DE TRABAJO
1. normalizar region a Title Case antes de comparar o agrupar.
2. imputar nulos de region como 'No Especificada' solo en la capa analítica; no inferirla a partir del nombre ni sobrescribir el dato crudo.

""")

tab2 = Page("productos", "Productos")
tab2.add_text("""

#TABLA: PRODUCTOS
Registros: 40 | Columnas: 5
Filas involucradas en duplicados completos: 0 (0.00%)

##ANÁLISIS POR COLUMNA
1. **product_id** | Identificador de producto
   Tipo esperado: cadena nominal | Formato: P###
   Rango: P001 - P040
   IDs duplicados: 0 (0.00%)
   Nulos: 0 (0.00%)
2. **product_name** | Nombre del producto
   Tipo esperado: cadena nominal
   Longitud: 11 - 29 caracteres
   Nombres duplicados: 0 (0.00%)
   Nulos: 0 (0.00%)
3. **category** | Categoría
   Tipo esperado: cadena categórica
   Catálogo: Yogurt Griego, Yogurt Bebible, Creamer, Leche de Avena, Yogurt Kids, Yogurt Alto Proteina, Queso Crema, Otros
   Nulos: 0 (0.00%)
4. **unit_price** | Precio unitario
   Tipo esperado: decimal | divisa MXN
   Rango: $13.86 - $53.42
   Precios no numéricos: 0 (0.00%)
   Nulos: 0 (0.00%)
5. **is_active** | Indicador de producto activo
   Tipo esperado: entero | booleano
   Catálogo: 0, 1
   Nulos: 0 (0.00%)

##SUPUESTOS DE TRABAJO
3. Considerar unit_price expresado en moneda nacional mexicana (MXN).
4. Interpretar is_active=1 como activo y 0 como inactivo.

""")

tab3 = Page("pedidos", "Pedidos")
tab3.add_text("""

#TABLA: PEDIDOS
Registros: 5100 | Columnas: 6
Filas involucradas en duplicados completos: 200 (3.92%)
Filas con order_id duplicado: 200 (3.92%)
Filas excedentes si se conserva un pedido por ID: 100 (1.96%)

##ANÁLISIS POR COLUMNA
1. **order_id** | Identificador de pedido
   Tipo esperado: cadena nominal | Formato: O#####
   Rango: O00001 - O05000
   IDs duplicados: 200 (3.92%)
   Nulos: 0 (0.00%)
2. **customer_id** | Referencia al cliente
   Tipo esperado: cadena nominal | Formato: C####
   Rango observado: C0001 - C0998
   Referencias a clientes inexistentes: 20 (0.39%)
   IDs distintos sin coincidencia: 19
   Ejemplos de IDs huérfanos (máximo 20): ['C0903', 'C0920', 'C0924', 'C0925', 'C0926', 'C0934', 'C0942', 'C0943', 'C0945', 'C0961', 'C0967', 'C0968', 'C0971', 'C0972', 'C0974', 'C0983', 'C0988', 'C0992', 'C0998']
   Nulos: 30 (0.59%)
3. **order_date** | Fecha del pedido
   Tipo esperado: fecha | Formato: YYYY-MM-DD
   Fechas con formato inconsistente: 60 (1.18%)
   Rango: 2024-01-01 00:00:00 - 2025-09-30 00:00:00
   Nulos: 0 (0.00%)
4. **status** | Estatus del pedido
   Tipo esperado: cadena categórica
   Catálogo: Entregado, Cancelado, Devuelto
   Nulos: 0 (0.00%)
5. **order_total** | Importe total del pedido
   Tipo esperado: decimal | divisa MXN
   Rango: $77.71 - $20715.01
   Nulos: 0 (0.00%)
6. **cancel_date** | Fecha de cancelación
   Tipo esperado: fecha | Formato: YYYY-MM-DD
   Fechas con formato inconsistente: 0 (0.00%)
   Rango: 2024-01-03 00:00:00 - 2025-10-01 00:00:00
   Pedidos cancelados: 318 (6.24%)
   Nulos (pedidos sin fecha de cancelación): 4782 (93.76%)

###SUPUESTOS DE TRABAJO
5. Conservar pedidos sin customer_id porque contienen información financiera; enviarlos a cuarentena con motivo y fecha de detección. No confundirlos con IDs no nulos que no existen en clientes, que también requieren revisión.
6. Intentar una segunda conversión de order_date con formato explícito dd/mm/yyyy cuando falle YYYY-MM-DD. No usar inferencia ambigua de día/mes; conservar y reportar los valores que sigan sin parsearse.
7. Interpretar cancel_date nulo como pedido no cancelado.

""")

tab4 = Page("lineas_pedido", "Lineas de pedido")
tab4.add_text("""

#TABLA: LÍNEAS DE PEDIDO
Registros: 16557 | Columnas: 7
Filas involucradas en duplicados completos: 0 (0.00%)
Filas con line_id duplicado: 0 (0.00%)

##ANÁLISIS POR COLUMNA
1. **line_id** | Identificador único de línea
   Tipo esperado: cadena nominal | Formato: L######
   Rango: L000001 - L016557
   IDs duplicados: 0 (0.00%)
   Nulos: 0 (0.00%)
2. **order_id** | Referencia al pedido
   Tipo esperado: cadena nominal | Formato: O#####
   Pedidos relacionados: 5000
   Referencias a pedidos inexistentes: 0 (0.00%)
   IDs distintos sin coincidencia: 0 
   Nulos: 0 (0.00%)
3. **product_id** | Referencia al producto
   Tipo esperado: cadena nominal | Formato: P###
   Rango observado: P001 - P099
   Productos relacionados: 50
   Referencias a productos inexistentes: 25 (0.15%)
   IDs distintos sin coincidencia: 10
   Ejemplos de IDs huérfanos (máximo 20): ['P090', 'P091', 'P092', 'P093', 'P094', 'P095', 'P096', 'P097', 'P098', 'P099']
   Nulos: 0 (0.00%)
4. **quantity** | Cantidad de unidades
   Tipo esperado: entero positivo
   Rango: -10 - 120
   Valores no positivos: 15 (0.09%)
   Nulos: 0 (0.00%)
5. **unit_price** | Precio unitario
   Tipo esperado: decimal | divisa MXN
   Rango: $13.86 - $53.42
   Valores negativos: 0 (0.00%)
   Nulos: 0 (0.00%)
6. **discount_pct** | Descuento aplicado
   Tipo esperado: decimal entre 0 y 1
   Rango: 0.00 - 0.10
   Valores fuera de [0, 1]: 0 (0.00%)
   Nulos: 0 (0.00%)
7. **line_amount** | Importe neto de la línea
   Tipo esperado: decimal | divisa MXN
   Rango: $66.26 - $6410.40
   Validación: quantity * unit_price * (1 - discount_pct), redondeado a 2 decimales
   Importes que no coinciden con el cálculo: 15 (0.09%)
   Nulos: 0 (0.00%)

##SUPUESTOS DE TRABAJO
8. Tratar line_id como identificador de línea. Ante duplicados, preservar filas originales y resolver con trazabilidad; no deduplicar por similitud de producto/cantidad.
9. Mantener order_id y product_id huérfanos en cuarentena; no borrar líneas ni inventar claves de reemplazo. La ausencia de una referencia no demuestra por sí sola que la línea sea inválida.
10. quantity positiva es la regla provisional. Los valores cero o negativos podrían ser errores u omisiones; enviar a cuarentena
11. Conservar line_amount como valor fuente y reportar discrepancias con quantity * unit_price * (1 - discount_pct).
12. Los registros de linea que presenten un desajuste se envian a cuarentena.

""")

overview.add_subpage(tab1)
overview.add_subpage(tab2)
overview.add_subpage(tab3)
overview.add_subpage(tab4)

dashboard.add_page(overview)



dashboard.publish(output_dir="../output-staticdash")
