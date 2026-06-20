from models.livro import Livro

class NoAVL:
    def __init__(self, titulo:str, livro: Livro):
        self.titulo = titulo
        self.livro = livro
        self.esquerda = None
        self.direita = None
        self.altura = 1  # Ajuste AVL: Todo nó novo começa com altura 1


class ArvoreAVL:
    def __init__(self):
        self.raiz = None

    # --- MÉTODOS AUXILIARES DA AVL - INICIO ---
    def _altura(self, no_atual: NoAVL):
        if no_atual is None:
            return 0
        return no_atual.altura

    def _fator_balanceamento(self, no_atual):
        if no_atual is None:
            return 0
        return self._altura(no_atual.esquerda) - self._altura(no_atual.direita)

    def _atualizar_altura(self, no_atual):
        if no_atual is not None:
            no_atual.altura = 1 + max(self._altura(no_atual.esquerda), self._altura(no_atual.direita))


    # --- ROTAÇÕES DA AVL ---
    def _rotar_direita(self, y):
        x = y.esquerda
        T2 = x.direita

        # Executa a rotação
        x.direita = y
        y.esquerda = T2

        # Atualiza as alturas (a ordem importa: a base muda primeiro)
        self._atualizar_altura(y)
        self._atualizar_altura(x)

        return x

    def _rotar_esquerda(self, x):
        y = x.direita
        T2 = y.esquerda

        # Executa a rotação
        y.esquerda = x
        x.direita = T2

        # Atualiza as alturas
        self._atualizar_altura(x)
        self._atualizar_altura(y)

        return y

    def _rebalancear(self, no_atual):
        if no_atual is None:
            return no_atual

        # Atualiza a altura do nó atual
        self._atualizar_altura(no_atual)
        fb = self._fator_balanceamento(no_atual)

        # Caso LL ou LR (Pesado para a Esquerda)
        if fb > 1:
            # Caso LR: Sinais opostos exigem rotação dupla
            if self._fator_balanceamento(no_atual.esquerda) < 0:
                no_atual.esquerda = self._rotar_esquerda(no_atual.esquerda)
            return self._rotar_direita(no_atual)

        # Caso RR ou RL (Pesado para a Direita)
        if fb < -1:
            # Caso RL: Sinais opostos exigem rotação dupla
            if self._fator_balanceamento(no_atual.direita) > 0:
                no_atual.direita = self._rotar_direita(no_atual.direita)
            return self._rotar_esquerda(no_atual)

        return no_atual
    # --- MÉTODOS AUXILIARES DA AVL - FIM ---


    # --- METODOS JÁ EXISTENTES ---
    # --- Alterado ---
    def inserir(self, livro: Livro):
        # AVL: Alterado para receber o nó atualizado (caso a raiz mude por rotação)
        self.raiz = self._inserir_rec(self.raiz, livro.titulo, livro)

    def _inserir_rec(self, no_atual, titulo, livro:Livro):
        if no_atual is None:
            return NoAVL(titulo, livro)

        if titulo < no_atual.titulo:
            no_atual.esquerda = self._inserir_rec(no_atual.esquerda, titulo, livro)
        elif titulo > no_atual.titulo:
            no_atual.direita = self._inserir_rec(no_atual.direita, titulo, livro)
        else:
            return no_atual  # Elementos duplicados ignorados

        # AVL: Retorna o nó após passar pela verificação de balanceamento
        return self._rebalancear(no_atual)


    # --- Inalterado ---
    def buscar(self, titulo:str):
        return self._buscar_rec(self.raiz, titulo.strip().upper())

    def _buscar_rec(self, no_atual, titulo):
        if no_atual is None:
            return None
        
        if no_atual.titulo == titulo:
            return no_atual.livro
        
        if titulo < no_atual.titulo:
            return self._buscar_rec(no_atual.esquerda, titulo)
        return self._buscar_rec(no_atual.direita, titulo)
    
    # --- Inalterado ---
    def remover(self, titulo):
        self.raiz = self._remover_rec(self.raiz, titulo.strip().upper())

    # --- Alterado ---
    def _remover_rec(self, no_atual, titulo):
        if no_atual is None:
            return no_atual

        if titulo < no_atual.titulo:
            no_atual.esquerda = self._remover_rec(no_atual.esquerda, titulo)
        elif titulo > no_atual.titulo:
            no_atual.direita = self._remover_rec(no_atual.direita, titulo)
        else:
            # Encontrou o nó a ser removido
            # Caso 1 e 2: Um filho ou Folha
            if no_atual.esquerda is None:
                return no_atual.direita
            elif no_atual.direita is None:
                return no_atual.esquerda

            # Caso 3: Dois filhos
            sucessor = self._minimo(no_atual.direita)
            no_atual.titulo = sucessor.titulo
            no_atual.direita = self._remover_rec(no_atual.direita, sucessor.titulo)

        #AVL:
        # Se após a remoção a subárvore ficou vazia
        if no_atual is None:
            return no_atual

        # Retorna o nó atualizado após passar pelo rebalanceamento
        return self._rebalancear(no_atual)
    
    # --- Inalterado ---
    def _minimo(self, no_atual):
        while no_atual.esquerda is not None:
            no_atual = no_atual.esquerda
        return no_atual


    # --- Inalterado ---
    def em_ordem(self):
        livros = []
        self._em_ordem_rec(self.raiz, livros)
        return livros

    # --- Inalterado ---
    def _em_ordem_rec(self, no_atual, livros):
        if no_atual is not None:
            self._em_ordem_rec(no_atual.esquerda, livros)
            # Modificado temporariamente para ver a altura guardada em cada nó
            livros.append(no_atual.livro)
            self._em_ordem_rec(no_atual.direita, livros)