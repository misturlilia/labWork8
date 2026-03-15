st = input("Введіть рядок: ")

stList = st.split()
stList.reverse()

newSt = ""
for i in stList:
    newSt = newSt + i + " "
print(f"Зворотній порядок: {newSt}")