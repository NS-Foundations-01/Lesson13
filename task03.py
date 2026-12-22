
Oquvchilar = {
    1: {"surname": "Valiev", "name": "Ali", "age": 15, "group": 2},
    2: {"surname": "Aliev", "name": "Vali", "age": 18, "group": 3},
    3: {"surname": "Mirzo", "name": "Ulukbek", "age": 10, "group": 5},
    4: {"surname": "Oriev", "name": "Abdullo", "age": 12, "group": 1},
    5: {"surname": "Shodmonov", "name": "Shodmon", "age": 18, "group": 3},
    6: {"surname": "Sergeivich", "name": "Putin", "age": 13, "group": 4},
    7: {"surname": "Alieva", "name": "Guli", "age": 8, "group": 2},
    8: {"surname": "Ergasheva", "name": "Shagzoda", "age": 11, "group": 1},
    9: {"surname": "Balieva", "name": "Maryam", "age": 20, "group": 3},
    10: {"surname": "Xoshimov", "name": "Utkir", "age": 18, "group": 5}
}

baholar = {
    1: [5, 3, 5],
    2: [2, 2, 4],
    3: [5, 5, 5],
    4: [3, 3, 5],
    5: [2, 3, 4],
    6: [5, 2, 1],
    7: [1, 1, 5],
    8: [5, 4, 5],
    9: [3, 4, 5],
    10: [5, 5, 5]
}


