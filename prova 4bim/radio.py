def localizar(faixas, codigo):
    for registros in faixas:
        if registros['codigo'] == codigo:
            return registros
    return None

def minutos_restantes(faixas):
    minutos_restantes = 0
    for faixa in faixas:
        if not faixa['tocada']:
            minutos_restantes += faixa['minutos']
    return minutos_restantes


def registrar(faixas, texto):
    
     texto = (texto or '').strip().upper()
     if texto == '':
         return 'vazio'

     faixa = localizar(faixas, texto)
     if faixa is None:
         return 'não existe'
     if faixa['tocada']:
         return 'reptida'

     faixa['tocada'] = True
     return 'ok'
     



# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
# o código unico de cada faixa


# 2. Total após o primeiro envio e motivo:
#7 min pois possui a faixa d8 que dura 2 min
# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
#marcaria a faixa errada com o mesmo titulo e descontaria os minutos dela em vez da escolhida