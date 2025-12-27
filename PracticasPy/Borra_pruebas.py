import os
if os.name == 'nt':
    os.system('cls')
else:
    os.system('clear')

control = True


while control:
    print(f'control antes {control}')
    # uno = input('valor: ')
    # print(f'uno: {uno}')

    pre = input('0 para salir: ')
    print(f'pre {pre}')
    
    print(f'control antes {control}')
    print(f'iguladad pre = 0 ante {pre == '0'}')
    
    control = True if pre == '0' else False
    print(f'pre 00 {pre}')
    print(f'iguladad pre = 0 00 {pre == '0'}')    
    print(f'control 00 {control}')

    if pre == '0':
        control = False

    print(f'pre {pre}')
    print(f'iguladad pre = 0 desp {pre == '0'}')    
    print(f'tipo pre {type(pre)}')
    print(f'tipo control {type(control)}')      
    print(f'control desp {control}')



