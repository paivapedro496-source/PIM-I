def etapa1 ():
    print('Bem-vindo!')
    nome = input('Por favor, digite seu nome:')
    print('Seja bem vindo ao nosso sistema!', nome)
    idade = input('Qual a sua idade?:')
    email = input('Digite seu email:')
    print('Confirme seus dados:', nome, idade, email)
    return nome, idade, email

def etapa2 ():
    print('\nVocê autoriza o uso de seus dados para análises e estatísticas?')
    consentimento = input("Digite 'sim' para aceitar ou 'não' para recusar: ").strip().lower()
    return consentimento == 'sim'

def etapa3 ():
    print('Você gostaria de saber o que é Tecnologia da informação (TI) ?')
    print('1 - Tecnologia da informação' )
    escolha = input("Digite'1' :").strip()
    if escolha =='1':
        print('\n--- O que é Tecnologia da informação (TI) ? ---')
        print('tecnologia da Informação (TI) é a área responsável por utilizar computadores,')
        print('softwares, redes e outros recursos tecnológicos para armazenar, processar, proteger e transmitir informações.')
        print('Ela é essencial para empresas, escolas e organizações, pois ajuda na comunicação, automação de tarefas e tomada de decisões. ')
    else:
        print('Opção inválida, escolha novamente!')
        return etapa3()
    input('\nPressione enter para continuar...')

def etapa4 ():
    print('Você quer aprender sobre Pseudocódigo ou Fluxograma?')
    print('1 - Pseudocódigo')
    print('2 - Fluxograma')
    escolha = input('Digite 1 ou 2:').strip()

    if escolha == '1':
        print('\n--- Pseudocódigo  --- ')
        print('Pseudocódigo é uma forma simples de escrever a lógica de um programa usando uma linguagem parecida com o português, sem se preocupar com regras de programação.')
        print(' Ele serve para planejar e entender como o programa deve funcionar antes de ser codificado.')

    elif escolha == '2':
        print('\n--- Fluxograma  --- ')
        print('Fluxograma é um desenho que mostra, com símbolos e setas, o passo a passo de um processo ou algoritmo, facilitando a visualização e o entendimento da lógica')

    else:
        print('Opção inválida, escolha novamente:')
        return etapa4()
    input('\nPressione enter para continuar ou voltar para à escolha...')
    return escolha

def etapa5 ():
    resposta = input('\nDeseja sair do sistema? (sim/não): ').strip().lower()
    return resposta == 'sim'

#programa principal
while True:
    nome, idade, email = etapa1()

    if not etapa2() :
        print('\nVocê não aceitou os termos. Reiniciando...\n')
        continue

    etapa3()

    while True:
        etapa4()
        if etapa5() :
            print('\nObrigado por utilizar nosso sistema!, Até a próxima...')
            break
    break
