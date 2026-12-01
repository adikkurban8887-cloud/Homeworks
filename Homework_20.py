# 1-vazifa: 1 dan 10 gacha sonlar
son = 1
while son <= 10:
    print(son)
    son += 1

# 2-vazifa: 1 dan 20 gacha juft sonlar
son = 1
while son <= 20:
    if son % 2 == 0:
        print(son)
    son += 1

# 3-vazifa: 1 dan 5 gacha sonlar kvadrati
for son in range(1, 6):
    print(f"{son} ning kvadrati: {son ** 2}")

# 4-vazifa: 10 dan 1 gacha teskari sanash
son = 10
while son >= 1:
    print(son)
    son -= 1

# 5-vazifa: 0 kiritilmaguncha son ishorasini aniqlash
while True:
    son = int(input("Son kiriting: "))
    if son > 0:
        print("Musbat son")
    elif son < 0:
        print("Manfiy son")
    else:
        print("Dastur tugadi!")
        break

# 6-vazifa: "Sardor" uchraganda toxtatish
names = ["Ali", "Vali", "Sardor", "Aziz", "Malika"]
for name in names:
    if name == "Sardor":
        break
    print(name)

# 7-vazifa: Manfiy sonlarni tashlab ketish
numbers = [5, -3, 8, -1, 10, 4]
for num in numbers:
    if num < 0:
        continue
    print(num)

# 8-vazifa: Yigindi 100 dan oshganda toxtatish
numbers = [10, 20, 30, 50, 40, 15]
yigindi = 0
for num in numbers:
    yigindi += num
    print(yigindi)
    if yigindi > 100:
        print("Yig'indi 100 dan oshdi!")
        break

# 9-vazifa: Cheksiz menyuni 2 bosilganda toxtatish
while True:
    print("1. Salom\n2. Chiqish")
    tanlov = input("Tanlang: ")
    if tanlov == "1":
        print("Salom!")
    elif tanlov == "2":
        print("Dastur tugadi!")
        break

