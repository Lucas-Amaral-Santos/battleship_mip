

""" -------------------------------------------------------------------------
                   Instância 1
 -------------------------------------------------------------------------"""
"""
# O tamanho do tabuleiro é 15x10
# Número de linhas I = 15
# Número de colunas J = 10 """
I, J = 15, 10

"""
 Cada um tem a soma de linha e coluna, respectivamente, que indica 
 quantos navios estão presentes em cada linha e coluna. """
R = [2, 1, 2, 0, 2, 0, 7, 1, 6, 1, 2, 2, 5, 2, 2]
C = [4, 4, 3, 3, 5, 2, 3, 3, 1, 7]



clues = {
     0: {4: 0, 8: 0},
     2: {3: 2},
     4: {1: 0, 6: 6, 8: 0},
     6: {9: 0},
     8: {4: 0, 7: 0, 9: 5},
    10: {1: 0},
    12: {7: 0},
    14: {7: 2},
}

"""
Número de cada navio  
  índice 0: submarine -> 5
  índice 1: destroyer -> 4
  índice 2: cruiser -> 3
  índice 3: battleship -> 2
  índice 4: carrier -> 1
"""

S = [i for i in reversed(range(1, 6))]
