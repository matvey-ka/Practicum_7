n = int(input())
questions = 0
pow_result = 1
while pow_result < n:
    questions += 1
    pow_result *= 2
print(questions)