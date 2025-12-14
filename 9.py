N, K, R = map(int, input().split())
day = 1
while N < R:
    day += 1
    N = N + (N * (K / 100))
print(day)
