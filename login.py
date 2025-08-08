from tkinter import *
from hashlib import sha1
from usuarios import usuarios
from tkinter import messagebox
from conexion import conexion
from principal import principal

class login:
    def __init__ (self, ventana):
        self.ventanaLogin = ventana
        self.ventanaLogin.title ("Login del sistema")
        
        #Contenedor
        self.contenedor = LabelFrame(self.ventanaLogin, text="Inicio sessión")
        self.contenedor.pack()

        #Datos de entrada
        Label(self.contenedor, text="Usuario: ").grid(row=0, column=0, padx=5, pady=5)
        self.txtUsuario = Entry(self.contenedor)
        self.txtUsuario.grid(row=0, column=1, padx=5, pady=5)

        Label(self.contenedor, text="Contraseña: ").grid(row=1, column=0, padx=5, pady=5)
        self.txtContrasenia = Entry(self.contenedor)
        self.txtContrasenia.config(show="*")
        self.txtContrasenia.grid(row=1, column=1, padx=5, pady=5)

        #Botones 
        self.contenedorBotones = Frame(self.ventanaLogin)
        self.contenedorBotones.pack()
        Button(self.contenedorBotones, text="Ingresar", command=self.logear).grid(row=2, column=0, padx=5, pady=5)
        Button(self.contenedorBotones, text="Registro de usuarios", command=self.crearUsuarios).grid(row=3, column=0, padx=5, pady=5)

        
        
        self.txtUsuario.focus()
    def crearUsuarios(self):
        self.ventanaLogin.destroy()
        usuarios.__init__(self)

    def logear (self):
        username = self.txtUsuario.get()
        contrasenia = sha1(self.txtContrasenia.get().encode("utf-8")).hexdigest()
        if not username or not contrasenia:
            messagebox.showerror(title="Error", message="Hay campos obligatorios")
            return
        else:
            sql = "SELECT * FROM usuarios WHERE usuario=? AND contrasenia=?"
            parametros = (username, contrasenia)
            data = conexion.ejecutar_consultas(sql, parametros)
            if data:
                self.nombres = data[0][2]+ " " + data[0][3]
                messagebox.showinfo(title="Información", message=f"Bienvenido {self.nombres}")
                self.ventanaLogin.destroy()
                principal.__init__(self, self.nombres)
            else:
                messagebox.showerror(title="Error", message="Usuario o contraseña incorrectos")
                self.txtUsuario.delete(0, END) 
                self.txtContrasenia.delete(0, END)
                self.txtUsuario.focus()
                


if __name__ == "__main__":
    ventana = Tk()
    objlogin = login(ventana)
    ventana.eval("tk::PlaceWindow . center ")
    ventana.mainloop()
