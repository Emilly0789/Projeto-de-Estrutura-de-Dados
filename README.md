## 📋 Estruturas Implementadas

1. **Pilha (Stack)** - LIFO (Last In, First Out)
2. **Fila (Queue)** - FIFO (First In, First Out)
3. **Lista de Escritores** - Estrutura básica do Python
4. **Tabela Hash** - Dicionário com implementação própria

## 🚀 Como Executar

No GitHub Codespaces ou localmente:

```bash
python main.py
```

No Online GDB:
- Crie um novo projeto Python
- Copie o código do `main.py`
- Execute!

## 📊 Sequência de Execução

O programa executa as estruturas na ordem:

1. **Pilha** → empilha e desempilha valores
2. **Fila** → enfileira e desenfileira pessoas
3. **Lista** → manipula lista de escritores
4. **Tabela Hash** → dicionário nativo e implementação própria

## 📝 Exemplos de Uso

### Pilha
```python
pilha = Pilha()
pilha.empilhar(0)
pilha.empilhar(2)
print(pilha.desempilhar())  # 20
```

### Fila
```python
fila = Fila()
fila.enfileirar("Maria")
fila.enfileirar("Joao")
print(fila.desenfileirar())  # Maria
```

### Lista
```python
lista = ["Alice Osman", "Cassey McQuiston"]
lista.append("Victor Hugo")
lista.remove("Hans Christian Andersen")
```

### Tabela Hash
```python
th = TabelaHash()
th.inserir("nome", "Emilly")
print(th.buscar("nome"))  # Emilly
```

## 🎯 Features

- ✅ Sem dependências externas
- ✅ Compatível com Python 3.6+
- ✅ Funciona no GitHub, Online GDB, e qualquer ambiente Python
- ✅ Código limpo e didático
- ✅ Sem caracteres especiais problemáticos

## 📚 Aprendizados

- Operações básicas de cada estrutura de dados
- Diferenças entre LIFO e FIFO
- Implementação de tabela hash com tratamento de colisões
- Manipulação de listas em Python

## 📄 License

MIT License - Livre para uso e modificação
