from task04_functions import (
    bemor_qoshish,
    barcha_bemorlar,
    bemor_qidirish,
    bemor_tahrirlash,
    bemor_ochirish,
    shifokorlar_royxati,
    bemor_biriktirish,
    qabul_vaqti,
    shifokor_bemorlar,
    barcha_qabullar

)



while True:

    print("""
    ========== SHIFOXONA ==========
    
    1. Yangi bemor qo'shish
    2. Barcha bemorlarni ko'rish
    3. Bemorni ID orqali qidirish
    4. Bemor ma'lumotlarini tahrirlash
    5. Bemorni o'chirish
    6. Shifokorlar ro'yxati
    7. Bemorni shifokorga biriktirish
    8. Qabul vaqtini belgilash
    9. Shifokorga biriktirilgan bemorlar
    10. Barcha qabullar tarixi

    0. Dasturdan chiqish

    ===============================
    """)


    menu = int(input("Menuni kiriting-> "))

    if menu ==1:
        bemor_qoshish()

    elif menu == 2:
        barcha_bemorlar()

    elif menu == 3:
        bemor_qidirish()

    elif menu == 4:
        bemor_tahrirlash()

    elif menu == 5:
        bemor_ochirish()

    elif menu == 6:
        shifokorlar_royxati()

    elif menu == 7:
        bemor_biriktirish()

    elif menu == 8:
        qabul_vaqti()

    elif menu == 9:
        shifokor_bemorlar()

    elif menu == 10:
        barcha_qabullar()

    elif menu == 0:
        print("Xayr!")
        break

    else:
        print("Bunday menu mavjud emas!")



