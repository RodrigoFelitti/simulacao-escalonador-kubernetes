class Worker:
    #total conta a capacidade máxima do Worker
    #o usado indica o que está sendo ocupado por pods
    def __init__(self, nome, cpuTotal, memoriaTotal, discoTotal, latencia):
        self.nome = nome
        self.cpuTotal = cpuTotal
        self.memoriaTotal = memoriaTotal
        self.discoTotal = discoTotal
        self.latencia = latencia #latencia da rede em ms

        self.cpuUsada = 0
        self.memoriaUsada = 0 
        self.discoUsado = 0

        self.pods = []

    def cabe(self, pod):
        return (self.cpuUsada + pod.cpu <= self.cpuTotal
                and self.memoriaUsada + pod.memoria <= self.memoriaTotal
                and self.discoUsado + pod.disco <= self.discoTotal)

    def alocar(self, pod):
        if not self.cabe(pod):
            return False
        self.cpuUsada += pod.cpu
        self.memoriaUsada += pod.memoria
        self.discoUsado += pod.disco
        pod.worker = self
        self.pods.append(pod)
        return True

    def cpuLivre(self):
        return self.cpuTotal - self.cpuUsada

    def memoriaLivre(self):
        return self.memoriaTotal - self.memoriaUsada

    def discoLivre(self):
        return self.discoTotal - self.discoUsado

    def __repr__(self):
        return f"Worker({self.nome})"