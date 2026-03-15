st = input("Введіть рядок: ")

stList = st.split()
first_word = stList[0]

result = []
for i in stList:
    same_letters = True

    for letter in i:
        if letter not in first_word:
            same_letters = False
            break

    if same_letters == True:
        result.append(i)

finalSt = ""
for i in result:
    finalSt = finalSt + i + " "

print(f"Слова з тими ж літерами, що має перше слово: {finalSt}")
