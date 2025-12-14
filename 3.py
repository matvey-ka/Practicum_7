import math

isSquare = False
while not isSquare:
    number = int(input())
    root = math.isqrt(number)
    if root ** 2 == number:
        print(f'Число {number} является полным квадратом')
        isSquare = True
    else:
        print(f'Число {number} не является полным квадратом')
