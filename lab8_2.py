st = input("Введіть рядок: ")

stList = st.split()
n = len(stList[0])
finalList = []

for i in stList:
    if len(i) == n:
        finalList.append(i)

print(finalList)