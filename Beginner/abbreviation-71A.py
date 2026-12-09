def abbreviation(word):
    n = len(word)
    if n <= 10:
        return word
    else:
        return f"{word[0] + str(n-2)  + word[-1] }"

n = int(input())

for _ in range(n):
    word = input()
    print(abbreviation(word))

# result = abbreviation("pneumonoultramicroscopicsilicovolcanoconiosis")
# print(result)
