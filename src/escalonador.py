class Escalonador:
    nome = "base"

    def escolherWorker(self, pod, workers):
        candidatos = self.filtrarCandidatos(pod, workers)
        if not candidatos:
            return None
        return self.melhorCandidato(candidatos)

    def filtrarCandidatos(self, pod, workers):
        raise NotImplementedError

    def pontuar(self, worker):
        raise NotImplementedError

    def melhorCandidato(self, candidatos):
        #percorre os candidatos guardando o de maior nota
        melhor = candidatos[0]
        melhorNota = self.pontuar(melhor)
        for w in candidatos[1:]:
            nota = self.pontuar(w)
            if nota > melhorNota:
                melhor = w
                melhorNota = nota
        return melhor


class EscalonadorPadrao(Escalonador):
    #so cpu + memoria
    nome = "padrao (cpu+memoria)"

    #ignora disco de proposito
    #adaptado do cabe do worker
    def cabeAqui(self, pod, worker):
        if worker.cpuUsada + pod.cpu > worker.cpuTotal:
            return False
        if worker.memoriaUsada + pod.memoria > worker.memoriaTotal:
            return False
        return True

    #verifica a capacidade para cada candidato
    def filtrarCandidatos(self, pod, workers):
        candidatos = []
        for w in workers:
            if self.cabeAqui(pod, w):
                candidatos.append(w)
        return candidatos

    #esse sistema de pontuação normalizada serve para o escalonador saber
    #para quem ele vai dar prioridade
    def pontuar(self, worker):
        cpuScore = worker.cpuLivre() / worker.cpuTotal
        memScore = worker.memoriaLivre() / worker.memoriaTotal
        return cpuScore + memScore


class EscalonadorProposto(Escalonador):
    #considera cpu, memoria, disco e latencia de rede
    nome = "proposto (cpu+memoria+disco+latencia)"
    LATENCIA_PIOR_CASO = 100  #ms, usado pra normalizar a latencia

    def filtrarCandidatos(self, pod, workers):
        #aproveita o cabe() do Worker, que ja olha cpu+mem+disco
        candidatos = []
        for w in workers:
            if w.cabe(pod):
                candidatos.append(w)
        return candidatos

    def pontuar(self, worker):
        cpuScore = worker.cpuLivre() / worker.cpuTotal
        memScore = worker.memoriaLivre() / worker.memoriaTotal
        diskScore = worker.discoLivre() / worker.discoTotal
        latScore = self.normalizarLatencia(worker.latencia)
        return cpuScore + memScore + diskScore + latScore

    def normalizarLatencia(self, latencia):
        #latencia menor = score maior
        #se >= pior caso, score = 0.
        score = 1 - (latencia / self.LATENCIA_PIOR_CASO)
        if score < 0:
            return 0
        return score