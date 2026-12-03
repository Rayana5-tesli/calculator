while True:
    number1 = input('Enter first number')
    try:
        number1 = int(number1)
        break
    except:
        print('Введите число')
        continue

while True:
    number2 = input('Enter second number')
    try:
        number2 = int(number2)
        break
    except:
        print('Введите число')
        continue
while True:
    #Просим пользователя ввести 3 число
    number3 = input('Enter third number')
    #Пробуем выполнить опасный код - код который может привести к ошибке
    try:
        number3 = int(number3)#Переводим в число
        break
    #Если произошла ошибка ,то мы поговорим пользователя ввести число заново
    except:
        print('Введите число')
        continue#Запускает цикл сначало

while True:
    operator = input('Enter operator')

    if (operator == '+' or operator == '-' or
            operator == '*' or operator == '/' or operator == '//' or operator == '%' or operator == '**'):
        break

while True:
        operator2 = input('Enter second operator')

        if (operator2 == '+' or operator2 == '-' or
                operator2 == '*' or operator2 == '/' or operator2 == '//' or operator2 == '%' or operator2 == '**'):
                break






result = 0
if operator == '+':
    result = number1 + number2
elif operator == '-':
    result = number1 - number2
elif operator == '//':
    try:
        result = number1 // number2
    except:
        print('На ноль делить нельзя')
elif operator == '/':
    try:
        result = number1 / number2
    except:
        print('На ноль делить нельзя')
elif operator == '*':
    result = number1 * number2
elif operator == '**':
    result = number1 ** number2
elif operator == '%':
    result = number1 % number2

if operator2 == '+':
    result = result + number3
elif operator2 == '-':
    result = result - number3
elif operator2 == '//':
    result = result // number3
elif operator2 == '/':
    result = result / number3
elif operator2 == '*':
    result = result * number3
elif operator2 == '**':
    result = result ** number3
elif operator2 == '%':
    result = result % number3
print(result)
if result > 9:
    print(f'Получилось большое число {result}!')

