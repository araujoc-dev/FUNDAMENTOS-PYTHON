def notas(*n, sit=False):
    """
    """
    
    r = dict()
    r['Total'] = len(n)
    r['Maior'] = max(n)
    r['Menor'] = min(n)
    r['Media'] = sum(n)/len(n)
    if sit:
        if r['Media'] >= 7:
            r['Situacao'] = "Boa!"
        elif r['Media'] >= 5:
            r['Situacao'] = "Razoável!"
        else:
            r['Situacao'] = "Ruim!"
    return r






# Principal
resp = notas(9,10,5.5, 2.5, 8.5,sit=True)
#print(resp)
help(notas)