class SistemaBiblioteca:
    def __init__(self):
        self.libros = []
        self.autores = []

    def agregar_libro(self, titulo):
        self.libros.append(titulo)
        return f"Libro '{titulo}' agregado."

    def listar_libros(self):
        return self.libros