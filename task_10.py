chests = ['золото', 'камни', 'сокровище']

while True:
    x = int(input("Введите номер сундука:\n"))
    if x == chests.index('сокровище') + 1:
        print('Поздравляю, ты нашёл сокровище!')
        break
    elif x == chests.index('золото') + 1:
        print('Ты нашёл золото!')
    elif x == chests.index('камни') + 1:
        print('Ты нашёл камни!')
    else:
        print('Здесь всего 3 сундука!')