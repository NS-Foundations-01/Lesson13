from db04 import bemorlar, shifokorlar, qabullar, qabul_id, bemor_id



def bemor_qoshish():

    global bemor_id

    ism = input("Bemor ismini kiriting: ")
    familiya = input("Bemor familiyasini kiriting: ")
    yosh = int(input("Bemor yoshini kiriting: "))
    telefon = input("Telefon raqamini kiriting: ")

    yangi_bemor = {
        "id": bemor_id,
        "ism": ism,
        "familiya": familiya,
        "yosh": yosh,
        "telefon": telefon
    }

    bemorlar.append(yangi_bemor)

    print("Bemor muvaffaqiyatli qo'shildi!")
    print("Bemor ID:", bemor_id)

    bemor_id += 1


def barcha_bemorlar():

    if len(bemorlar) == 0:
        print("Bemorlar ro'yxati bo'sh!")

    else:
        for bemor in bemorlar:

            print("----------------------")
            print("ID:", bemor["id"])
            print("Ism:", bemor["ism"])
            print("Familiya:", bemor["familiya"])
            print("Yosh:", bemor["yosh"])
            print("Telefon:", bemor["telefon"])


def bemor_qidirish():

    qidir_id = int(input("Bemor ID sini kiriting: "))


    for bemor in bemorlar:

        if bemor["id"] == qidir_id:

            print("Bemor topildi!")
            print("ID:", bemor["id"])
            print("Ism:", bemor["ism"])
            print("Familiya:", bemor["familiya"])
            print("Yosh:", bemor["yosh"])
            print("Telefon:", bemor["telefon"])


        else:
            print("Bunday IDli bemor mavjud emas!") 

    


def bemor_tahrirlash():

    qidir_id = int(input("Tahrirlanadigan bemor ID sini kiriting: "))


    for bemor in bemorlar:

        if bemor["id"] == qidir_id:

            print("Yangi ma'lumotlarni kiriting:")

            bemor["ism"] = input("Yangi ism: ")
            bemor["familiya"] = input("Yangi familiya: ")
            bemor["yosh"] = int(input("Yangi yosh: "))
            bemor["telefon"] = input("Yangi telefon: ")

            print("Bemor ma'lumotlari yangilandi!")

        else:
            print("Bunday IDli bemor mavjud emas!")


def bemor_ochirish():

    qidir_id = int(input("O'chiriladigan bemor ID sini kiriting: "))

    for bemor in bemorlar:

        if bemor["id"] == qidir_id:

            bemorlar.remove(bemor)

            print("Bemor ro'yxatdan o'chirildi!")

        else:
            print("Bunday IDli bemor mavjud emas!")

            

def shifokorlar_royxati():

    print("====== SHIFOKORLAR ======")

    for shifokor in shifokorlar:

        print("----------------------")
        print("ID:", shifokor["id"])
        print("Ism:", shifokor["ism"])
        print("Familiya:", shifokor["familiya"])
        print("Mutaxassislik:", shifokor["mutaxassislik"])





def bemor_biriktirish():

    bemor_id = int(input("Bemor ID sini kiriting: "))
    shifokor_id = int(input("Shifokor ID sini kiriting: "))


    for bemor in bemorlar:

        if bemor["id"] == bemor_id:
            bemor_topildi = True

    for shifokor in shifokorlar:

        if shifokor["id"] == shifokor_id:
            shifokor_topildi = True

    if bemor_topildi == False:
        print("Bemor topilmadi!")

    elif shifokor_topildi == False:
        print("Shifokor topilmadi!")

    else:

        yangi_qabul = {
            "id": None,
            "bemor_id": bemor_id,
            "shifokor_id": shifokor_id
        }

        qabullar.append(yangi_qabul)

        print("Bemor shifokorga biriktirildi!")



def qabul_vaqti():

    bemor_id = int(input("Bemor ID sini kiriting: "))

    

    for qabul in qabullar:

        if qabul["bemor_id"] == bemor_id:

            sana = input("Qabul sanasi (kun.oy.yil): ")
            vaqt = input("Qabul vaqti (soat:daqiqa): ")

            qabul["sana"] = sana
            qabul["vaqt"] = vaqt

            qabul["id"] = qabul_id

            print("Qabul vaqti belgilandi!")

          

        else:
            print("Bu bemor hali shifokorga biriktirilmagan!")



def shifokor_bemorlar():

    shifokor_id = int(input("Shifokor ID sini kiriting: "))


    for shifokor in shifokorlar:

        if shifokor["id"] == shifokor_id:

            print("Shifokor:", shifokor["ism"], shifokor["familiya"])

            for qabul in qabullar:

                if qabul["shifokor_id"] == shifokor_id:

                    for bemor in bemorlar:

                        if bemor["id"] == qabul["bemor_id"]:

                            print("------------------")
                            print("Bemor:", bemor["ism"])
                            print("Familiya:", bemor["familiya"])
                            print("Telefon:", bemor["telefon"])

        else:
            print("Shifokor topilmadi!")


def barcha_qabullar():

    if len(qabullar) == 0:
        print("Hozircha qabullar mavjud emas!")

    else:

        for qabul in qabullar:

            print("----------------------")

            print("Qabul ID:", qabul["id"])
            print("Bemor ID:", qabul["bemor_id"])
            print("Shifokor ID:", qabul["shifokor_id"])

            if "sana" in qabul:
                print("Sana:", qabul["sana"])
                print("Vaqt:", qabul["vaqt"])

            else:
                print("Qabul vaqti hali belgilanmagan!")