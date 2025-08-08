from tkinter import *
from hashlib import sha1
from tkinter import messagebox
from conexion import conexion

class usuarios:
    def __init__ (self):
        self.ventanaUsuarios = Tk()
        self.ventanaUsuarios.eval("tk::PlaceWindow . center ")
        self.ventanaUsuarios.title("Registro de usuarios")

        #Contenedor
        self.contenedor = LabelFrame(self.ventanaUsuarios, text="Registro de usuarios")
        self.contenedor.pack()

        #Datos de entrada
        Label(self.contenedor, text="Cédula: ").grid(row=0, column=0, padx=5, pady=5, columnspan=3)
        self.txtCedula= Entry(self.contenedor)
        self.txtCedula.grid(row=0, column=1, padx=5, pady=5, columnspan=4)

        Label(self.contenedor, text="Nombres: ").grid(row=1, column=0, padx=5, pady=5)
        self.txtNombres= Entry(self.contenedor)
        self.txtNombres.grid(row=1, column=1, padx=5, pady=5)

        Label(self.contenedor, text="Apellidos: ").grid(row=1, column=2, padx=5, pady=5)
        self.txtApellidos= Entry(self.contenedor)
        self.txtApellidos.grid(row=1, column=3, padx=5, pady=5)

        Label(self.contenedor, text="Usuario: ").grid(row=2, column=0, padx=5, pady=5)
        self.txtUsuario= Entry(self.contenedor)
        self.txtUsuario.grid(row=2, column=1, padx=5, pady=5)

        Label(self.contenedor, text="Contraseña: ").grid(row=2, column=2, padx=5, pady=5)
        self.txtContrasenia= Entry(self.contenedor)
        self.txtContrasenia.config(show="*")
        self.txtContrasenia.grid(row=2, column=3, padx=5, pady=5)

        #Botones
        Button(self.contenedor, text="Guardar", command=lambda:usuarios.guardarUsuario(self)).grid(row=3, column=0, padx=5, pady=5, columnspan=4)

        self.ventanaUsuarios.mainloop()


    def guardarUsuario(self):
        cedula = self.txtCedula.get()
        nombres = self.txtNombres.get()
        apellidos = self.txtApellidos.get()
        username = self.txtUsuario.get()
        contrasenia = sha1(self.txtContrasenia.get().encode("utf-8")).hexdigest()

        if not cedula or not nombres or not apellidos or not username or not contrasenia:
            messagebox.showerror(title="Error", message="Hay campops obligatorios")
            return
        else:
            sql = "INSERT INTO usuarios (cedula, nombres, apellidos, usuario, contrasenia) VALUES (?,?,?,?,?)"
            parametros =(cedula,nombres,apellidos,username,contrasenia)
   
            try:
                if conexion.ejecutar_consultas(sql, parametros):
                    messagebox.showinfo(title="Información", message="Usuario registrado correctamente")
                    self.ventanaUsuarios.destroy()   
            except Exception as e:
                messagebox.showerror(title="Error", message="No se puede registrar el usuario")
                print(f"Error al registrar el usuario: {e}")

            

