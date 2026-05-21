import random
import string

ALVO = "MACHINE LEARNING"
CARACTERES_VALIDOS = string.ascii_uppercase + " "
TAMANHO_POPULACAO = 100
TAXA_MUTACAO = 0.05
MAXIMO_GERACOES = 500

class Individuo:
    def __init__(self, cromossomo=None):
        self.cromossomo = cromossomo
        self.fitness = self.calcular_fitness()

    def calcular_fitness(self):
        pontos = 0
        for i in range(len(ALVO)):
            if self.cromossomo[i] == ALVO[i]:
                pontos += 1
        return pontos
    
    def cruzar(self, parceiro):
        """Crossover de ponto único gerando dois filhos."""
        ponto_corte = random.randint(1, len(ALVO) - 1)
        #filho 1: metade do Pai 1 + metade do final do Pai 2
        cromossomo_filho1 = self.cromossomo[:ponto_corte] + parceiro.cromossomo[ponto_corte:] 

        #filho 2: metade do Pai 2 + metade do final do Pai 1
        cromossomo_filho2 = parceiro.cromossomo[:ponto_corte] + self.cromossomo[ponto_corte:]
        return Individuo(cromossomo_filho1), Individuo(cromossomo_filho2)
    
    def mutar(self):
        """Mutação aleatória com base na taxa de mutação."""
        cromossomo_mutado = ""
        for gene in self.cromossomo:
            if random.random() < TAXA_MUTACAO:
                cromossomo_mutado += random.choice(CARACTERES_VALIDOS)
            else:
                cromossomo_mutado += gene
        self.cromossomo = cromossomo_mutado
        self.fitness = self.calcular_fitness()

    def criar_individuo_aleatorio():
        # Cria um individuo aleatorio
        cromossomo = ""
        for i in range(len(ALVO)):
            cromossomo += random.choice(CARACTERES_VALIDOS)
        return Individuo(cromossomo)
    
def selecionar_pai(populacao):
    """Seleção por torneio."""
    torneio = random.sample(populacao, 3)
    torneio.sort(key=lambda x: x.fitness, reverse=True)
    return torneio[0]

def executar_algoritmo_genetico():
    populacao = [Individuo.criar_individuo_aleatorio() for _ in range(TAMANHO_POPULACAO)]
    geracao = 1
    encontrou_alvo = False

    print("Iniciando a evolução...\n")

    while not encontrou_alvo and geracao < MAXIMO_GERACOES:
        populacao.sort(key=lambda x: x.fitness, reverse=True)
        melhor_individuo = populacao[0]
        
        print(f"Geração {geracao}")
        print(f"Melhor Individuo: {melhor_individuo.cromossomo}")

        if (melhor_individuo.fitness == len(ALVO)):
            encontrou_alvo = True
            print("Alvo encontrado!")
            break
        
        nova_populacao = []
        nova_populacao.append(melhor_individuo)  # Elitismo: mantém o melhor indivíduo
        while len(nova_populacao) < TAMANHO_POPULACAO:
            pai1 = selecionar_pai(populacao)
            pai2 = selecionar_pai(populacao)

            filho1, filho2 = pai1.cruzar(pai2)
            filho1.mutar()
            filho2.mutar()

            nova_populacao.append(filho1)
            if len(nova_populacao) < TAMANHO_POPULACAO:
                nova_populacao.append(filho2)

        populacao = nova_populacao
        geracao += 1

    print("="*50)

    if encontrou_alvo:
        print(f"Alvo encontrado na geração {geracao}!")
    else:
        print(f"Alvo não encontrado. Melhor individuo: {melhor_individuo.cromossomo}")


executar_algoritmo_genetico()
