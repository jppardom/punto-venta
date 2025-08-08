from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from conexion import conexion

class productos:
    def __init__(self, ventana):
        self.ventanaProductos = Toplevel(ventana)
        self.ventanaProductos.geometry('1100x650+12+12')
        self.ventanaProductos.focus_set()
        self.ventanaProductos.grab_set()
        self.ventanaProductos.transient(master=ventana)
        #Frame contenido
        self.frameContenido = LabelFrame(self.ventanaProductos, text="DETALLE DE PRODUCTOS")
        self.frameContenido.config(font=('Comic Sans MS', 12))
        self.frameContenido.grid(column=0, row=0, padx=3, pady=3, columnspan=4)

        #Nombre del Producto
        self.lblNombre = Label(self.frameContenido, text="Nombre:")
        self.lblNombre.config(font=('Comic Sans MS', 12))
        self.lblNombre.grid(column=0, row=1, padx=3, pady=3)
        self.txtNombre = Entry(self.frameContenido)
        self.txtNombre.config(font=('Comic Sans MS', 12))
        self.txtNombre.grid(column=1, row=1, padx=3, pady=3, columnspan=4)

        #Precio
        self.lblPrecio = Label(self.frameContenido, text="Precio:")
        self.lblPrecio.config(font=('Comic Sans MS', 12))
        self.lblPrecio.grid(column=0, row=2, padx=3, pady=3)
        self.txtPrecio = Entry(self.frameContenido)
        self.txtPrecio.config(font=('Comic Sans MS', 12))
        self.txtPrecio.grid(column=1, row=2, padx=3, pady=3)

        #Stock
        self.lblStock = Label(self.frameContenido, text="Stock:")
        self.lblStock.config(font=('Comic Sans MS', 12))
        self.lblStock.grid(column=2, row=2, padx=3, pady=3)
        self.txtStock = Entry(self.frameContenido)
        self.txtStock.config(font=('Comic Sans MS', 12))
        self.txtStock.grid(column=3, row=2, padx=3, pady=3)

        #Frame botones
        self.frameBotones = LabelFrame(self.ventanaProductos, text="FUNCIONALIDAD")
        self.frameBotones.config(font=('Comic Sans MS', 12))
        self.frameBotones.grid(column=4, row=0, padx=3, pady=3,)

        #Botones
        self.btnNuevo = Button(self.frameBotones, text="Nuevo", command=self.debloquer_guardar)
        self.btnNuevo.config(font=('Comic Sans MS', 12))
        self.btnNuevo.grid(column=4,row=0, padx=3, pady=3, sticky=N+S+W+E)

        self.btnGuardar = Button(self.frameBotones, text="Guardar", command=self.guardar)
        self.btnGuardar.config(font=('Comic Sans MS', 12))
        self.btnGuardar.grid(column=4,row=1, padx=3, pady=3, sticky=N+S+W+E)

        self.btnActualizar = Button(self.frameBotones, text="Actualizar", command=lambda: self.actualizar(self.id))
        self.btnActualizar.config(font=('Comic Sans MS', 12))
        self.btnActualizar.grid(column=4,row=2, padx=3, pady=3, sticky=N+S+W+E)

        self.btnCancelar = Button(self.frameBotones, text="Cancelar", command=self.limpiar)
        self.btnCancelar.config(font=('Comic Sans MS', 12))
        self.btnCancelar.grid(column=4,row=3, padx=3, pady=3, sticky=N+S+W+E)

        #Contenedor de tabla
        self.frameDatos = LabelFrame(self.ventanaProductos, text="DATOS DE LOS PRODUCTOS")
        self.frameDatos.config(font=('Comic Sans MS', 12))
        self.frameDatos.grid(column=0, row=4, padx=3, pady=3,columnspan=8)

        #popup nenu
        self.popup = Menu(self.ventanaProductos, tearoff=0)
        self.popup.add_command(label="EDITAR", command=self.editar)
        self.popup.add_command(label="ELIMINAR", command=lambda: self.eliminar(self.id))

        def do_popup(event):
            # display the popup menu
            try:
                self.popup.tk_popup(event.x_root, event.y_root, 0)
            finally:
                # make sure to release the grab (Tk 8.0a1 only)
                self.popup.grab_release()


        #Tabla para cargar clintes 
        self.data = ttk.Treeview(self.frameDatos, height=10, columns=('id', 'nombre', 'precio', 'stock'), show="headings")
        self.data.grid(column=0, row=4, padx=3, pady=3, columnspan=4)
        self.data.heading("id", text = 'ID', anchor = CENTER)
        self.data.column("id", width=40)
        self.data.heading("nombre", text = 'NOMBRE PRODUCTO', anchor = CENTER)
        self.data.column("nombre", width=150)
        self.data.heading("precio", text = 'PRECIO', anchor = CENTER)
        self.data.column("precio", width=70)
        self.data.heading("stock", text = 'STOCK', anchor = CENTER)
        self.data.column("stock", width=80)
        self.data.bind("<Button-3>", do_popup)
        

        self.limpiar()
        self.cargar()
        self.id = 0

    #Función para bloquer widget
    def bloquear(self):
        self.txtNombre.config(state='disabled') 
        self.txtPrecio.config(state='disabled')
        self.txtStock.config(state='disabled')
        self.btnGuardar.config(state='disabled')
        self.btnActualizar.config(state='disabled')
        self.btnCancelar.config(state='disabled')
        self.btnNuevo.config(state='normal')
    
    #Funicion para desbloquear para guardar datos 
    def debloquer_guardar(self):
        self.txtNombre.config(state='normal')
        self.txtPrecio.config(state='normal')
        self.txtStock.config(state='normal')
        self.btnGuardar.config(state='normal')
        self.btnActualizar.config(state='disabled')
        self.btnCancelar.config(state='normal')
        self.btnNuevo.config(state='disabled')


    def bloquear_actualizar(self):  
        self.txtNombre.config(state='normal') 
        self.txtPrecio.config(state='normal')
        self.txtStock.config(state='normal')
        self.btnGuardar.config(state='disabled')
        self.btnActualizar.config(state='normal')
        self.btnCancelar.config(state='normal')
        self.btnNuevo.config(state='disabled') 
    
    #Función para limpiar el formulario
    def limpiar (self):
        self.txtNombre.delete(0, 'end')
        self.txtPrecio.delete(0, 'end')
        self.txtStock.delete(0, 'end')
        self.txtNombre.focus()
        self.bloquear()

    #Función para guardar datos de clientes
    def guardar (self):
        if  self.txtNombre.get()!="" and self.txtPrecio.get()!="" and self.txtStock.get()!="":
           self.sql = 'INSERT INTO productos (nombre, precio, stock) VALUES (?,?,?)'
           self.parametros = (self.txtNombre.get(), self.txtPrecio.get(), self.txtStock.get())
           if conexion.ejecutar_consultas(self.sql, self.parametros):
               messagebox.showinfo(message="Datos del productos guardados con éxito", title='Cientes')
               self.limpiar()
               self.cargar()
           else:
               messagebox.showerror(message='Los datos del productos no se pueden guardar', title="cliente")
        else:
            messagebox.showwarning(message='El formularo posee campos obligatorios', title='Mensaje')

    #Función para cargar los datos de los productos
    def cargar(self):
        self.data.delete(*self.data.get_children())
        sql = "SELECT * FROM productos"
        data = conexion.ejecutar_consultas(sql)
        for row in data:
            self.data.insert('', 'end', values=row)
        self.bloquear()

    #Función para editar los datos de los productos
    def editar(self):
        try:
            self.bloquear_actualizar()  
            self.limpiar
            item = self.data.selection()[0]
            self.id = self.data.item(item, 'values')[0]
            nombre = self.data.item(item, 'values')[1]
            precio = self.data.item(item, 'values')[2]
            stock = self.data.item(item, 'values')[3]

            self.txtNombre.delete(0, 'end')
            self.txtNombre.insert(0, nombre)
            self.txtPrecio.delete(0, 'end')
            self.txtPrecio.insert(0, precio)
            self.txtStock.delete(0, 'end')
            self.txtStock.insert(0, stock)

            
        except IndexError:
            messagebox.showwarning(message='Seleccione un producto para editar', title='Mensaje')
            
    #Función para actualizar los datos de los productos
    def actualizar(self, id):
        if self.txtNombre.get()!="" and self.txtPrecio.get()!="" and self.txtStock.get()!="":
            sql = 'UPDATE productos SET nombre=?, precio=?, stock=? WHERE id=?'
            parametros = (self.txtNombre.get(), self.txtPrecio.get(), self.txtStock.get(), id)
            if conexion.ejecutar_consultas(sql, parametros):
                messagebox.showinfo(message="Datos del producto actualizados con éxito", title='Productos')
                self.limpiar()
                self.cargar()
            else:
                messagebox.showerror(message='Los datos del producto no se pueden actualizar', title="Productos")
        else:
            messagebox.showwarning(message='El formularo posee campos obligatorios', title='Mensaje')
    
    #Función para eliminar los datos de los productos
    def eliminar(self, id):
        try:
            item = self.data.selection()[0]
            id = self.data.item(item, 'values')[0]
            sql = 'DELETE FROM productos WHERE id=?'
            parametros = (id,)
            if conexion.ejecutar_consultas(sql, parametros):
                messagebox.showinfo(message="Datos del producto eliminados con éxito", title='Productos')
                self.limpiar()
                self.cargar()
            else:
                messagebox.showerror(message='Los datos del producto no se pueden eliminar', title="Productos")
        except IndexError:
            messagebox.showwarning(message='Seleccione un producto para eliminar', title='Mensaje')