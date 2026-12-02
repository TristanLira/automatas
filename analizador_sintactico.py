TERMINALES = {
    1010, 1020, 1030, 1040, 1050, 1060, 1070, 1080, 1090, 1100, 1110,
    1120, 1130, 1140, 1150, 1160, 1170, 1180, 1190, 1200,
    2010, 2020, 2030, 2040, 2050, 2060, 2070, 2080, 2090, 2100,
    2110, 2120, 2130, 2140, 2150, 2160,
    3010, 3020,
    4010, 4020,
    5010, 5020,
    6000,
    7000,
    'λ',
    '$'    # Fondo de pila
}

NO_TERMINALES = {
    'P', 'V', 'F', 'A', 'T', 'B', 'Li', 'I', 'Fc', 
    'Co', 'El', 'Bu', 'Cn', 'Cn_cola', 'E', 'E_cola', 
    'L', 'La', 'Op', 'Or', 'Ob'
}

GRAMATICA = {
    'P': [
        ['V', 'P'],
        ['F', 'P'],
        #['λ']
        ['V'],
        ['F']
    ],
    'V': [
        ['A', 'T', 6000, 2120, 'E', 3010],
        ['A', 'T', 'L', 2120, 'La', 3010]
    ],
    'F': [
        ['A', 'T', 1110, 6000, 4010, 'L', 4020, 'B']
    ],
    'A': [
        [1160],
        [1140]
    ],
    'T': [
        [1130],
        [1090],
        [1010],
        [1180],
        [1030]
    ],
    'B': [
        [5010, 'Li', 5020]
    ],
    'Li': [
        ['I', 'Li'],
        ['λ']
    ],
    'I': [
        ['V'],
        ['Fc'],
        ['Co'],
        ['Bu']
    ],
    'Fc': [
        [6000, 4010, 'La', 4020, 3010],
        [1150, 4010, 'La', 4020, 3010]
    ],
    'Co': [
        [1120, 4010, 'Cn', 4020, 'B', 'El']
    ],
    'El': [
        [1060, 4010, 'Cn', 4020, 'B', 'El'],
        [1070, 'B'],
        ['λ']
    ],
    'Bu': [
        [1200, 4010, 'Cn', 4020, 'B'],
        [1050, 'B', 1200, 4010, 'Cn', 4020, 3010],
        [1100, 4010, 1130, 6000, 2120, 7000, 3010, 'Cn', 3010, 6000, 2020, 2020, 4020, 'B'],
        [1100, 4010, 1130, 6000, 2120, 7000, 3010, 'Cn', 3010, 6000, 2040, 2040, 4020, 'B']
    ],
    'Cn': [
        ['E', 'Or', 'E', 'Cn_cola'],
        [4010, 'Cn', 4020, 'Cn_cola'],
        [2160, 'Cn', 'Cn_cola']
    ],
    'Cn_cola': [
        ['Ob', 'Cn', 'Cn_cola'],
        ['λ']
    ],
    'E': [
        [4010, 'E', 4020, 'E_cola'],
        [6000, 4010, 'La', 4020, 'E_cola'],
        [6000, 'E_cola'],
        [7000, 'E_cola']
    ],
    'E_cola': [
        ['Op', 'E', 'E_cola'],
        ['λ']
    ],
    'L': [
        [6000, 3020, 'L'],
        [6000],
        ['λ']
    ],
    'La': [
        ['E', 3020, 'La'],
        ['E'],
        ['λ']
    ],
    'Op': [
        [2010],
        [2020],
        [2030],
        [2040],
        [2050],
        [2060]
    ],
    'Or': [
        [2070],
        [2080],
        [2090],
        [2100],
        [2110],
        [2130],
        [2060]
    ],
    'Ob': [
        [2140],
        [2150]
    ]
}

def analisis_sintactico(cadena_tokens):

    # 1. PUSH: Meter el nodo inicial ('P') a la pila
    pila_inicial = ['$', 'P']
    estados_pila = [(pila_inicial, 0, [])] # (pila_actual, posicion_en_la_cadena, lista_de_reglas_usadas)
    
    # 2. Mientras (Pila NO vacía ó NO error)
    while estados_pila:
        pila_actual, idx, historial = estados_pila.pop()
        
        # Sí: pila vacía ('$') y toda la cadena de tokens consumida
        if pila_actual == ['$'] and idx == len(cadena_tokens):
            print("Caso de análisis exitoso.")
            print("Derivaciones aplicadas (con códigos de token):")
            for nt, prod in historial:
                print(f"  {nt} -> {prod}")
            return True
            
        if not pila_actual or pila_actual == ['$']:
            continue
            
        # POP: Sacamos el elemento del tope de la pila
        tope = pila_actual[-1]
        nueva_pila_base = pila_actual[:-1]
        
        # ¿Es un nodo terminal?
        if tope in TERMINALES:
            # Sí es terminal
            if tope == 'λ':
                estados_pila.append((nueva_pila_base, idx, historial))
            elif idx < len(cadena_tokens) and tope == cadena_tokens[idx]:
                # Match con el token actual: avanza en la cadena
                estados_pila.append((nueva_pila_base, idx + 1, historial))
            else:
                # No hay match: Backtrack
                pass
        elif tope in NO_TERMINALES:
            # No es terminal: se deriva y se hace PUSH de sus nodos por cada regla
            reglas = GRAMATICA[tope]
            for produccion in reversed(reglas):
                pila_derivada = nueva_pila_base + list(reversed(produccion))
                nuevo_historial = historial + [(tope, produccion)] # Registra la regla que se usó en el paso correspondiente
                estados_pila.append((pila_derivada, idx, nuevo_historial)) # Guarda la nueva configuración de la pila después de hacer el POP
        else:
            print(f"Símbolo '{tope}' no definido en TERMINALES ni NO TERMINALES.")
            return False
                
    print("ERROR SINTÁCTICO: La secuencia de tokens no pertenece a la gramática.")
    print("Derivaciones aplicadas (con códigos de token):")
    for nt, prod in historial:
        print(f"  {nt} -> {prod}")
    return False

def leer_tokens():
    tokens = []
    with open('listado_tokens.txt', 'r', encoding='utf-8') as file:
        for line in file:
            for i in line.strip().split(' '):
                tokens.append(int(i))
    
    return tokens


tokens_prueba = [
    1160, 1130, 6000, 3020, 6000, 2120, 7000, 3020, 7000, 3010,
    1160, 1130, 1110, 6000, 4010, 4020, 5010,
    1100, 4010, 1130, 6000, 2120, 7000, 3010, 6000, 2080, 7000, 3010, 6000, 2020, 2020, 4020, 5010,
    1150, 4010, 6000, 4020, 3010,
    5020,
    5020
]

tokens_entrada = leer_tokens()
print(tokens_entrada)

analisis_sintactico(tokens_entrada)