while True:

    print("""
========== O'QUV MARKAZI BOSHQARUV TIZIMI ==========

1. Yangi o'quvchi qo'shish
2. Barcha o'quvchilarni ko'rish
3. O'quvchini ID orqali qidirish
4. O'quvchini o'chirish
5. O'quvchi ma'lumotlarini tahrirlash
6. O'quvchining baholarini kiritish
7. O'rtacha bahoni hisoblash
8. Eng yuqori baho olgan o'quvchini aniqlash
9. Guruhlar bo'yicha o'quvchilarni saralash
0. Chiqish

====================================================
""")

    menu = int(input("Menyuni tanlang ---> "))
    if menu == 1:

        oquvchi_id = int(input("Yangi o'quvchi ID sini kiriting: "))

        if oquvchi_id in Oquvchilar:
            print("Bu ID allaqachon mavjud!")

        else:
            surname = input("Familiyasini kiriting: ")
            name = input("Ismini kiriting: ")
            age = int(input("Yoshini kiriting: "))
            group = int(input("Guruhini kiriting: "))

            Oquvchilar[oquvchi_id] = {
                "surname": surname,
                "name": name,
                "age": age,
                "group": group
            }

            baholar[oquvchi_id] = []

            print("Yangi o'quvchi muvaffaqiyatli qo'shildi!")

    # 2. Barcha o'quvchilarni ko'rish
    elif menu == 2:

        if len(Oquvchilar) == 0:
            print("O'quvchilar mavjud emas!")

        else:
            for id, oquvchi in Oquvchilar.items():

                print("-------------------------")
                print(f"ID: {id}")
                print(f"Ism: {oquvchi['name']}")
                print(f"Familiya: {oquvchi['surname']}")
                print(f"Yosh: {oquvchi['age']}")
                print(f"Guruh: {oquvchi['group']}")

    # 3. ID orqali o'quvchini qidirish
    elif menu == 3:

        oquvchi_id = int(input("O'quvchi ID sini kiriting: "))

        if oquvchi_id in Oquvchilar:

            oquvchi = Oquvchilar[oquvchi_id]

            print("-------------------------")
            print(f"ID: {oquvchi_id}")
            print(f"Ism: {oquvchi['name']}")
            print(f"Familiya: {oquvchi['surname']}")
            print(f"Yosh: {oquvchi['age']}")
            print(f"Guruh: {oquvchi['group']}")

        else:
            print("O'quvchi topilmadi!")

    # 4. O'quvchini o'chirish
    elif menu == 4:

        oquvchi_id = int(input("O'chirmoqchi bo'lgan o'quvchi ID sini kiriting: "))

        if oquvchi_id in Oquvchilar:

            del Oquvchilar[oquvchi_id]
            del baholar[oquvchi_id]

            print("O'quvchi muvaffaqiyatli o'chirildi!")

        else:
            print("O'quvchi topilmadi!")

    # 5. O'quvchi ma'lumotlarini tahrirlash
    elif menu == 5:

        oquvchi_id = int(input("O'quvchi ID sini kiriting: "))

        if oquvchi_id in Oquvchilar:

            Oquvchilar[oquvchi_id]["surname"] = input("Yangi familiya: ")
            Oquvchilar[oquvchi_id]["name"] = input("Yangi ism: ")
            Oquvchilar[oquvchi_id]["age"] = int(input("Yangi yosh: "))
            Oquvchilar[oquvchi_id]["group"] = int(input("Yangi guruh: "))

            print("O'quvchi ma'lumotlari yangilandi!")

        else:
            print("O'quvchi topilmadi!")

    # 6. O'quvchining baholarini kiritish
    elif menu == 6:

        oquvchi_id = int(input("O'quvchi ID sini kiriting: "))

        if oquvchi_id in Oquvchilar:

            for i in range(3):

                baho = int(input(f"{i + 1}-bahoni kiriting: "))

                baholar[oquvchi_id].append(baho)

            print("Baholar muvaffaqiyatli kiritildi!")
            print("Baholar:", baholar[oquvchi_id])

        else:
            print("O'quvchi topilmadi!")

    # 7. O'rtacha bahoni hisoblash
    elif menu == 7:

        oquvchi_id = int(input("O'quvchi ID sini kiriting: "))

        if oquvchi_id in Oquvchilar:

            if len(baholar[oquvchi_id]) > 0:

                ortacha = sum(baholar[oquvchi_id]) / len(baholar[oquvchi_id])

                print("O'quvchi:", Oquvchilar[oquvchi_id]["name"])
                print("Baholar:", baholar[oquvchi_id])
                print("O'rtacha baho:", round(ortacha, 2))

            else:
                print("O'quvchining baholari mavjud emas!")

        else:
            print("O'quvchi topilmadi!")

    # 8. Eng yuqori baho olgan o'quvchini aniqlash
    elif menu == 8:

        eng_yuqori = 0
        eng_yaxshi_oquvchi = None

        for id, baho in baholar.items():

            if len(baho) > 0:

                ortacha = sum(baho) / len(baho)

                if ortacha > eng_yuqori:
                    eng_yuqori = ortacha
                    eng_yaxshi_oquvchi = id

        if eng_yaxshi_oquvchi != None:

            oquvchi = Oquvchilar[eng_yaxshi_oquvchi]

            print("Eng yuqori natija egasi:")
            print("Ism:", oquvchi["name"])
            print("Familiya:", oquvchi["surname"])
            print("Guruh:", oquvchi["group"])
            print("O'rtacha baho:", round(eng_yuqori, 2))

        else:
            print("Hali baholar mavjud emas!")

    # 9. Guruhlar bo'yicha o'quvchilarni saralash
    elif menu == 9:

        guruh = int(input("Guruh raqamini kiriting: "))

        topildi = False

        for id, oquvchi in Oquvchilar.items():

            if oquvchi["group"] == guruh:

                print("-------------------------")
                print("ID:", id)
                print("Ism:", oquvchi["name"])
                print("Familiya:", oquvchi["surname"])
                print("Yosh:", oquvchi["age"])

                topildi = True

        if topildi == False:
            print("Bu guruhda o'quvchilar mavjud emas!")

    # 0. Dasturdan chiqish
    elif menu == 0:

        print("Dastur tugatildi. Xayr!")
        break

    else:
        print("Noto'g'ri menyu tanlandi!")
