class NodeCliente:
    """Nó para a Lista Encadeada de Clientes Ativos"""
    def __init__(self, id_cliente, nome, telefone, prioridade):
        self.id = id_cliente
        self.nome = nome
        self.telefone = telefone
        self.prioridade = prioridade  # True para Prioritário, False para Comum
        self.proximo = None


class ListaClientesAtivos:
    """Lista Encadeada para gerenciar os clientes do sistema"""
    def __init__(self):
        self.head = None

    def inserir(self, id_cliente, nome, telefone, prioridade):
        novo_no = NodeCliente(id_cliente, nome, telefone, prioridade)
        if not self.head:
            self.head = novo_no
        else:
            atual = self.head
            while atual.proximo:
                atual = atual.proximo
            atual.proximo = novo_no

    def remover(self, id_cliente):
        """Remove um cliente inativo da lista encadeada - O(n)"""
        atual = self.head
        anterior = None

        while atual and atual.id != id_cliente:
            anterior = atual
            atual = atual.proximo

        if atual is None:
            return False  # Cliente não encontrado

        if anterior is None:
            self.head = atual.proximo
        else:
            anterior.proximo = atual.proximo
        return True

    def buscar_por_id_recursivo(self, no_atual, id_cliente):
        """Atende ao requisito de usar RECURSÃO em uma rotina do sistema"""
        if no_atual is None:
            return None
        if no_atual.id == id_cliente:
            return no_atual
        return self.buscar_por_id_recursivo(no_current.proximo, id_cliente)


# Funções auxiliares para o Vetor Ordenado (Busca Binária)
def busca_binaria_clientes(vetor_clientes, id_procurado):
    """Busca binária em vetor ordenado por ID - O(log n)"""
    esquerda = 0
    direita = len(vetor_clientes) - 1

    while esquerda <= direita:
        meio = (esquerda + direita) // 2
        if vetor_clientes[meio]['id'] == id_procurado:
            return vetor_clientes[meio]
        elif vetor_clientes[meio]['id'] < id_procurado:
            esquerda = meio + 1
        else:
            direita = meio - 1
    return None