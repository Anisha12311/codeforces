# input
# 3   - number of problems
# 1 1 0  1 means agree, 0 not agree
# 1 1 1
# 1 0 0


def team(t1, t2, t3, c):
    if t1 + t2 + t3 >= 2:
        c += 1
    return c
n = int(input())
count = 0
for _ in range(n):
    t1, t2, t3 = (input().split())
    count = team(int(t1), int(t2), int(t3), count)
    print(count)
    