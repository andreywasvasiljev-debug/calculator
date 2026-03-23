print('Привет,выбери что мне сделать')

while True:
    print("Выбери что мне сделать еще раз\nСложение: + \nВычитание: - \nУмножение: * \nДиление: /")
    start = input("")
    print("Веди первое чистно:")
    nun = input("")
    print("Введи второе число:")
    nun2 = input("")

    if start == "+":
        result = float(nun) + float(nun2)
        print(f"{nun} + {nun2} = {result}")
    if start == "-":
        result = float(nun) - float(nun2)
        print(f"{nun} - {nun2} = {result}")
    if start == "*":
        result = float(nun) * float(nun2)
        print(f"{nun} * {nun2} = {result}")
    if start == "/":
        result = float(nun) / float(nun2)
        print(f"{nun} / {nun2} = {result}")
        print(result)
