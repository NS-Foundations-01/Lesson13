products={
   1: {"name": "kiyim", "price": 500, "stock": 10},
   2: {"name": "futbolka", "price": 150, "stock": 35},
   3: {"name": "archa", "price": 150_000, "stock": 5},
   4: {"name": "naski", "price": 25, "stock": 23},
   5: {"name": "shapka", "price": 55, "stock": 6},
   6: {"name": "gul", "price": 100, "stock": 7}
}

savatcha = {
   
}

while True:
    print("""
======== ONLINE DOKON ========
1.Mahsulotlar royxatini korish.
2.Mahsulotni nomi boyicha qidirish.
3.Savatchaga mahsulot qoshish.
4.Savatchadan mahsulot ochirish.
5.Mahsulot miqdorini ozgartirish.
6.Savatchadagi mahsulotlarni korish.
7.Umumiy summani hisoblash.
8.Xaridni amalga oshirish.
9.Dasturdan chiqish.
""")

    menu=int(input("mahsulotlarni idsini kiriting -->> "))

    if menu == 1:
        for id, product in products.items():
         print(f"id:{id}")
         print(f"name: {product['name']}")
         print(f"price: {product['price']} $")
         print(f"stock: {product['stock']}")

    elif menu == 2:
         product_id = int(input("Qoshmoqchi bolgan mahsulatni kiriting -->> "))     
         if product_id in products:   
            product = products[product_id]
            print(f"id:{product_id}")
            print(f"name: {product["name"]}")
            print(f"price: {product["price"]}")
            print(f"stock: {product["stock"]}")

         else:
            print("Bunday ID da mahsulot mavjud emas!")

    elif menu == 3:
        product_id = int(input("mahsulotni ID sini kiriting -->>"))
        if product_id in products:
           product = products[product_id]
           print(f"id:{product}")
           print(f"name:{product["name"]}")
           print(f"price:{product["price"]}")
           print(f"stock:{product["stock"]}")

           soni = int(input("sonini kiriting -->>"))
           bor_soni = savatcha.get(product_id, 0)

           if soni <= 0:
              print("miqdor 0 dan katta bolishi kerak!")
           elif soni + bor_soni > product["stock"]:
              print(f"omdorda yetarli mahsulot yoq")
           else:
             savatcha[product_id] = bor_soni + soni
             print(f"{product['name']} ({soni} ta ) savatchaga qoshildi ")
             stock_qoldiq = product["stock"] - soni 
             product['stock'] = stock_qoldiq

        else:
            print("bunday ID da  mahsulot mavjud emas !")


    elif menu == 4 :
        product_id=int(input("Ochirmoqchi bolgan mahsulotni ID sini kiriting -->>"))
        if product_id in savatcha:
              del savatcha[product_id]
              print("mahsulot savatchadan ochirildi")
              print(savatcha)
        else:
             print("mahsulot savatchada yoq")

             print(f"name: {product["name"]}")
             print(f"price: {product["price"]}")
             print(f"stock: {product["stock"]}")

    elif menu == 5:
        product_id=str(input('mahsulotni miqdoroni ozgartiring -->>'))
        if product_id in product:
            savatcha[1]["miqdori"] = 10
            print(savatcha)

        else:
            print("mahsulotni miqdori orgarildi!")

    elif menu == 6:
        if len(savatcha) == 0:
                print("savatchada mahsulot mavjud emas!")
        else:
            for product_id, son in savatcha.items():
                product = products[product_id]

                summa = son * product['price']

                print(f"name: {product['name']}")
                print(f"price: {product['price']}$")
                print(f"stock: {son}")
                print(f"jami: {summa} $")
                print(f"----------------------------")

    elif menu == 7:
        product_id=int(input("umumiy summani kiriting -->>"))
        if product_id  in  savatcha:

          jami = sum(summa)

        print("Umumiy summa:", jami)    

    elif menu == 8:
         narx = int(input("Mahsulot narxini kiriting: "))
         soni = int(input("Mahsulot sonini kiriting: "))
         jami = narx * soni

         print("Umumiy summa:", jami)
         print("Xarid amalga oshirildi!")