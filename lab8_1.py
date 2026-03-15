st = input("Введіть рядок: ")

amount = st.count("w") + st.count("W")

if amount > 3:
    print("Рядок містить більше, ніж 3 літери W")
elif amount == 3:
    print("Рядок містить три літери W")
else:
    print("Рядок містить менше, ніж 3 літери W")