from tkinter import *
from tkinter import messagebox, simpledialog
from conexion import conexion
from tkinter import ttk
from datetime import datetime

class facturacion:
    def __init__ (self, ventana):
        self.ventanaFacturacion = Toplevel(ventana)
        self.ventanaFacturacion.geometry('1100x650+12+12')
        self.ventanaFacturacion.focus_set()
        self.ventanaFacturacion.grab_set()
        self.ventanaFacturacion.transient(master=ventana)
        self.ventanaFacturacion.title("Mídulo de Facturación")

        #Frame contenido
        self.frameContenido = LabelFrame(self.ventanaFacturacion, text="Datos de cliente")
        self.frameContenido.grid(column=0, row=0, padx=3, pady=3)

        #Datos del cliente
        Label(self.frameContenido, text="Ingrese la cédula:").grid(row=0, column=0, padx=3, pady=3, columnspan=3)
        self.txtCedula = Entry(self.frameContenido)
        self.txtCedula.grid(row=0, column=1, padx=3, pady=3)
        self.bntBuscar = Button(self.frameContenido, text="Buscar", command=lambda: self.buscar_cliente(self.txtCedula.get()))
        self.bntBuscar.grid(row=0, column=2, padx=3, pady=3)

        self.contenedorCliente = LabelFrame(self.ventanaFacturacion, text="Datos del cliente")
        self.contenedorCliente.grid(column=0, row=1, padx=3, pady=3, columnspan=3)

        self.lblCliente = Label(self.contenedorCliente, text="")
        self.lblCliente.grid(row=2, column=1, padx=5, pady=5)

        self.contenedorProductos = LabelFrame(self.ventanaFacturacion, text="Lista de productos")
        self.contenedorProductos.grid(column=0, row=3, padx=3, pady=3, columnspan=4)

        #popup nenu
        self.popup = Menu(self.contenedorProductos, tearoff=0)
        self.popup.add_command(label="CARGAR PRODUCTO", command=self.cargar_producto)
        

        def do_popup(event):
            # display the popup menu
            try:
                self.popup.tk_popup(event.x_root, event.y_root, 0)
            finally:
                # make sure to release the grab (Tk 8.0a1 only)
                self.popup.grab_release()


        #Tabla para cargar productos 
        self.dataProductos = ttk.Treeview(self.contenedorProductos, height=10, columns=('id', 'nombre', 'precio', 'stock'), show="headings")
        self.dataProductos.grid(column=0, row=4, padx=3, pady=3, columnspan=4)
        self.dataProductos.heading("id", text = 'ID', anchor = CENTER)
        self.dataProductos.column("id", width=40)
        self.dataProductos.heading("nombre", text = 'NOMBRE PRODUCTO', anchor = CENTER)
        self.dataProductos.column("nombre", width=150)
        self.dataProductos.heading("precio", text = 'PRECIO', anchor = CENTER)
        self.dataProductos.column("precio", width=70)
        self.dataProductos.heading("stock", text = 'STOCK', anchor = CENTER)
        self.dataProductos.column("stock", width=80)
        self.dataProductos.bind("<Button-3>", do_popup)



        #Contenedor de tabla para vetas
        self.contendorVentas = LabelFrame(self.ventanaFacturacion, text="Ventas de productos")
        self.contendorVentas.grid(column=4, row=1, padx=3, pady=3, columnspan=5, rowspan=7)

        #Tabla para cargar ventas
        self.dataVentas = ttk.Treeview(self.contendorVentas, height=10, columns=('id', "Cantidad", "Descripcion", "P. Unitario", "P. Total"), show="headings")
        self.dataVentas.grid(column=0, row=4, padx=3, pady=3, columnspan=5)
        self.dataVentas.heading("id", text = 'ID', anchor = CENTER)
        self.dataVentas.column("id", width=0, minwidth=0)
        self.dataVentas.heading("Cantidad", text = 'CANTIDAD', anchor = CENTER)
        self.dataVentas.column("Cantidad", width=70)
        self.dataVentas.heading("Descripcion", text = 'DESCRIPCIÓN', anchor = CENTER)
        self.dataVentas.column("Descripcion", width=200)
        self.dataVentas.heading("P. Unitario", text = 'P. UNITARIO', anchor = CENTER)
        self.dataVentas.column("P. Unitario", width=80)
        self.dataVentas.heading("P. Total", text = 'P. TOTAL', anchor = CENTER)
        self.dataVentas.column("P. Total", width=70)

        self.lblTotal = Label(self.contendorVentas, text="Total: $0.00")
        self.lblTotal.grid(column=4, row=5, padx=3, pady=3, columnspan=4)

        self.lblIva = Label(self.contendorVentas, text="IVA: $0.00")
        self.lblIva.grid(column=4, row=6, padx=3, pady=3, columnspan=4)

        self.lblTotalFinal = Label(self.contendorVentas, text="Total Final: $0.00")
        self.lblTotalFinal.grid(column=4, row=7, padx=3, pady=3, columnspan=4)

        self.total = self.iva = self.totalFinal = 0.00

        self.btnGeneraFactura = Button(self.contendorVentas, text="Generar Factura", command=self.generar_factura)
        self.btnGeneraFactura.grid(column=2, row=8, padx=3, pady=3, columnspan=4)
        

 

    def buscar_cliente(self, cedula):
        sql = "SELECT * FROM clientes WHERE cedula=?"
        parametros = (cedula,)
        data = conexion.ejecutar_consultas(sql, parametros)
        if data:
            self.idCliente = data[0][0]
            cliente = f"Nombres: {data[0][2]} {data[0][3]} \n" + \
                      f"Dirección: {data[0][5]} \n" + \
                      f"Teléfono: {data[0][7]} \n" + \
                      f"Correo: {data[0][6]} \n" + \
                      f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}"
            self.lblCliente.config (text=cliente)
            self.txtCedula.config(state='disabled')
            self.bntBuscar.config(state='disabled')
            self.cargar()
            return cliente
        else:
            messagebox.showerror(title="Error", message="Cliente no encontrado")
            self.txtCedula.delete(0, END)
            self.txtCedula.focus()
            return None
        
    #Función para cargar los datos de los productos
    def cargar(self):
        self.dataProductos.delete(*self.dataProductos.get_children())
        sql = "SELECT * FROM productos"
        data = conexion.ejecutar_consultas(sql)
        for row in data:
            self.dataProductos.insert('', 'end', values=row)
        
    #Función para cargar el producto seleccionado
    def cargar_producto(self):
        cantidad = simpledialog.askinteger("Cantidad", "Ingrese la cantidad del producto a comprar:")
        item = self.dataProductos.selection()
        if cantidad <= int (self.dataProductos.item(item, 'values')[3]):
            pTotal = float(self.dataProductos.item(item, 'values')[2])*float(cantidad)
            self.dataVentas.insert("", "end", values= (self.dataProductos.item(item, 'values')[0],
                                                       cantidad,
                                                       self.dataProductos.item(item, 'values')[1], 
                                                       self.dataProductos.item(item, 'values')[2],
                                                       pTotal

            ) )
            self.total += pTotal
            self.iva = self.total * 0.12
            self.totalFinal = self.total + self.iva
            self.lblTotal.config(text=f"Total: ${self.total:.2f}")
            self.lblIva.config(text=f"IVA: ${self.iva:.2f}")
            self.lblTotalFinal.config(text=f"Total Final: ${self.totalFinal:.2f}")
            

    # Función para generar la factura
    def generar_factura(self):
        # Sentencia sql para guardar datos en la tabla factura
        sql = "INSERT INTO factura (id_clientes, fecha, valor, iva, total) VALUES (?,?,?,?,?)"
        parametros = (self.idCliente, datetime.now().strftime('%d/%m/%Y'), self.total, self.iva, self.totalFinal)
        if conexion.ejecutar_consultas(sql, parametros):
            #Sentencia sql para traer el útimo registro de la tabla factura
            sql = "SELECT id FROM factura ORDER BY id DESC LIMIT 1"
            data = conexion.ejecutar_consultas(sql, ())
            for item in self.dataVentas.get_children():
                valores = self.dataVentas.item(item, "values")
                #Sentencia Sql para gurar los productos vendidos en la tabla detalle_factura
                sql = "INSERT INTO detalle_factura (id_facturas, id_productos, cantidad, v_unitario, v_total) VALUES (?,?,?,?,?)"
                parametros = (data[0][0], int(valores[0]), int(valores[1]), float(valores[3]), float(valores[4]))
                conexion.ejecutar_consultas(sql, parametros)
            messagebox.showinfo("Mensaje de información", "Factura generada con éxito")
            self.limpiar_facturacion()
        else:
            messagebox.showerror("Error...", "No se puede generar la factura")

    #Listar formulario de fatturación
    def limpiar_facturacion (self):
        self.dataVentas.delete(*self.dataVentas.get_children())
        self.total= 0
        self.iva = 0
        self.totalFinal = 0
        self.idCliente = 0
        self.lblTotal.config(text=f"Total: ${self.total:.2f}")
        self.lblIva.config(text=f"IVA: ${self.iva:.2f}")
        self.lblTotalFinal.config(text=f"Total Final: ${self.totalFinal:.2f}")
        self.lblCliente.config(text="")
        self.txtCedula.config(state='normal')
        self.txtCedula.delete(0, END)
        self.bntBuscar.config(state='normal')