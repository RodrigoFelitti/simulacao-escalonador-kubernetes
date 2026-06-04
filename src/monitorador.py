#so imprime na tela as métricas
class Monitorador:
    def __init__(self, workers, master):
        self.workers = workers
        self.master = master

    def imprimirRelatorio(self):
        self.imprimirCabecalho()
        self.imprimirWorkers()
        self.imprimirPendentes()
        self.imprimirEstatisticas()

    def imprimirCabecalho(self):
        print()
        print("-" * 60)
        print(f"Resultado da rodada com escalonador: {self.master.escalonador.nome}")
        print("-" * 60)
        print()

    def imprimirWorkers(self):
        for worker in self.workers:
            self.imprimirWorker(worker)

    def imprimirWorker(self, worker):
        print(f"Worker '{worker.nome}' — latencia de rede de {worker.latencia}ms")
        print("  Ocupacao de recursos:")
        self.imprimirRecurso("CPU    ", worker.cpuUsada, worker.cpuTotal, "nucleos")
        self.imprimirRecurso("Memoria", worker.memoriaUsada, worker.memoriaTotal, "MB")
        self.imprimirRecurso("Disco  ", worker.discoUsado, worker.discoTotal, "MB")
        self.imprimirPodsAlocados(worker)
        print()

    def imprimirRecurso(self, nome, usado, total, unidade):
        print(f"    - {nome}: {usado} de {total} {unidade} ocupados")

    def imprimirPodsAlocados(self, worker):
        if not worker.pods:
            print("  Nenhum POD foi alocado neste Worker.")
            return
        ids = self.idsDosPods(worker.pods)
        print(f"  PODs alocados ({len(worker.pods)}): {ids}")

    def imprimirPendentes(self):
        ids = self.idsDosPods(self.master.pendentes)
        print(f"PODs pendentes ({len(self.master.pendentes)}): {ids}")
        print()

    def imprimirEstatisticas(self):
        print("Estatisticas:")
        total = len(self.master.processados)
        alocados = self.numAlocados()
        pendentes = len(self.master.pendentes)

        print(f"  Total de PODs processados:  {total}")
        print(f"  PODs alocados com sucesso:  {alocados}")
        print(f"  PODs nao alocados:          {pendentes}")
        print()
        print("  Utilizacao media do cluster (media entre os 3 Workers):")
        self.imprimirMediasGerais()
        print()

    #imprime porcentagem media usada
    def imprimirMediasGerais(self):
        somaCpu = 0
        somaMem = 0
        somaDisco = 0
        for worker in self.workers:
            somaCpu += worker.cpuUsada / worker.cpuTotal
            somaMem += worker.memoriaUsada / worker.memoriaTotal
            somaDisco += worker.discoUsado / worker.discoTotal
        n = len(self.workers)
        print(f"    CPU:     {(somaCpu / n) * 100:.1f}%")
        print(f"    Memoria: {(somaMem / n) * 100:.1f}%")
        print(f"    Disco:   {(somaDisco / n) * 100:.1f}%")

    def numAlocados(self):
        return len(self.master.processados) - len(self.master.pendentes)

    def idsDosPods(self, pods):
        ids = []
        for p in pods:
            ids.append(p.id)
        return ids

    @staticmethod
    def compararRodadas(monitor1, monitor2):
        print()
        print("-" * 60)
        print("Comparacao entre os dois escalonadores")
        print("-" * 60)
        print()
        Monitorador.imprimirResumoRodada(monitor1)
        Monitorador.imprimirResumoRodada(monitor2)

    @staticmethod
    def imprimirResumoRodada(monitor):
        print(f"Escalonador {monitor.master.escalonador.nome}:")
        print(f"  PODs alocados:  {monitor.numAlocados()}")
        print(f"  PODs pendentes: {len(monitor.master.pendentes)}")
        print()