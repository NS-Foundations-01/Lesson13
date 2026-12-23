from db05 import (
    xonalar,
    mijozlar,
    mijoz_id,
    bronlar,
    bron_id,
    cash
)

def barcha_xonalar():

    for xona in xonalar:

        print("----------------------")
        print("Xona raqami:", xona["raqam"])
        print("Xona turi:", xona["turi"])
        print("Narxi:", xona["narx"], "so'm")
        print("Holati:", xona["holat"])



def bosh_xonalar():

    for xona in xonalar:

        if xona["holat"] == "Bosh":

            print("----------------------")
            print("Xona:", xona["raqam"])
            print("Turi:", xona["turi"])
            print("Narxi:", xona["narx"], "so'm")

        else:
            print("Bo'sh xonalar mavjud emas!")



def xona_qidirish():

    xona_raqam = int(input("Xona raqamini kiriting: "))

    for xona in xonalar:

        if xona["raqam"] == xona_raqam:

            print("Xona topildi!")
            print("Raqami:", xona["raqam"])
            print("Turi:", xona["turi"])
            print("Narxi:", xona["narx"])
            print("Holati:", xona["holat"])

          

        else:
            print("Bunday xona mavjud emas!")



def mijoz_qoshish():
    global mijoz_id

    ism = input("Mijoz ismi: ")
    familiya = input("Mijoz familiyasi: ")
    telefon = input("Telefon raqami: ")

    yangi_mijoz = {
        "id": mijoz_id,
        "ism": ism,
        "familiya": familiya,
        "telefon": telefon
    }

    mijozlar.append(yangi_mijoz)

    print("Mijoz muvaffaqiyatli qo'shildi!")

    mijoz_id += 1


def xona_bron_qilish():

    global bron_id

    mijoz_id = int(input("Mijoz ID sini kiriting: "))
    xona_raqam = int(input("Xona raqamini kiriting: "))

    mijoz_topildi = False
    xona_topildi = False

    for mijoz in mijozlar:

        if mijoz["id"] == mijoz_id:
            mijoz_topildi = True

    for xona in xonalar:

        if xona["raqam"] == xona_raqam:

            xona_topildi = True

            if xona["holat"] == "Band":
                print("Bu xona band!")


    if mijoz_topildi == False:
        print("Mijoz topilmadi!")

    elif xona_topildi == False:
        print("Xona topilmadi!")

    else:

        kun = int(input("Necha kun yashaydi: "))
        tolov_summasi = xona['narxi'] * kun
        tolov_sum={
            "id": bron_id,
            "tolov":tolov_summasi
            }

        cash.append(tolov_sum)
        print(tolov_summasi)
        tolov = int(input("To'lovni kiriting -> "))

        yangi_bron = {
            "id": bron_id,
            "mijoz_id": mijoz_id,
            "xona_raqam": xona_raqam,
            "kun": kun,
            "tolov": tolov,
            "holat": "Faol"
        }

        bronlar.append(yangi_bron)

        for xona in xonalar:

            if xona["raqam"] == xona_raqam:
                xona["holat"] = "Band"

        print("Xona muvaffaqiyatli bron qilindi!")
        print("Bron ID:", bron_id)

        bron_id += 1



def xona_boshatish():

    bron_id = int(input("Bron ID sini kiriting: "))


    for bron in bronlar:

        if bron["id"] == bron_id and bron["holat"] == "Faol":

            kun = int(input("Haqiqiy yashagan kunlari: "))

            if kun < 1:
                print("Kun kamida 1 bo'lishi kerak!")
                return

            bron["kun"] = kun

            for xona in xonalar:

                if xona["raqam"] == bron["xona_raqam"]:

                    jami = xona["narx"] * kun
                    if bron_id in cash:
                        print(cash['id'], cash['tolov'])
                        qaytim = cash['tolov'] - jami
                        print(qaytim)


                    

                        xona["holat"] = "Bosh"

            bron["holat"] = "Yakunlangan"

            print("Xona bo'shatildi!")
            print("Yashagan kunlari:", kun)
            print("Umumiy to'lov:", jami, "so'm")



        else:
            print("Faol bron topilmadi!")



def bron_qilingan_xonalar():

    for bron in bronlar:

        if bron["holat"] == "Faol":

            print("----------------------")
            print("Bron ID:", bron["id"])
            print("Mijoz ID:", bron["mijoz_id"])
            print("Xona raqami:", bron["xona_raqam"])
            print("Kun:", bron["kun"])

            

        else:
            print("Bron qilingan xonalar mavjud emas!")

def barcha_bronlar():

    if len(bronlar) == 0:

        print("Bronlar tarixi mavjud emas!")

    else:

        for bron in bronlar:

            print("----------------------")

            print("Bron ID:", bron["id"])
            print("Mijoz ID:", bron["mijoz_id"])
            print("Xona:", bron["xona_raqam"])
            print("Yashagan kun:", bron["kun"])
            print("To'lov:", bron["tolov"])
            print("Holat:", bron["holat"])