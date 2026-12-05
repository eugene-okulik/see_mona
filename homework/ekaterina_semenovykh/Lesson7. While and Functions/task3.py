def calc(string):
    string_index = string.index(':')
    sliced = string[string_index:]
    clean = sliced.lstrip(': ')
    print(int(clean) + 10)


calc('результат операции: 42')
calc('результат операции: 54')
calc('результат работы программы: 209')
calc('результат: 2')
