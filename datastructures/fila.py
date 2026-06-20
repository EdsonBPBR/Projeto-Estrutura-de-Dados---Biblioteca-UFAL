class NoFila:
    def __init__(self, usuario: str):
        self.usuario = usuario
        self.prox = None

class Fila:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.tamanho = 0

    def enfileirar(self, usuario:str):
        novo = NoFila(usuario)
        if self.fim is None:
            self.inicio = novo
            self.fim = novo
        else:
            self.fim.prox = novo
            self.fim = novo

        self.tamanho +=1

    def desenfileirar(self):
        if self.inicio is None:
            return None
        usuario = self.inicio.usuario
        self.inicio = self.inicio.prox
        if self.inicio is None:
            self.fim = None
        self.tamanho -= 1
        return usuario

    def mostrar(self):
        if self.inicio is None:
            print ( ' (fila vazia) ')
            return
        atual = self.inicio
        pos = 1

        while atual is not None:
            print(f'{pos}º - {atual.usuario}')
            atual = atual.prox
            pos += 1