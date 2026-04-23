def atender_paciente(fila):
    if len(fila) == 0:
        print ('fila vazia')
        retrun fila
        paciente = fila.pop(0)
        

def main():
    fila = ['Gabriel', 'Beatriz', 'Carlos', 'Ana', 'Alcides']
    print (f'fila inicial{fila}')
    fila = atender_paciente(fila)
    print(f'fila atualizada{fila}')
