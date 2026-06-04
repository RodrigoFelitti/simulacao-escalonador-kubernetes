class Pod:
    def __init__(self, id, cpu, memoria, disco):
        self.id = id
        self.cpu = cpu #nucleos que o pod pede
        self.memoria = memoria #quantos MB o pod precisa
        self.disco = disco #quantos MB o pod precisa
        self.worker = None #referência ao worker que for alocado

    def __repr__(self):
        return f"Pod({self.id} cpu={self.cpu} mem={self.memoria}MB disco={self.disco}MB)"