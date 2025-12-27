'''
1 Analizador de notas

Escribe un programa que:

* Pida al usuario las calificaciones de los alumnos de una clase (hasta que escriba `"fin"`).
* Guarde las notas en una lista de números.
* Implemente funciones para:
  * Calcular la media, la nota máxima y la mínima.
  * Contar cuántos alumnos han aprobado (nota ≥ 5).
* Devuelva un resumen con todos estos datos.
'''
def guarda_nota(valor, lista = None):
        if lista is None:
            lista = []
            
        lista.append(int(valor))

        return lista

def calcula_media(lista = None):
        if lista is None:
            lista = []


        tupl = (sum(lista) / len(lista),min(lista),max(lista))  
        return tupl
                
     
def cuenta_apro(lista= None):
        if lista is None:
            lista = []

        cuantos = sum(1 for elemento in lista if elemento >= 5)

        # cuantos = 0
        # num = len (lista)
        # for i in range(0,num):
        #     if lista[i] >= 5:
        #         cuantos += 1
        return cuantos

control = True
notas = []

while control:
    nota = input('\nIntroduzca calificaciones, para terminar escriba "fin" ')
    try:
        if nota.lower() == 'fin':
            control = False
        else:
            notaNum = int(nota)
            guarda_nota(nota,notas)
    except ValueError:
        print(f'\nLa opción introducida es erronea, debe ser un valor numérico')

       
if len(notas) > 0:
    aprobados = cuenta_apro(notas)
    # print(f' aprobados  {aprobados }')    
    tupl_media = calcula_media(notas)
    print(f' tupl_media {tupl_media}')
    media = tupl_media[0]
    max = tupl_media[2]
    min = tupl_media[1]

else:
     aprobados = 0
     max = 0
     min = 0
     media = 0
    
print(f' En la clase se han obtenido las notas siguientes: {notas}')
print(f' De las cuales son aprobados: {aprobados}')
print(f' La nota máxima es: {max}')
print(f' La nota mínima es: {min}')
print(f' La nota media es: {media}')