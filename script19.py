text = input("کلمه دلخواه را وارد کن: ")
result = ""
for b in text:
    if b not in result:
        result += b
print(result)
