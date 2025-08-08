from tkinter import *
from clientes import clientes
from productos import productos
from facturacion import facturacion
from ride import ride


class principal:
    def __init__(self, nombres):
        self.ventanaPrincipal = Tk()
        self.ventanaPrincipal.title("Sistema de punto de venta")
        self.ventanaPrincipal.state('zoomed')

        self.barraMenu = Menu(self.ventanaPrincipal)
        self.ventanaPrincipal.config(menu=self.barraMenu)

        self.menuArchivo = Menu(self.barraMenu, tearoff=0)
        self.menuArchivo.add_command(label="Información")
        self.menuArchivo.add_command(label="Salir")

        self.menuAdministracion = Menu(self.barraMenu, tearoff=0)
        self.menuAdministracion.add_command(label="Clientes", command=lambda:clientes(self.ventanaPrincipal))
        self.menuAdministracion.add_command(label="Productos", command=lambda:productos(self.ventanaPrincipal))

        self.menuProducción = Menu(self.barraMenu, tearoff=0)
        self.menuProducción.add_command(label="Facturación", command=lambda:facturacion(self.ventanaPrincipal))
        self.menuProducción.add_command(label="Historial de facturación", command=lambda:ride(self.ventanaPrincipal))


        self.menuAyuda = Menu(self.barraMenu, tearoff=0)
        self.menuAyuda.add_command(label="Acerca de")
        self.menuAyuda.add_command(label="Ayuda")

        self.barraMenu.add_cascade(label="Archivo", menu=self.menuArchivo)
        self.barraMenu.add_cascade(label="Administración", menu=self.menuAdministracion)
        self.barraMenu.add_cascade(label="Producción", menu=self.menuProducción)
        self.barraMenu.add_cascade(label="Ayuda", menu=self.menuAyuda)


        self.ventanaPrincipal.mainloop()
