
def operation(val,c):
    
    if val == 'X++' or val == '++X':
        c += 1
    elif val == '--X' or val == 'X--':
        c-=1
    return c

n = int(input())
count = 0
for _ in range(n):
    bit = input()
    count = operation(bit, count)
print(count)