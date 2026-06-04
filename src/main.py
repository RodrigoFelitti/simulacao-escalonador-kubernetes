import queue
import threading
import random
from worker import Worker
from produtor import ProdutorPods
from master import Master
from escalonador import EscalonadorProposto, EscalonadorPadrao
from monitorador import Monitorador


def criarWorkers():
    #worker 3 com disco pequeno de proposito, pra que disco vire fator de decisao
    workers = []
    workers.append(Worker("worker-1", cpuTotal=4, memoriaTotal=2048, discoTotal=10240, latencia=10))
    workers.append(Worker("worker-2", cpuTotal=8, memoriaTotal=4096, discoTotal=20480, latencia=50))
    workers.append(Worker("worker-3", cpuTotal=4, memoriaTotal=2048, discoTotal=1024, latencia=20))
    return workers


def gerarMesmaListaPods(seed, quantidade):
    #duas chamadas com a mesma seed produzem pods identicos
    random.seed(seed)
    return ProdutorPods.gerarLista(quantidade)


def executarSimulacao(escalonador, pods):
    workers = criarWorkers()
    fila = queue.Queue()
    produtor = ProdutorPods(fila, pods)
    master = Master(workers, escalonador, fila)

    threadProdutor = threading.Thread(target=produtor.executar)
    threadMaster = threading.Thread(target=master.executar)
    threadProdutor.start()
    threadMaster.start()
    threadProdutor.join()
    threadMaster.join()

    return workers, master


QUANTIDADE = 12
SEED = 20 #usado para aleatorizar

#duas listas independentes mas com os mesmos requisitos de pods
podsProposto = gerarMesmaListaPods(SEED, QUANTIDADE)
podsPadrao = gerarMesmaListaPods(SEED, QUANTIDADE)

#rodada 1: escalonador proposto
workersProposto, masterProposto = executarSimulacao(EscalonadorProposto(), podsProposto)
monitorProposto = Monitorador(workersProposto, masterProposto)
monitorProposto.imprimirRelatorio()

#rodada 2: escalonador padrao
workersPadrao, masterPadrao = executarSimulacao(EscalonadorPadrao(), podsPadrao)
monitorPadrao = Monitorador(workersPadrao, masterPadrao)
monitorPadrao.imprimirRelatorio()

#comparacao final
Monitorador.compararRodadas(monitorProposto, monitorPadrao)