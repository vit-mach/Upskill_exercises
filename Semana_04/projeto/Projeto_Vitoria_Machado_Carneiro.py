#Projeto Estratégias de Ordenação por Vitória Machado Carneiro

#Enunciado: Neste projeto devem ser implementadas duas estratégias diferentes para ordenar uma lista de números, medir quanto tempo cada uma demora para vários tamanhos de lista e comparar os resultados num gráfico.

#Depois de ler o enunciado, percebi que seriam necessárias algumas bibliotecas para gerar números aleatórios, medir o tempo de ordenação e desenhar o gráfico. Por isso, já importei as bibliotecas no início do código para não esquecer.
import random                       #biblioteca para gerar números aleatórios
import datetime                     #biblioteca para medir o tempo de ordenação
import matplotlib.pyplot as plt     #biblioteca para desenhar o gráfico

#O enunciado pede para planificar o funcionamento do programa antes da sua implementação.
#O código deve corresponder com aquilo que foi planeado, por isso vou seguir a ordem de execução do diagrama, que é: gerar uma lista de números aleatórios, medir o tempo de ordenação de cada estratégia, verificar se as listas ficaram ordenadas e guardar os tempos.
#Por fim, apresentar os resultados numa tabela e num gráfico.
#Em aula, o professor disse que cada evento do diagrama será um passo da função. Pensando nisso, tentei fazer essa relação do diagrama com as linhas do código através dos comentários.

#Decidi escrever o código em inglês, porque é o idioma mais usado na programação e eu preciso me habituar. Os comentários ficaram em português para que o professor consiga entender o que eu pensei em cada parte do código.

#Conforme o enunciado, os primeiros passos são definir as variáveis e configurações do gráfico.

#Variáveis:
#Para escolher os tamanhos das listas, segui o que o enunciado pede: fui testando por tentativa e erro, começando com listas pequenas e aumentando aos poucos, até a estratégia mais lenta demorar cerca de 2 segundos. Isso aconteceu com 8500 elementos.
#Depois escolhi os outros 4 tamanhos proporcionalmente menores: 1/5, 2/5, 3/5 e 4/5 de 8500.
#Guardei os tamanhos numa tupla porque ela é imutável, assim os valores não podem ser alterados por engano durante os testes.
#O max_value é o maior valor que cada número da lista pode ter.

sizes = (1700, 3400, 5100, 6800, 8500)             #Definir o tamanho das listas e o limite máximo do valor
max_value = 100

#Configurações do gráfico:
#Segundo o enunciado, o gráfico deve comparar o tempo de execução tendo em conta o tamanho da lista.
#Cada estratégia deverá ter a sua própria linha desenhada no gráfico, que deve conter título, eixos identificados e legenda, cor e marker diferentes para cada uma das estratégias.

chart_config = {
    "title": "Sorting Time Comparison",
    "xlabel": "List Size",
    "ylabel": "Sorting time (seconds)",
    "name_a": "Strategy A (Swapping)", 
    "name_b": "Strategy B (Counting)",
    "color_a": "blue",
    "color_b": "green",
    "marker_a": "o",
    "marker_b": "s"
}

#Em seguida, vou criar listas vazias para guardar os tempos de ordenação de cada estratégia:

times_a = []
times_b = []

#O enunciado pede para definir uma função que gera uma lista de números aleatórios.
#Essa função vai receber dois parâmetros: o tamanho da lista e o valor máximo que os elementos podem ter.
#Defini a função generate_random_list que cria uma lista vazia e que vai preenchendo-a com números aleatórios entre 0 e o valor máximo, até atingir o tamanho desejado. 
#Vou utilizar a estrutura de repetição while, que vai preencher a lista enquanto o tamanho da lista for menor do que o list_size. Vou utilizar len para medir o tamanho da random_list.
#Para os números aleatórios, vou utilizar o random.randint e para adicionar elementos até que a lista esteja preenchida vou utiliazr o método append.
#Depois vou retornar a lista de números aleatórios pronta.

def generate_random_list(list_size, max_value):                 #Definir função e os parâmetros: o tamanho da lista e o valor máximo dos elementos.
    random_list = []                                            #Criar lista vazia
    while len(random_list) < list_size:                         #Gateway Ainda faltam números para preencher o tamanho da lista?
        random_list.append(random.randint(0, max_value))        #Gerar número aleatório entre 0 e o valor máximo e acrescentar número à lista
    return random_list                                          #Devolver a lista aleatória

