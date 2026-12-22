pin = "1234"
balance = 1000000
history = []


def check_balance():
    print("Balans:", balance)


def add_money():
    global balance
    money = int(input("Pul miqdori: "))

    if money > 0:
        balance += money
        history.append("Hisob to'ldirildi: " + str(money))
        print("Pul qo'shildi!")
    else:
        print("Noto'g'ri summa!")


def withdraw():
    global balance
    money = int(input("Pul miqdori: "))

    if 0 < money <= balance:
        balance -= money
        history.append("Pul yechildi: " + str(money))
        print("Pul yechildi!")
    else:
        print("Balans yetarli emas!")


def transfer():
    global balance
    account = input("Hisob raqami: ")
    money = int(input("Pul miqdori: "))

    if 0 < money <= balance:
        balance -= money
        history.append("Pul o'tkazildi: " + str(money))
        print(account, "hisobiga pul o'tkazildi!")
    else:
        print("Balans yetarli emas!")


def show_history():
    for item in history:
        print(item)


def change_pin():
    global pin
    old_pin = input("Eski PIN: ")

    if old_pin == pin:
        pin = input("Yangi PIN: ")
        print("PIN o'zgartirildi!")
    else:
        print("PIN noto'g'ri!")


# LOGIN
while True:
    password = input("PIN kodni kiriting: ")

    if password == pin:
        print("Tizimga kirdingiz!")
        break
    else:
        print("PIN kod noto'g'ri!")


# MENU
while True:
    print("\n===== BANKOMAT =====")
    print("1. Balansni ko'rish")
    print("2. Hisobni to'ldirish")
    print("3. Pul yechish")
    print("4. Pul o'tkazish")
    print("5. Tranzaksiyalar tarixi")
    print("6. PIN kodni o'zgartirish")
    print("7. Chiqish")

    choice = input("Tanlang: ")

    if choice == "1":
        check_balance()
    elif choice == "2":
        add_money()
    elif choice == "3":
        withdraw()
    elif choice == "4":
        transfer()
    elif choice == "5":
        show_history()
    elif choice == "6":
        change_pin()
    elif choice == "7":
        print("Tizimdan chiqdingiz!")
        break
    else:
        print("Noto'g'ri tanlov!")