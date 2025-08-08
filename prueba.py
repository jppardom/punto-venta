import sqlite3
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.units import inch, cm
from reportlab.platypus import Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_RIGHT, TA_LEFT

class GeneradorFacturaPDF:
    def __init__(self, db_path):
        self.db_path = db_path
        self.width, self.height = A4
        
    def obtener_datos_factura(self, factura_id):
        """Obtener todos los datos de la factura y sus detalles"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Obtener datos de la factura principal
        cursor.execute("""
            SELECT f.id, f.fecha, f.valor, f.iva, f.total, 
                   c.nombre, c.direccion, c.telefono, c.correo
            FROM factura f
            INNER JOIN clientes c ON f.id_clientes = c.id
            WHERE f.id = ?
        """, (factura_id,))
        
        factura_data = cursor.fetchone()
        
        # Obtener detalles de la factura
        cursor.execute("""
            SELECT df.cantidad, df.v_unitario, df.v_total,
                   p.nombre
            FROM detalle_factura df
            LEFT JOIN productos p ON df.id_productos = p.id
            WHERE df.id_facturas = ?
        """, (factura_id,))
        
        detalles_data = cursor.fetchall()
        
        conn.close()
        
        return factura_data, detalles_data
    
    def crear_factura_pdf(self, factura_id, output_path="factura.pdf"):
        """Crear PDF de la factura"""
        # Obtener datos
        factura_data, detalles_data = self.obtener_datos_factura(factura_id)
        
        if not factura_data:
            raise ValueError(f"No se encontró la factura con ID: {factura_id}")
        
        # Crear PDF
        c = canvas.Canvas(output_path, pagesize=A4)
        c.setFont("Helvetica", 12)
        
        # Encabezado de la factura
        self._dibujar_encabezado(c, factura_data)
        
        # Información del cliente
        self._dibujar_info_cliente(c, factura_data)
        
        # Tabla de productos
        self._dibujar_tabla_productos(c, detalles_data)
        
        # Totales
        self._dibujar_totales(c, factura_data)
        
        # Pie de página
        self._dibujar_pie_pagina(c)
        
        c.save()
        print(f"Factura generada exitosamente: {output_path}")
    
    def _dibujar_encabezado(self, c, factura_data):
        """Dibujar encabezado de la factura"""
        # Título
        c.setFont("Helvetica-Bold", 20)
        c.drawString(50, self.height - 50, "FACTURA")
        
        # Número de factura
        c.setFont("Helvetica", 12)
        c.drawString(400, self.height - 50, f"N° Factura: {factura_data[0]}")
        
        # Fecha
        c.drawString(400, self.height - 70, f"Fecha: {factura_data[1]}")
        
        # Línea separadora
        c.line(50, self.height - 80, self.width - 50, self.height - 80)
    
    def _dibujar_info_cliente(self, c, factura_data):
        """Dibujar información del cliente"""
        c.setFont("Helvetica-Bold", 12)
        c.drawString(50, self.height - 110, "Información del Cliente:")
        
        c.setFont("Helvetica", 10)
        c.drawString(50, self.height - 130, f"Nombre: {factura_data[5] or 'N/A'}")
        c.drawString(50, self.height - 145, f"Dirección: {factura_data[6] or 'N/A'}")
        c.drawString(50, self.height - 160, f"Teléfono: {factura_data[7] or 'N/A'}")
        c.drawString(50, self.height - 175, f"Email: {factura_data[8] or 'N/A'}")
        
        # Línea separadora
        c.line(50, self.height - 185, self.width - 50, self.height - 185)
    
    def _dibujar_tabla_productos(self, c, detalles_data):
        """Dibujar tabla de productos"""
        # Datos para la tabla
        data = [['Cant.', 'Descripción', 'Precio Unit.', 'Total']]
        
        for detalle in detalles_data:
            data.append([
                str(detalle[0]),  # cantidad
                detalle[4] or detalle[3],  # descripción o nombre
                f"${detalle[1]:,.2f}",  # precio unitario
                f"${detalle[2]:,.2f}"   # total
            ])
        
        # Crear tabla
        table = Table(data, colWidths=[1.5*cm, 10*cm, 3*cm, 3*cm])
        
        # Estilo de la tabla
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('ALIGN', (2, 1), (3, -1), 'RIGHT'),  # Alinear precios a la derecha
        ]))
        
        # Dibujar tabla en el PDF
        table.wrapOn(c, self.width, self.height)
        table.drawOn(c, 50, self.height - 350)
    
    def _dibujar_totales(self, c, factura_data):
        """Dibujar totales de la factura"""
        y_position = self.height - 380
        
        # Subtotal
        c.setFont("Helvetica", 10)
        c.drawString(self.width - 150, y_position, "Subtotal:")
        c.drawString(self.width - 80, y_position, f"${factura_data[2]:,.2f}")
        
        # IVA
        c.drawString(self.width - 150, y_position - 20, "IVA:")
        c.drawString(self.width - 80, y_position - 20, f"${factura_data[3]:,.2f}")
        
        # Línea separadora
        c.line(self.width - 150, y_position - 30, self.width - 50, y_position - 30)
        
        # Total
        c.setFont("Helvetica-Bold", 12)
        c.drawString(self.width - 150, y_position - 45, "TOTAL:")
        c.drawString(self.width - 80, y_position - 45, f"${factura_data[4]:,.2f}")
    
    def _dibujar_pie_pagina(self, c):
        """Dibujar pie de página"""
        c.setFont("Helvetica", 8)
        c.drawString(50, 50, "Gracias por su compra")
        c.drawString(50, 35, "Esta factura fue generada automáticamente")
        
        # Línea del pie
        c.line(50, 60, self.width - 50, 60)

# Función para generar factura
def generar_factura(db_path, factura_id, output_path=None):
    """
    Generar PDF de factura
    
    Args:
        db_path (str): Ruta a la base de datos SQLite
        factura_id (int): ID de la factura a generar
        output_path (str): Ruta del archivo de salida (opcional)
    """
    if output_path is None:
        output_path = f"factura_{factura_id}.pdf"
    
    try:
        generador = GeneradorFacturaPDF(db_path)
        generador.crear_factura_pdf(factura_id, output_path)
        return output_path
    except Exception as e:
        print(f"Error al generar factura: {e}")
        return None

# Ejemplo de uso
if __name__ == "__main__":
    # Ruta a tu base de datos
    db_path = "tienda.db"  # Cambia esto por la ruta correcta
    
    # Generar factura con ID 1
    factura_id = 1
    archivo_pdf = generar_factura(db_path, factura_id)
    
    if archivo_pdf:
        print(f"Factura guardada como: {archivo_pdf}")
    else:
        print("No se pudo generar la factura")