from objs.professor import Professor
from objs.enums import Materia,Dias

gisele = Professor("Gisele", [[Dias.SEGUNDA,[0,1,2]]], [601], Materia.CIENCIAS,[],0)
davi = Professor("Davi", [[Dias.SEGUNDA, [3,4,5]], [Dias.TERCA, [0,1,2]]], [601], Materia.PORTGUES,[],1)
erica = Professor("Erica", [[Dias.TERCA, [0,1,2,3,4,5]], [Dias.QUARTA, [0,1,2]]], [601], Materia.MATEMATICA,[],2)

listaProfessores = [davi, erica, gisele]
tabelaHorario = [0, 1, 2, 3, 4, 5]


#Funções

def sortAlgo():
    listaProfessores.sort(key=lambda p: p.priori)

    for i, dias in enumerate(tabelaHorario):
        for professor in listaProfessores:
            if len(professor.hrsdisp) >= i:
                for j,horario in enumerate(professor.hrsdisp[i][1]):
                    if hasattr(horario[j], "nome"):
                        continue
                    else:
                        listaProfessores[i][j] = professor


def porNaTabela(dia, horario, professor):
    tabelaHorario[dia.value, horario] = professor

def inciaTabela():
    for i,tabela in enumerate(tabelaHorario):
        tabelaHorario[i] = [0, 1, 2, 3, 4, 5]

def desenhaTabela():
    print('entrei')

    for tabela in tabelaHorario:
        dia = tabela

        for i, professor in enumerate(tabela):
            if hasattr(professor, "nome"):
                dia[i] = professor.nome
            else:
                dia[i] = "******"

        print(dia[0], dia[1], dia[2], dia[3], dia[4])


inciaTabela()
sortAlgo()
#desenhaTabela()


