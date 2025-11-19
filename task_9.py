def pull_lever(lever_number):
    if lever_number == 1:
        print("Щелчок")
    elif lever_number == 2:
        print("Скрип")
    elif lever_number == 3:
        print("Грохот")
    else:
        print('Ничего не произошло')


pull_lever(2)
pull_lever(1)
pull_lever(3)