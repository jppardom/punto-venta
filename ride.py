from tkinter import *
from tkinter import ttk
from conexion import conexion
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.platypus import Table, TableStyle
from reportlab.lib.units import cm
import os
import subprocess
import sys


class ride:
    def __init__ (self, ventana):
        
        self.ventanaRide = Toplevel(ventana)
        self.ventanaRide.geometry('800x400')
        self.ventanaRide.title("Ride")
        self.ventanaRide.focus_set()
        self.ventanaRide.grab_set()
        self.ventanaRide.transient(master=ventana)
        #Variables globales
        self.width, self.height = A4

        self.contenedor = LabelFrame(self.ventanaRide, text="Historial de Facturas")
        self.contenedor.grid(column=0, row=0, padx=5,pady=5)

        #popup nenu
        self.popup = Menu(self.contenedor, tearoff=0)
        self.popup.add_command(label="VER RIDE", command=self.generarPdf)
        

        def do_popup(event):
            # display the popup menu
            try:
                self.popup.tk_popup(event.x_root, event.y_root, 0)
            finally:
                # make sure to release the grab (Tk 8.0a1 only)
                self.popup.grab_release()

        self.tableRide = ttk.Treeview(self.contenedor, height=10, columns=('cedula', 'nombre', 'idFactura', 'fecha', 'subtotal', 'iva', 'total'), show="headings")
        self.tableRide.grid(column=0, row=1, padx=5, pady=5, columnspan=7)
        self.tableRide.heading('cedula', text='Cédula del cliente')
        self.tableRide.column('cedula', width=100, anchor=CENTER)
        self.tableRide.heading('nombre', text='Nombres del cliente')
        self.tableRide.column('nombre', width=150, anchor=CENTER)
        self.tableRide.heading('idFactura', text='Número Factura')
        self.tableRide.column('idFactura', width=100,anchor=CENTER)
        self.tableRide.heading('fecha', text='Fecha')
        self.tableRide.column('fecha', width=100,anchor=CENTER)
        self.tableRide.heading('subtotal', text='Subtotal')
        self.tableRide.column('subtotal', width=100,anchor=CENTER)
        self.tableRide.heading('iva', text='IVA')
        self.tableRide.column('iva', width=100,anchor=CENTER)
        self.tableRide.heading('total', text='Total')
        self.tableRide.column('total', width=100,anchor=CENTER)
        self.tableRide.bind("<Button-3>", do_popup)

        self.cargarRide()
    
    def cargarRide (self):
        sql = "SELECT c.cedula, CONCAT(c.nombre, ' ', c.apellido), f.id, f.fecha, f.valor, f.iva, f.total FROM clientes c, factura f WHERE c.id=f.id_clientes"
        dataRide = conexion.ejecutar_consultas(sql, ())
        self.tableRide.delete(*self.tableRide.get_children())
        for row in dataRide:
            self.tableRide.insert('', 'end', values=row)

    def generarPdf (self):
        item = self.tableRide.selection()[0]
        self.id = self.tableRide.item(item, 'values')[2]

        #consulta sql Factura
        sql = "SELECT c.cedula, CONCAT(c.nombre, ' ', c.apellido), c.direccion, c.telefono, c.correo,f.id, f.fecha, f.valor, f.iva, f.total FROM clientes c, factura f WHERE c.id=f.id_clientes AND f.id = ?"
        parametro = (self.id,)
        dataFactura = conexion.ejecutar_consultas(sql, parametro)

        #consulta sql para el detalle de facturas
        sql = "SELECT df.cantidad, df.v_unitario, df.v_total, p.nombre FROM detalle_factura df, productos p WHERE p.id=df.id_productos AND df.id_facturas = ?"
        dataDetalleFactura = conexion.ejecutar_consultas(sql, parametro)
        
        #Generar PDF
        
        nombrePath = f'Factura_000-000-00{dataFactura[0][5]}.pdf'
        c = canvas.Canvas(nombrePath, pagesize=A4)

        #Encabezado de la factura
        self.crearEncabezado(c, dataFactura)

        #Información del cliente
        self.infoCliente(c, dataFactura)

        #Detalle de los productos 
        self.detalleProductos (c, dataDetalleFactura)

        #Totales
        self.totales(c, dataFactura)

        c.save()
        print ("Factura generada con éxito")

        self.abrir_pdf(nombrePath)
    
    #Encabezado de la factura
    def crearEncabezado (self, c, dataFactura):
        c.setFont("Helvetica-Bold", 18)
        c.drawString(50, self.height - 50, "SISTEMA PUNTO DE VENTA")

        c.setFont("Helvetica", 12)
        c.drawString(400, self.height - 50, f"N° Factura: 000-000-00{dataFactura[0][5]}")

        c.drawString(400, self.height - 70, f"Fecha: {dataFactura[0][6]}")
        c.line(50, self.height - 80, self.width - 50, self.height - 80)

    #Información del cliente
    def infoCliente(self, c, dataFactura):
        c.setFont("Helvetica-Bold", 14)
        c.drawString(50, self.height - 110, "Información del Cliente:")

        c.setFont("Helvetica", 12)
        c.drawString(50, self.height - 130, f"Cédula: {dataFactura[0][0]}")
        c.drawString(50, self.height - 150, f"Nombre: {dataFactura[0][1]}")
        c.drawString(50, self.height - 170, f"Dirección: {dataFactura[0][2]}")
        c.drawString(50, self.height - 190, f"Teléfono: {dataFactura[0][3]}")
        c.drawString(50, self.height - 210, f"Correo: {dataFactura[0][4]}")
        c.line(50, self.height - 215, self.width - 50, self.height - 215)

    #Detalle de los productos 
    def detalleProductos (self, c, dataDetalleFactura):
        data = [['Cantidad', 'Descripción', 'Precio Unitario', 'Precio Total']]
        for detalle in dataDetalleFactura:
            data.append([detalle[0], detalle[3], f"${detalle[1]:.2f}", f"${detalle[2]:.2f}"])
        
        #Crear la tabla
        table = Table (data, colWidths=[3*cm, 8*cm, 4*cm, 4*cm])

        #Estilo de la tabla
        table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.grey),
            ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
            ('FONTSIZE', (0,0), (-1,0), 12),
            ('BOTTOMPADDING', (0,0), (-1,0), 12),
            ('BACKGROUND', (0,1), (-1,-1), colors.beige),
            ('GRID', (0,0), (-1,-1), 1, colors.black),
        ]))

        table.wrapOn(c, self.width, self.height)
        table.drawOn(c, 50, self.height - 300)

    #Totales
    def totales(self, c, dataFactura):
       y_posicion = self.height - 300

       c.setFont("Helvetica-Bold", 12)
       c.drawString(400, y_posicion - 20, f"Subtotal: ${dataFactura[0][7]:.2f}")
       c.drawString(400, y_posicion - 40, f"IVA: ${dataFactura[0][8]:.2f}")
       c.drawString(400, y_posicion - 60, f"Total: ${dataFactura[0][9]:.2f}")
     

    def abrir_pdf(self, ruta_pdf):
        if not os.path.exists(ruta_pdf):
            print(f"Error: El archivo {ruta_pdf} no existe.")
            return

        try:
            if sys.platform == "win32":
                os.startfile(ruta_pdf)  # Windows
            elif sys.platform == "darwin":
                subprocess.run(["open", ruta_pdf])  # macOS
            else:
                subprocess.run(["xdg-open", ruta_pdf])  # Linux
        except Exception as e:
            print(f"No se pudo abrir el PDF: {e}")