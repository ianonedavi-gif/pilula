def especialidade_top(consultas):
    cont = {}
    for consulta in consultas:
        esp= consulta['Especialidade']
        if esp not in cont: 
            cont[esp] = 0
        cont[esp] += 1
    
    maior =''
    max_valor = -1
    for e in cont:

       if cont[e]> max_valor:
        max_valor = cont [e]
        maior = e
        return maior

    def main():
        consultas = [
           {'paciente': 'ana', 'Especialidade': 'cardiologia'},
           {'paciente': 'carlos', 'Especialidade': 'Ortopedia'},
           {'paciente': 'beatriz', 'Especialidade': 'Cardiologia'},
           {'paciente': 'joao', 'Especialidade': 'Cardiologia'} 
        ]

        resultado = especialidade_top(consultas)
        print (f'Especialidade mais frequente: {resultado}')

        main()