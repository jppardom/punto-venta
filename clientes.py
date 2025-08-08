from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from tkcalendar import DateEntry
from conexion import conexion
import datetime

class clientes:
    def __init__(self, ventanaPrincipal):
        self.ventanaClientes = Toplevel(ventanaPrincipal)
        self.ventanaClientes.title("Administración de clientes")
        self.ventanaClientes.geometry("1300x600")
        self.ventanaClientes.focus_set()
        self.ventanaClientes.grab_set()
        self.ventanaClientes.transient(master=ventanaPrincipal)

        self.frmDatos = LabelFrame(self.ventanaClientes, text="Datos del cliente")
        self.frmDatos.grid(row=0, column=0, padx=5, pady=5, sticky="nsew", columnspan=4)
        
        Label(self.frmDatos, text="Cédula: ").grid(row=0, column=0, padx=5, pady=5, columnspan=3)
        self.txtCedula = Entry(self.frmDatos)
        self.txtCedula.grid(row=0, column=1, padx=5, pady=5, columnspan=4)

        Label(self.frmDatos, text="Nombre: ").grid(row=1, column=0, padx=5, pady=5)
        self.txtNombre = Entry(self.frmDatos)
        self.txtNombre.grid(row=1, column=1, padx=5, pady=5)

        Label(self.frmDatos, text="Aplledio: ").grid(row=1, column=2, padx=5, pady=5)
        self.txtApellido = Entry(self.frmDatos)
        self.txtApellido.grid(row=1, column=3, padx=5, pady=5)

        Label(self.frmDatos, text="Gémero: ").grid(row=2, column=0, padx=5, pady=5)
        self.cbxGenero = ttk.Combobox(self.frmDatos, values=["Seleccione", "Masculino", "Femenino"]) 
        self.cbxGenero.grid(row=2, column=1, padx=5, pady=5)
        self.cbxGenero.current(0)

        Label(self.frmDatos, text="Dirección: ").grid(row=2, column=2, padx=5, pady=5) 
        self.txtDireccion = Entry(self.frmDatos)
        self.txtDireccion.grid(row=2, column=3, padx=5, pady=5)

        Label(self.frmDatos, text="Correo: ").grid(row=3, column=0, padx=5, pady=5)
        self.txtCorreo = Entry(self.frmDatos)
        self.txtCorreo.grid(row=3, column=1, padx=5, pady=5) 

        Label(self.frmDatos, text="Teléfono: ").grid(row=3, column=2, padx=5, pady=5)
        self.txtTelefono = Entry(self.frmDatos) 
        self.txtTelefono.grid(row=3, column=3, padx=5, pady=5)

        Label(self.frmDatos, text="Fecha de nacimiento: ").grid(row=4, column=0, padx=5, pady=5, columnspan=3)
        self.txtFechaNacimiento = DateEntry(self.frmDatos, width=15, background='darkblue',foreground='white', borderwidth=2, date_pattern='dd/mm/yyyy')  
        self.txtFechaNacimiento.grid(row=4, column=2, padx=5, pady=5, columnspan=4) 

        self.frmBotones = LabelFrame(self.ventanaClientes, text="Operaciones")
        self.frmBotones.grid(row=0, column=4, padx=5, pady=5, sticky="nsew")

        self.btnNuevo = Button(self.frmBotones, text="Nuevo", width=10, command=self.debloquearComposGuardar)
        self.btnNuevo.grid(row=1, column=4, padx=5, pady=5)

        self.btnGuardar = Button(self.frmBotones, text="Guardar", width=10, command=self.Guardar)
        self.btnGuardar.grid(row=2, column=4, padx=5, pady=5)

        self.btnModificar = Button(self.frmBotones, text="Modificar", width=10, command=lambda:self.modificar(self.idClientes))
        self.btnModificar.grid(row=3, column=4, padx=5, pady=5)

        self.btnCancelar = Button(self.frmBotones, text="Cancelar", width=10, command=self.bloquearCompos)
        self.btnCancelar.grid(row=4, column=4, padx=5, pady=5)

        #contedor de la tabla
        self.frmTabla = LabelFrame(self.ventanaClientes, text="Lista de clientes")
        self.frmTabla.grid(row=5, column=0, padx=5, pady=5, sticky="nsew", columnspan=8)

        Label(self.frmTabla, text="Buscar").grid(row=5, column=3, padx=5, pady=5)
        self.txtBuscar = Entry(self.frmTabla)
        self.txtBuscar.grid(row=5, column=4, padx=5, pady=5)
        self.btnBuscar = Button(self.frmTabla, text="Buscar", width=10)
        self.btnBuscar.grid(row=5, column=5, padx=5, pady=5) 

        #popup menu
        self.popup = Menu(self.frmTabla, tearoff=0)
        self.popup.add_command(label='EDITAR', command=self.editar)
        self.popup.add_command(label='ELIMINAR', command=lambda:self.eliminar(self.idClientes))

        def do_popup (event):
            try:
                self.popup.tk_popup(event.x_root, event.y_root, 0)
            except:
                print ("Error")
            finally:
                self.popup.grab_release()


        #tabla 
        self.tablaClientes = ttk.Treeview(self.frmTabla, height=20, columns=("id", "cedula", "nombre", "apellido", "genero", "direccion", "correo", "telefono", "fecha_nacimiento"), show="headings")
        self.tablaClientes.grid(row=6, column=0, padx=5, pady=5, columnspan=9)
        self.tablaClientes.heading("id", text="Id")
        self.tablaClientes.column("id", width=30)
        self.tablaClientes.heading("cedula", text="Cédula")
        self.tablaClientes.column("cedula", width=100)
        self.tablaClientes.heading("nombre", text="Nombres")
        self.tablaClientes.column("nombre", width=150)
        self.tablaClientes.heading("apellido", text="Apellidos")
        self.tablaClientes.column("apellido", width=150)
        self.tablaClientes.heading("genero", text="Género")
        self.tablaClientes.column("genero", width=100)
        self.tablaClientes.heading("direccion", text="Dirección")
        self.tablaClientes.column("direccion", width=250)
        self.tablaClientes.heading("correo", text="Correo")
        self.tablaClientes.column("correo", width=200)
        self.tablaClientes.heading("telefono", text="Teléfono")
        self.tablaClientes.column("telefono", width=100)
        self.tablaClientes.heading("fecha_nacimiento", text="Fecha de nacimiento")
        self.tablaClientes.column("fecha_nacimiento", width=120)
        self.tablaClientes.bind('<Button-3>', do_popup)
        self.limpiar()
        self.bloquearCompos()
        self.Cargar()
        self.idClientes = 0

    def bloquearCompos(self):
        self.txtCedula.config(state="disabled")
        self.txtNombre.config(state="disabled")
        self.txtApellido.config(state="disabled")
        self.cbxGenero.config(state="disabled")
        self.txtDireccion.config(state="disabled")
        self.txtCorreo.config(state="disabled")
        self.txtTelefono.config(state="disabled")
        self.txtFechaNacimiento.config(state="disabled")
        self.btnNuevo.config(state="normal")
        self.btnGuardar.config(state="disabled")
        self.btnModificar.config(state="disabled") 
        self.btnCancelar.config(state="disabled")

    def debloquearComposGuardar(self):
        self.txtCedula.config(state="normal")
        self.txtNombre.config(state="normal")
        self.txtApellido.config(state="normal")
        self.cbxGenero.config(state="normal")
        self.txtDireccion.config(state="normal")
        self.txtCorreo.config(state="normal")
        self.txtTelefono.config(state="normal")
        self.txtFechaNacimiento.config(state="normal")
        self.btnNuevo.config(state="disabled")
        self.btnGuardar.config(state="normal")
        self.btnModificar.config(state="disabled") 
        self.btnCancelar.config(state="normal")
        
    def Guardar(self):
        if self.txtCedula.get() != "" and self.txtNombre.get() != "" and self.txtApellido.get() != "" and self.cbxGenero.get() != "Seleccione" and self.txtDireccion.get() != "" and self.txtCorreo.get() != ""and self.txtTelefono.get() != "":
            sql = "INSERT INTO clientes (cedula, nombre, apellido, genero, direccion, correo, telefono, fecha_nacimiento) VALUES (?, ?, ?, ?, ?, ?, ?, ?)"
            parametros  = (self.txtCedula.get(), self.txtNombre.get(), self.txtApellido.get(), self.cbxGenero.get(), self.txtDireccion.get(), self.txtCorreo.get(), self.txtTelefono.get(), self.txtFechaNacimiento.get())
            if conexion.ejecutar_consultas(sql, parametros):
                messagebox.showinfo(message="Datos guardaos con éxto", title='Guardar Datos de cliente')
                self.limpiar()
                self.bloquearCompos()
                self.Cargar()
            else:
                messagebox.showerror(message="No se puede guardar los datos", title="Error")
        else:
            messagebox.showwarning(message="Hay campos obligatorios", title='Campos obligatorios')
    #Limpiar campos
    def limpiar(self):
        self.txtCedula.delete(0, 'end')
        self.txtNombre.delete(0, 'end')
        self.txtApellido.delete(0, 'end')
        self.cbxGenero.delete(0, 'end')
        self.txtDireccion.delete(0, 'end')
        self.txtCorreo.delete(0, 'end')
        self.txtTelefono.delete(0, 'end')
        fecha_actual = datetime.datetime.now()
        fecha_formateada = fecha_actual.strftime("%d/%m/%Y")
        self.txtFechaNacimiento.set_date(str(fecha_formateada))

    #Cargar datos
    def Cargar (self):
        self.limpiarTabla = self.tablaClientes.get_children()
        for elemento in self.limpiarTabla:
            self.tablaClientes.delete(elemento)
        sql = "SELECT * FROM clientes"
        data = conexion.ejecutar_consultas(sql)
        for row in data:
            self.tablaClientes.insert('', row[0], values=(row [0], row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8]))

    def debloquearComposEditar(self):
        self.txtCedula.config(state="normal")
        self.txtNombre.config(state="normal")
        self.txtApellido.config(state="normal")
        self.cbxGenero.config(state="normal")
        self.txtDireccion.config(state="normal")
        self.txtCorreo.config(state="normal")
        self.txtTelefono.config(state="normal")
        self.txtFechaNacimiento.config(state="normal")
        self.btnNuevo.config(state="disabled")
        self.btnGuardar.config(state="disabled")
        self.btnModificar.config(state="normal") 
        self.btnCancelar.config(state="normal")  
        
    #editars
    def editar (self):
        self.debloquearComposEditar()
        self.limpiar()
        try:
            self.idClientes = self.tablaClientes.item(self.tablaClientes.selection())['values'][0]
        except:
            messagebox.showerror(message="Selecciones una fila para modificar", title="Error...")
        self.txtCedula.insert(0, self.tablaClientes.item(self.tablaClientes.selection())['values'][1])
        self.txtCedula.config(state='disabled')
        self.txtNombre.insert(0, self.tablaClientes.item(self.tablaClientes.selection())['values'][2])
        self.txtApellido.insert(0, self.tablaClientes.item(self.tablaClientes.selection())['values'][3])
        self.cbxGenero.insert(0, self.tablaClientes.item(self.tablaClientes.selection())['values'][4])
        self.txtDireccion.insert(0, self.tablaClientes.item(self.tablaClientes.selection())['values'][5])
        self.txtCorreo.insert(0, self.tablaClientes.item(self.tablaClientes.selection())['values'][6])
        self.txtTelefono.insert(0, self.tablaClientes.item(self.tablaClientes.selection())['values'][7])
        self.txtFechaNacimiento.insert(0, self.tablaClientes.item(self.tablaClientes.selection())['values'][8])


    #Función para modificar los datos
    def modificar(self, id):
        if self.txtNombre.get() != "" and self.txtApellido.get() != "" and self.cbxGenero.get() != "Seleccione" and self.txtDireccion.get() != "" and self.txtCorreo.get() != ""and self.txtTelefono.get() != "":
            sql = "UPDATE clientes SET nombre=?, apellido=?, genero=?, direccion=?, correo=?, telefono=?, fecha_nacimiento=? WHERE id=?"
            parametros  = (self.txtNombre.get(), self.txtApellido.get(), self.cbxGenero.get(), self.txtDireccion.get(), self.txtCorreo.get(), self.txtTelefono.get(), self.txtFechaNacimiento.get(), id)
            if conexion.ejecutar_consultas(sql, parametros):
                messagebox.showinfo(message="Datos actualizasos con éxto", title='Actualizar Datos de cliente')
                
                self.bloquearCompos()
                self.limpiar()
                self.Cargar()
            else:
                messagebox.showerror(message="No se puede actualizar los datos", title="Error")
        else:
            messagebox.showwarning(message="Hay campos obligatorios", title='Campos obligatorios')

    #función para eliminar los datos
    def eliminar (self, id):
        try:
            self.idClientes = self.tablaClientes.item(self.tablaClientes.selection())['values'][0]
        except:
            messagebox.showerror(message="Selecciones una fila para eliminar", title="Error...")
        if messagebox.askyesno(message="¿Está seguro de eliminar el cliente?", title="Eliminar cliente"):
            sql = "DELETE FROM clientes WHERE id=?"
            parametros = (self.idClientes,)
            if conexion.ejecutar_consultas(sql, parametros):
                messagebox.showinfo(message="Datos eliminados con éxito", title='Eliminar Datos de cliente')
                self.limpiar()
                self.Cargar()
            else:
                messagebox.showerror(message="No se puede eliminar los datos", title="Error")
        