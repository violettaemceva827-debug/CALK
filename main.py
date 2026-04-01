a = float(input('Введите первое число'))
b = float(input('Введите второе число'))
action= input('Введите действие (+ - / =): ')


while True:
    action = input('Введите действие (+ - / =): ')
    result = 0
    if action == '+':
        result = a + b
    elif action == '-':
        result = a - b
    elif action == '/':
        result = a / b
    elif action == '*':
        result = a * b
    else :
        print('Вы ввели неправильное значение')
        continue

    print(result)  
    break

