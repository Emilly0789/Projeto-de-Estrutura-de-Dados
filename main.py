class Pilha:
    """Implementação de uma Pilha (LIFO)"""
    
    def __init__(self):
        self.elementos = []
    
    def empilhar(self, valor):
        self.elementos.append(valor)
    
    def desempilhar(self):
        if self.esta_vazia():
            return None
        return self.elementos.pop()
    
    def topo(self):
        if self.esta_vazia():
            return None
        return self.elementos[-1]
    
    def esta_vazia(self):
        return len(self.elementos) == 0
    
    def tamanho(self):
        return len(self.elementos)
    
    def __str__(self):
        return str(self.elementos)

class Fila:
    def __init__(self):
        self.elementos = []
    
    def enfileirar(self, valor):
        self.elementos.append(valor)
    
    def desenfileirar(self):
        if len(self.elementos) == 0:
            return None
        return self.elementos.pop(0)
    
    def frente(self):
        if len(self.elementos) == 0:
            return None
        return self.elementos[0]
    
    def esta_vazia(self):
        return len(self.elementos) == 0
    
    def __str__(self):
        return str(self.elementos)

    
class TabelaHash:
    """Implementação básica de Tabela Hash"""
    
    def __init__(self, tamanho=10):
        self.tamanho = tamanho
        self.tabela = [[] for _ in range(tamanho)]
    
    def _hash(self, chave):
        return hash(chave) % self.tamanho
    
    def inserir(self, chave, valor):
        indice = self._hash(chave)
        
        for i, (k, v) in enumerate(self.tabela[indice]):
            if k == chave:
                self.tabela[indice][i] = (chave, valor)
                return
        
        self.tabela[indice].append((chave, valor))
    
    def buscar(self, chave):
        indice = self._hash(chave)
        
        for k, v in self.tabela[indice]:
            if k == chave:
                return v
        
        return None
    
    def remover(self, chave):
        indice = self._hash(chave)
        
        for i, (k, v) in enumerate(self.tabela[indice]):
            if k == chave:
                del self.tabela[indice][i]
                return True
        
        return False
    
    def __str__(self):
        itens = []
        for lista in self.tabela:
            for k, v in lista:
                itens.append(f"{k}: {v}")
        return "{" + ", ".join(itens) + "}"


def main():
    print("\n" + "=" * 50)
    print("ESTRUTURAS DE DADOS EM PYTHON")
    print("Sequência: Pilha → Fila → Lista → Tabela Hash")
    print("=" * 50 + "\n")

    print("=" * 50)
    print("1. PILHA (LIFO)")
    print("=" * 50)
    
    pilha = Pilha()
    pilha.empilhar(0)
    pilha.empilhar(2)
    pilha.empilhar(4)
    pilha.empilhar(6)
    pilha.empilhar(10)
    pilha.empilhar(12)
    pilha.empilhar(14)
    pilha.empilhar(16)
    print(f"Pilha após empilhar 0, 2, 4, 6, 8, 10, 12, 14, 16: {pilha}")
    
    print(f"Topo da pilha: {pilha.topo()}")
    print(f"Desempilhando: {pilha.desempilhar()}")
    print(f"Pilha atual: {pilha}")
    print(f"Desempilhando: {pilha.desempilhar()}")
    print(f"Pilha atual: {pilha}")
    print(f"Pilha vazia? {pilha.esta_vazia()}")
    print()
    
    print("=" * 50)
    print("2. Fila de chamada (FIFO)")
    print("=" * 50)
    
    fila = Fila()
    fila.enfileirar("Carlos")
    fila.enfileirar("Maria")
    fila.enfileirar("Mariana")
    fila.enfileirar("Mariano")
    fila.enfileirar("Joao")
    fila.enfileirar("Pedro")
    print(f"Fila após enfileirar Carlos, Maria, Mariana, Mariano, Joao, Pedro: {fila}")
    print(f"Frente da fila: {fila.frente()}")
    print(f"Desenfileirando: {fila.desenfileirar()}")
    print(f"Fila atual: {fila}")
    print(f"Desenfileirando: {fila.desenfileirar()}")
    print(f"Fila atual: {fila}")
    print(f"Fila vazia? {fila.esta_vazia()}")
    print()
    
    print("=" * 50)
    print("3. Lista de escritores")
    print("=" * 50)
    
    lista = ["Alice Osman","Bram Stoker","Cassey Mcquiston","Hans Christian Andersen"]
    print(f"Lista inicial: {lista}")
    
    lista.append("Victor Hugo")
    print(f"Apos append: {lista}")
    
    lista.insert(0, "Maidy Lacerda")
    print(f"Apos insert(0): {lista}")
    
    print(f"Primeiro escritor: {lista[0]}")
    print(f"Ultimo escritor: {lista[-1]}")
    
    lista.remove("Hans Christian Andersen")
    print(f"Apos remover Hans Christian Andersen: {lista}")
    
    lista.pop()
    print(f"Apos pop() (remove ultimo): {lista}")
    
    lista.pop(0)
    print(f"Apos pop(0) (remove primeiro): {lista}")
    
    print("\nPercorrendo a lista de escritores:")
    for i, escritor in enumerate(lista):
        print(f"  Posicao {i}: {escritor}")
    
    print()
    
    print("=" * 50)
    print("4. TABELA HASH")
    print("=" * 50)
    
    print("\n--- Dicionário Nativo ---")
    dicionario = {}
    
    dicionario["nome"] = "Emilly"
    dicionario["idade"] = 25
    dicionario["cidade"] = "Cajazeiras"
    
    print(f"Dicionário: {dicionario}")
    print(f"Nome: {dicionario['nome']}")
    print(f"Idade: {dicionario.get('idade')}")
    
    print("\nPercorrendo dicionário:")
    for chave, valor in dicionario.items():
        print(f"  {chave}: {valor}")
    
    dicionario.pop("idade")
    print(f"\nApós remover 'idade': {dicionario}")
    
    print("\n--- Tabela Hash Própria ---")
    th = TabelaHash()
    
    th.inserir("chave1", "valor1")
    th.inserir("chave2", "valor2")
    th.inserir("chave3", "valor3")
    
    print(f"Tabela hash: {th}")
    print(f"Buscando 'chave1': {th.buscar('chave1')}")
    print(f"Buscando 'chave2': {th.buscar('chave2')}")
    
    th.remover("chave1")
    print(f"Após remover 'chave1': {th}")
    print(f"Buscando 'chave1' novamente: {th.buscar('chave1')}")
    
    print()
    print("=" * 50)
    print("Todos os exemplos foram executados com sucesso!")
    print("=" * 50)


if __name__ == "__main__":
    main()
