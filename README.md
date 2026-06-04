# Escalonador de PODs — Trabalho I de Laboratório de SO

Aluno: Rodrigo Felitti da Silva D'Ávila

Simulação em Python de um orquestrador estilo Kubernetes, com paradigma
produtor-consumidor e algoritmo de escalonamento próprio que considera 4
métricas (cpu, memória, disco e latência de rede)

## Como funciona

Um produtor gera PODs com requisitos variados e os coloca em uma fila
compartilhada. O Master, em outra thread, consome PODs da fila e usa um
escalonador pra escolher em qual Worker alocar cada um.

A simulação roda duas vezes com a mesma lista de PODs:
1. Com o **escalonador proposto** (cpu + memória + disco + latência)
2. Com o **escalonador padrão** (apenas cpu + memória, replicando o Kubernetes)

Ao final, é impresso um relatório de cada rodada e uma comparação entre
as duas.

## Pré-requisitos

- Python 3.14

## Como executar

```bash
cd src
python main.py
```

## Algoritmo de escalonamento proposto

Para cada POD, o escalonador:
1. Filtra os Workers onde o POD cabe (cpu + memória + disco)
2. Calcula uma pontuação para cada candidato, somando 4 métricas
   normalizadas em [0, 1]:
   - cpu livre / cpu total
   - memória livre / memória total
   - disco livre / disco total
   - latência: `1 − latência / 100` (latência menor = pontuação maior)
3. Escolhe o de maior pontuação