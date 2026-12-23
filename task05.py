
from task05_functions import (
    barcha_xonalar,
    bosh_xonalar,
    xona_qidirish,
    mijoz_qoshish,
    xona_bron_qilish,
    xona_boshatish,
    bron_qilingan_xonalar,
    barcha_bronlar
)


while True:

    print("""
    ========== MEHMONXONA TIZIMI ==========

    1. Barcha xonalarni ko'rish
    2. Bo'sh xonalarni ko'rish
    3. Xona raqami orqali qidirish
    4. Yangi mijoz qo'shish
    5. Xonani bron qilish
    6. Xonani bo'shatish
    7. Bron qilingan xonalarni ko'rish
    8. Barcha bronlar tarixini ko'rish

    0. Dasturdan chiqish

    =======================================
    """)

    menu = input("Menuni tanlang: ")

    if menu == "1":
        barcha_xonalar()

    elif menu == "2":
        bosh_xonalar()

    elif menu == "3":
        xona_qidirish()

    elif menu == "4":
        mijoz_qoshish()

    elif menu == "5":
        xona_bron_qilish()

    elif menu == "6":
        xona_boshatish()

    elif menu == "7":
        bron_qilingan_xonalar()

    elif menu == "8":
        barcha_bronlar()

    elif menu == "0":
        print("Dastur tugatildi!")
        break

    else:
        print("Noto'g'ri menu tanlandi!")