#Não esquecer: O enunciado proíbe utilizar funções ou métodos que ordenem ou contem elementos por si só (sorted(), .sort(), .count(), max(), etc.) nesta fase de ordenar as listas pelas estratégias A e B.

#Com a lista de números aleatórios pronta, posso avançar para definir a primeira estratégia de ordenação, que consistem em percorrer a lista várias vezes e trocar os elementos vizinhos de lugar se estiverem fora de ordem.
#Essa função vai receber uma lista gerada na função generate_random_list como parâmetro e criar uma cópia dela para não alterar a lista original, como foi pedido no enunciado.
#Vou criar uma variável chamada size_list para guardar o tamanho da lista. Para saber o tamanho da lista eu utilizo novamente a função len().
#O primeiro for conta as passagens pela lista. Em cada passagem, o maior número que ainda está fora do lugar vai para o final. São precisas size_list - 1 passagens, porque quando temos todos os outros elementos ordenados, o último que sobra acaba por estar ordenado também.
#Dentro do primeiro for, vou criar outro for que vai percorrer as posições da lista (j). Vou usar range porque preciso da posição para comparar e trocar o elemento pelo vizinho da direita (j + 1).
#Depois vai percorrer até size_list - 1, porque o último elemento não tem vizinho à direita e tiro também o i poruqe os últimos elementos já foram ordenados nas passagens feitas anteriormente e por isso não precisam ser verificados de novo.
#Se o elemento da posição j for maior que o vizinho à direita, troca-se os dois de lugar usando uma variável auxiliar, que guarda o valor da esquerda para ele não se perder durante a troca. Se não for maior, nada acontece e avança para o par seguinte.
#Depois de percorrer todas as passagens, vou retornar a nova lista ordenada.

def sort_strategy_a(lst):                               #Definir função
    new_list = lst.copy()                               #Copiar lista
    size_list = len(new_list)                           #Guardar tamanho da lista
    for i in range(size_list - 1):                      #Gateway Ainda há passagens pela lista por fazer?        
        for j in range(size_list - 1 - i):              #Gateway Ainda há números vizinhos por comparar nesta passagem?
            if new_list[j] > new_list[j + 1]:           #Gateway O número da esquerda é maior que o da direita?
                aux = new_list[j]                       #Trocar os dois números de posição: guarda o valor da esquerda*
                new_list[j] = new_list[j + 1]           #Trocar os dois números de posição: coloca o valor da direita na esquerda*
                new_list[j + 1] = aux                   #Trocar os dois números de posição: pega o valor guardado que antes estava na esquerda e coloca na direita*
    return new_list                                     #Devolver a nova lista ordenada

#*** Sei que não foi pedido isso no enunciado, mas eu decidi transformar o Trocar os dois números de posição num subprocesso no diagrama porque na minha cabeça fica mais organizado e detalhado desta forma.

#A segunda estratégia de ordenação consiste em contar quantas vezes cada número aparece na lista e depois criar uma nova lista com os números na ordem correta.
#Essa função vai receber uma lista gerada na função generate_random_list como parâmetro.
#Aqui não vai ser preciso fazer cópia da lista como eu fiz antes, porque essa estratégia B só vai ler a lista original (random_list), não vai alterá-la como foi feito na estratégia A.
#Primeiro, tenho que guardar o primeiro número como o maior para ser meu ponto de partida.
#Depois, a função percorre a lista e sempre que encontrar um número maior do que o maior número guardado até agora, vai guardar esse número como sendo o maior. Se o enunciado permitisse, era só usar max().
#Com o maior número encontrado, cria a lista de contagem com o tamanho do maior + 1 (já que as posições começam em 0), cheia de zeros.
#A seguir, percorre a lista outra vez e para cada número soma 1 na posição da lista de contagem igual a esse número. Isso vai contar quantas vezes cada número aparece, sem usar .count().
#E então cria uma nova lista, percorre a lista de contagem por ordem, de 0 até ao maior, e junta cada valor à nova lista o mesmo número de vezes que foi contado, usando [valor] * contagem e o método extend.
#Por fim, vou retornar a nova lista ordenada.

