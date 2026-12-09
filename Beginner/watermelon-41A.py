def even_parts(w):
    if w > 3 and w % 2 == 0:
        return "YES"
    else:
        return "NO"

result = even_parts(5)
print(result)