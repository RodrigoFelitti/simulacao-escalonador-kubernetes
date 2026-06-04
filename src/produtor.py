import random
import time
from pod import Pod


class ProdutorPods:
    #tres "tipos" de pod
    PERFIS = [
        (1, 128, 256), #pequeno: 1 nucleo, 128MB, 256MB
        (2, 512, 1024), #medio
        (4, 1024, 4096)] #grande

    def __init__(self, fila, pods):
        self.fila = fila
        self.pods = pods #lista de Pods ja prontos pra enfileirar

    def executar(self):
        for pod in self.pods:
            self.fila.put(pod)
            time.sleep(random.uniform(0.1, 0.3))
        self.fila.put(None) #mmarcador de fim

    @staticmethod
    def gerarLista(quantidade):
        #cria uma lista com perfis aleatorios
        pods = []
        for i in range(quantidade):
            perfil = random.choice(ProdutorPods.PERFIS)
            cpu = perfil[0]
            memoria = perfil[1]
            disco = perfil[2]
            pods.append(Pod(f"pod-{i}", cpu, memoria, disco))
        return pods