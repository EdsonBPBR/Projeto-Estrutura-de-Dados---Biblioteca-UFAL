class Operacao:
    def __init__(self, isbn: str, titulo: str, usuario: str):
        self.isbn = isbn
        self.titulo = titulo
        self.usuario = usuario

    def __str__(self):
        return f'"{self.titulo}" emprestado para {self.usuario} (ISBN: {self.isbn})'
        