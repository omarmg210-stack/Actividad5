class SistemaBiblioteca:
    def __init__(self):
        self.libros = []
        self.autores = []

    def agregar_autor(self, nombre):
        self.autores.append(nombre)
        return f"Autor '{nombre}' registrado."

    def listar_autores(self):
        return self.autores