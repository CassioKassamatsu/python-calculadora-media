import os
import time

estudantes = [
    {
        "nome": "Lucas",
        "notas": [8.0, 9.0, 4.5]
    },
    {
        "nome": "Angelina",
        "notas": [10.0, 5.5, 7.0]
    },
    {
        "nome": "Henrique",
        "notas": [1.0, 3.0, 4.5]
    }
]

def limpar_console():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')


def calcular_media(notas):
    media = sum(notas) / len(notas)
    return media


def verificar_aprovacao(media, media_minima=7.0):
    if media >= media_minima: 
        return "Aprovado"
    else:
        return "Reprovado"


def gerar_relatorio(alunos):
    limpar_console()
    """
    Exibe um relatório formatado de todos os alunos no console.
    """
    for aluno in alunos:
        media = calcular_media(aluno["notas"])
        print(f"Aluno: {aluno['nome']} | Media: {media:>5.2f} | Status: {verificar_aprovacao(media)}")
    
    wait = input("")
    return wait

def adicionar_aluno():
    print("--Adicionar Aluno--")
        
    nome_aluno = input("Digite o nome do Aluno: ")
        
    print("--Notas--")
    while True: 
        try:
            nota_1 = float(input("1° Nota: "))
            break
        except ValueError:
            print("Digite um valor correto")
    while True:
        try:
            nota_2 = float(input("2° Nota: "))
            break
        except ValueError:
            print("Digite um valor correto.")
    while True:
        try:
            nota_3 = float(input("3° Nota: "))
            break
        except ValueError:
            print("Digite um valor correto.")
    
    novo_estudante = {'nome': nome_aluno, 'notas': [nota_1, nota_2, nota_3]}
    estudantes.append(novo_estudante)

    print(f"Estudante {nome_aluno} adicionado(a) com sucesso")


def menu_principal(): 
    limpar_console()
    print("--- Menu Principal ---")
    print("1. Adicionar aluno")
    print("2. Média dos alunos")
    print("3. Sair")
    try:
        resposta = int(input("\nQual opção você deseja realizar: "))
        if resposta not in [1,2,3]:
            print("Digite uma opção correta.") 
            time.sleep(2)
            return menu_principal()
        else:
            return resposta
    except ValueError: 
        print("Digite um valor correto.") 
        time.sleep(2)
        return menu_principal()



while True:
    
    opcao = menu_principal()

    if opcao == 1:
        adicionar_aluno()

    elif opcao == 2: 
        gerar_relatorio(estudantes)

    elif opcao == 3:
        break


    