text = input("کلمه دلخواه را وارد کن: ")
count = 0
for f in text:
    if f in "aeiouAEIOU":
        count += 1
print("  تعداد حروف صدادار:", count)