def sort_strategy_b(lst):                          #Definir a função e receber a lista
    largest = lst[0]                                #Guardar o primeiro número como o maior    
    for i in range(len(lst)):                       #Gateway Ainda há números para ler?   
        if lst[i] > largest:                        #Gateway Este número é maior do que o maior número guardado até agora?   
            largest = lst[i]                        #Guardar este número como o maior    
    count_list = [0] * (largest + 1)                #Criar lista de contagem com zeros
    for i in range(len(lst)):                       #Gateway Ainda há números para contar?
        count_list[lst[i]] += 1                     #Somar 1 na posição desse número
    new_list = []                                   #Criar nova lista vazia
    for i in range(len(count_list)):                #Gateway Ainda há valores por percorrer? (i é o valor de 0 até ao maior)
        new_list.extend([i] * count_list[i])        #Juntar o valor o mesmo tanto de vezes que foi contado
    return new_list                                 #Devolver a nova lista ordenada

#No enunciado diz: "(...) De seguida, devem ser registados os instantes iniciais, realizar ordenações, registar instantes finais e calcular a duração de cada um dos casos. Após isto, deve haver uma verificação dos resultados e guardar os valores"
#Neste momento eu fiquei um bocado confusa, meu primeiro pensamento foi: "Essa ordem do enunciado está errada, não posso seguir essa ordem no código porque o ciclo que mede os tempos vai chamar a função de verificação e eu ainda não defini esta função", mas depois percebi que definir não
#significava executar e portanto quando a função for chamada ela vai correr respeitando a mesma ordem do enunciado e do diagrama.

#Então agora que eu tenho as duas estratégias de ordenação definidas, vou avançar para definir a função de verificação.
#O enunciado pede uma função que, em vez de devolver um valor quando algo está errado, lança um erro (raise ValueError), o que faz o programa parar.
#A função recebe dois parâmetros: a lista inicial (gerada aleatoriamente) e a lista final (o resultado de uma das ordenações) para fazer a comparação e ver se encontra erros.
#Primeiro, a função verifica se as duas listas têm o mesmo tamanho. Se não tiverem, a lista ordenada perdeu ou acrescentou números e então é lançado um erro.
#Depois, verifica se as duas listas têm os mesmos elementos. Usei sorted para ordenar as listas e comparei elas usando o operador diferente (!=) porque se as listas forem diferentes, é lançado um erro.
#Por fim, verifica se a lista final está ordenada. Percorre a lista e compara cada número com o vizinho da direita. O ciclo vai até len(final) - 1 porque o último número não tem vizinho à direita.
#Se encontrar um número maior do que o seu vizinho da direita, a lista não está ordenada e aí é lançado um erro.
#Se passar nas três verificações, a ordenação é válida e a função retorna True.

def verify_sorting(initial, final):                                                             #Definir a função e receber a lista inicial e a lista ordenada
    if len(final) != len(initial):                                                              #Gateway Têm o mesmo tamanho? (Não -> erro)
        raise ValueError("O tamanho da lista ordenada não corresponde ao tamanho esperado")
    elif sorted(final) != sorted(initial):                                                      #Gateway Têm os mesmos elementos? (Não -> erro)
        raise ValueError("A lista ordenada não tem os mesmos elementos da lista inicial")
    else:
        for i in range(len(final) - 1):                                                         #Gateway Ainda há vizinhos para comparar?
            if final[i] > final[i + 1]:                                                         #Gateway O número da esquerda é maior que o da direita? (Sim -> erro)
                raise ValueError("A lista não está ordenada")
        return True                                                                             #Devolver True (ordenação válida)


#Enunciado: O objetivo é medir apenas o tempo de ordenação. Assim, o tempo de geração da lista e a verificação de ordenação não devem ser contabilizados.
#Uma vez que preciso comparar as estratégias em 5 tamanhos de listas diferentes, vou utilizar o ciclo for para repetir as medições com A e B, as verificações e para guardar os resultados. 
#Para facilitar, criei uma variável chamada numbers para usar na ordenação com a estratégia A, com a estratégia B e na parte de verificação.
#Para cada estratégia, regista-se o instante inicial com datetime.datetime.now(), ordena a lista, regista o instante final e calcula a duração, que é a diferença entre o instante final e o inicial.
#Depois de calcular as duas durações, utiliza a função verify_sorting. Se alguma ordenação estiver errada, o raise faz o programa parar e os tempos não são guardados.
#Se não houver erro, guarda as duas durações nas listas times_a e times_b e passa ao tamanho seguinte.

