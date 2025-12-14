N = int(input())
edge = 1
while True:
    volume = edge ** 3
    if volume > N:
        break
    print(volume, end=' ')
    edge += 1