class No:
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None

def insereInicio(lista, v):
    novo = No(v)
    novo.proximo = lista
    return novo

def insereFim(lista, v):
    novo = No(v)
    if not lista:
        return novo
    
    atual = lista
    while atual.proximo:
        atual = atual.proximo
    atual.proximo = novo
    return lista

def removeItem(lista, v):
    while lista and lista.valor == v:
        lista = lista.proximo
    if not lista:
        return None
    
    atual = lista

    while atual.proximo:
        if atual.proximo.valor == v:
            atual.proximo = atual.proximo.proximo
        else:
            atual = atual.proximo

    return lista
    
def imprimeLista(lista):
    print("-------------------------")
    atual = lista
    while atual:
        print(f"[{atual.valor}]", end="")
        atual = atual.proximo
    print("[NONE]")
    print("-------------------------")
    
def buscar(lista, valor):
    atual = lista
    while atual:
        if atual.valor == valor:
            return "verdadeiro"
        atual = atual.proximo
    return "falso"
    
def inverter(lista):
    anterior = None
    atual = lista
    while atual:
        proximoNo = atual.proximo
        atual.proximo = anterior
        anterior = atual
        atual = proximoNo
        
    return anterior

list = None

while True:
    print("1: inserir inicio | 2: inserir fim | 3: buscar | 4: remover | 5: inverter | 6: imprimir  | 0: sair")
    op = input("escolha: ")
    if op == '0': 
        break
    elif op == '1':
        num = int(input("inserir numero: "))
        list = insereInicio(list, num)
    elif op == '2':
        num = int(input("inserir numero: "))
        list = insereFim(list, num)
    elif op == '3':
        num = int(input("buscar qual: "))
        print(buscar(list, num))
    elif op == '4':
        num = int(input("remover qual: "))
        list = removeItem(list, num)
    elif op == '5':
        list = inverter(list)
        print("lista inveritda")
    elif op == '6':
        imprimeLista(list)
    else:
        print("Opcao invalida!")