for size in sizes:                                              #Gateway Há tamanhos para testar?
    numbers = generate_random_list(size, max_value)             #Gerar lista aleatória
    start_a = datetime.datetime.now()                           #Registar instante inicial
    result_a = sort_strategy_a(numbers)                         #Ordenar com a estratégia A
    end_a = datetime.datetime.now()                             #Registar instante final
    duration_a = (end_a - start_a).total_seconds()              #Calcular a duração da ordenação com estratégia A

    start_b = datetime.datetime.now()                           #Registar instante inicial
    result_b = sort_strategy_b(numbers)                         #Ordenar com a estratégia B
    end_b = datetime.datetime.now()                             #Registar instante final
    duration_b = (end_b - start_b).total_seconds()              #Calcular a duração da ordenação com estratégia B

    verify_sorting(numbers, result_a)                           #Verificar a validade das ordenações
    verify_sorting(numbers, result_b)                           #Verificar a validade das ordenações

    times_a.append(duration_a)                                  #Guardar os tempos das ordenações
    times_b.append(duration_b)                                  #Guardar os tempos das ordenações

#Enunciado: O programa deve apresentar no terminal uma tabela com o tamanho de cada lista, o tempo de execução de cada estratégia e quantas vezes uma estratégia foi mais rápida que a outra nessa iteração.
#Para saber quantas vezes uma foi mais rápida, divide o tempo da mais lenta pelo tempo da mais rápida. Usei round() para não mostrar tantas casas decimais.

print("Tamanho | Tempo A (s) | Tempo B (s) | Comparação")            #Apresentar tabela no terminal
print("                                                ")
for i in range(len(sizes)):                                          
    if times_a[i] > times_b[i]:
        ratio = round(times_a[i] / times_b[i], 1)
        comparison = "B foi " + str(ratio) + " vezes mais rápida"
    else:
        ratio = round(times_b[i] / times_a[i], 1)
        comparison = "A foi " + str(ratio) + " vezes mais rápida"
    print(sizes[i], "|", round(times_a[i], 4), "|", round(times_b[i], 4), "|", comparison)


#Por fim, desenha o gráfico com uma linha para cada estratégia, usando as configurações guardadas no dicionário chart_config que está lá no começo do código, recorrendo à biblioteca matplotlib.pyplot.

plt.plot(sizes, times_a, color=chart_config["color_a"], marker=chart_config["marker_a"], label=chart_config["name_a"])   #Desenhar e mostrar o gráfico
plt.plot(sizes, times_b, color=chart_config["color_b"], marker=chart_config["marker_b"], label=chart_config["name_b"])
plt.title(chart_config["title"])
plt.xlabel(chart_config["xlabel"])
plt.ylabel(chart_config["ylabel"])
plt.legend()
plt.show()

#Sobre o gráfico:
#A linha da estratégia B praticamente não sai do 0, enquanto a da estratégia A vai subindo até chegar aos 2 segundos na lista de 8500 elementos.
#Na tabela dá para ver melhor que a B chegou a ser milhares de vezes mais rápida do que a A.
#Quando dupliquei o tamanho da lista (de 1700 para 3400), o tempo ficou mais ou menos 4 vezes maior.
#Isso faz sentido, porque a A compara os vizinhos em várias passagens pela lista: quanto maior a lista, mais passagens e mais comparações em cada passagem.
#Já a B só percorre a lista algumas vezes, para achar o maior, para contar e para montar a lista nova, e nunca compara os números entre si, por isso quase não sente o aumento do tamanho.
#Para testar, corri o programa com listas 10 vezes maiores (de 17000 até 85000 elementos). No gráfico, a estratégia A demorou cerca de 330 segundos só na maior lista, mas eu esperei bem mais do que isso até ver os resultados.
#Percebi que isso acontece porque os tempos da tabela e do gráfico são de cada tamanho em separado, mas o programa corre os 5 tamanhos seguidos antes de mostrar qualquer resultado. Somando os tempos da A dá mais ou menos 860 segundos e ai se parece mais com o tempo que fiquei a espera.
#A estratégia B continua próxima do 0.

#Observação:
#Tentei usar o Python Visualizer para ver o que o programa estava a fazer passo a passo, mas não funcionou muito bem. Eram 5001 passos e apareceu apenas os números gerados até a posição 23. Não sei se fiz alguma coisa de errado ou se o tamanho da lista assutou o visualizer.