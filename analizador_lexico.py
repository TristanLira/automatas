import csv
import os

Q = []
S = []
matriz = dict()
q_0 = 0
F = [
    1010, 1020, 1030, 1040, 1050, 1060, 1070, 1080, 1090, 1100,
    1110, 1120, 1130, 1140, 1150, 1160, 1170, 1180, 1190, 1200,
    2010, 2020, 2030, 2040, 2050, 2060, 2070, 2080, 2090, 2100, 2110, 2120, 2130, 2140, 2150, 2160,
    3010, 3020,
    4010, 4020,
    5010, 5020,
    6000, 6010,
    7000, 7010,
    8000
]

def construir_matriz():

    with open("transicion.csv", "r", encoding="utf-8-sig") as file:
        reader = csv.reader(file)

        header = next(reader)
        header.pop(0) #saca el primer elemento

        #print(header)

        #S = header #guarda el alfabeto

        S.clear()
        S.extend(header)

        for lista in reader:
            estado = int(lista.pop(0))

            fila = dict()
            for i, e in enumerate(lista):
                if e == '-':
                    e = estado
                fila[header[i]] = int(e)

            matriz[estado] = fila
            Q.append(estado) #agrega el nuevo estado


def leer_codigo():
    path = input().strip('"').replace('\\', '/')
    codigo = []

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            codigo.append(list(line.strip()))

    return codigo


#algoritmo del AFD
def analisis_lexico(codigo):
    tokens = []

    for i, linea in enumerate(codigo):
        try:
            tokens.append(tokenizar_linea(linea))
        except Exception as e:
            print(f'{e} Linea {i+1}.')
            raise Exception('No se generaron los tokens.')

    return tokens


def tokenizar_linea(linea):
    #
    linea.append('$')

    tokens_linea = []

    while len(linea) > 0:
        ultimo = ''
        q_i = q_0
    
        while len(linea) > 0 and q_i not in F:
            s = linea.pop(0)
            ultimo = s

            if s not in S:
                raise Exception(f"Simbolo no reconocido ({s}).")
            
            q_i = matriz[q_i][s]
            #print(s, q_i)
    
        if q_i == 6010:
            raise Exception(f'Error de identificador.')
        elif q_i == 7010:
            raise Exception(f'Error de constante numerica.')
    
        #agrega el caracter que se consumió al reconocer el ultimo token
        tokens_linea.append(q_i)

        #si la linea ya no tiene otro simbolo no sigue agregando para evitar un loop infinito
        if ultimo != '$':
            linea.insert(0, ultimo)
    
    return tokens_linea

def guardar_tokens(listado_tokens):
    ruta = os.path.dirname(os.path.abspath(__file__))
    archivo = os.path.join(ruta, "listado_tokens.txt")

    with open(archivo, "w", encoding="utf-8") as f:
        for linea in listado_tokens:
            f.write(' '.join(str(i) for i in linea) + '\n')


construir_matriz()

codigo = leer_codigo()

try:
    tokens = analisis_lexico(codigo)
    guardar_tokens(tokens)
    print('Tokens guardados exitosamente.')
except Exception as e:
    print(e)
