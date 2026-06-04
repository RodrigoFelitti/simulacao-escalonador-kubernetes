import time

class Master:
    def __init__(self, workers, escalonador, fila):
        self.workers = workers
        self.escalonador = escalonador
        self.fila = fila
        self.pendentes = [] #pods que nao couberam em nenhum worker
        self.processados = [] #historico de tudo que saiu da fila

    def executar(self):
        #consome pods da fila ate receber o valor que confirma o fimm
        while True:
            pod = self.fila.get()
            if pod is None:
                break
            self.processarPod(pod)
            time.sleep(0.05) #simula tempo de processamento

    def processarPod(self, pod):
        self.processados.append(pod)

        worker = self.escalonador.escolherWorker(pod, self.workers)
        if worker is None:
            #nenhum worker viavel
            self.pendentes.append(pod)
            return

        if not worker.alocar(pod):
            #o escalonador escolheu mas nao coube
            #acontece no padrao que ignora o disco
            self.pendentes.append(pod)
            return

        #se chegou aqui, alocou o pod no worker com sucesso