summa = 500000000
parol = 1111


print("1. O'zbekcha")
print("2. English")
print("3. Rus tili")
lang = int(input("Tilni tanlang / Select language/ Выберите язык: "))

a = 1
if lang == 1:
    if a == 1:
        print("Hush kelibsiz")

    u = 3
    while u > 0:
        pin = int(input("Iltimos parolni kiriting: "))
        if pin == parol:
            print("1. Naqd pul yechish")
            print("2. Hisobdagi mabllag`ni ko`rish")
            print("3. Pul o`tkazmalar")
            print("4. Parolni almashtirish")
            print("5. Kartani chiqarish")
            break
        else:
            u -= 1
            print("Noto'g'ri parol")
    if u == 0:
        print("Kartangiz  biloklandi! Bu ish buyicha bankka murojat qilishingiz mumkin!")

    t = int(input(">>> "))
    if t == 1:
        p = int(input('Summani kiriting: '))
        print(summa - p, "so'm pulingiz qoldi")

    if t == 2:
        print(summa)

    if t == 3:
        card = input("Karta raqamni kiriting: ")
        if len(card) != 16:
            print("Carta raqam xato")
            exit()
        click = int(input("O'tkazmoqchi bo'lgan summangizni kiriting: "))
        if click > summa:
            print("Amaliyotni bajarib bo'lmadi!")
        else:
            print('Amaliyot bajarildi')

    if t == 4:
        oldpin = int(input("Eski parolni kiriting: "))
        if oldpin == parol:
            while True:
                newpin = int(input("Yangi parolni kiriting: "))
                newpin2 = int(input("Yangi parolni qayta kiriting: "))
                if newpin == newpin2:
                    parol = newpin
                    print("Amaliyot bajarildi")
                    break
                else:
                    print("Yangi parolni qayta kiriting: ")
        else:
            print("Eski parol xato")
    if t == 5:
        print ('Marhamat kartani oling!')



elif lang == 2:
    if a == 1:
        print("Welcome")

    u = 3
    while u > 0:
        pin = int(input("Please enter the PIN: "))
        if pin == parol:
            print("1. Withdraw cash")
            print("2. Check account balance")
            print("3. Money transfers")
            print("4. Change PIN")
            print("5. Eject card")
            break
        else:
            u -= 1
            print("Incorrect PIN")
    if u == 0:
        print("Your card is blocked! Please contact your bank!")

    t = int(input(">>> "))
    if t == 1:
        p = int(input("Enter the amount: "))
        print(summa - p, "UZS left")

    if t == 2:
        print(summa)

    if t == 3:
        card = input("Enter the card number: ")
        if len(card) != 16:
            print("Invalid card number")
            exit()
        click = int(input("Enter the amount to transfer: "))
        if click > summa:
            print("Transaction failed!")
        else:
            print("Transaction completed")

    if t == 4:
        oldpin = int(input("Enter old PIN: "))
        if oldpin == parol:
            while True:
                newpin = int(input("Enter new PIN: "))
                newpin2 = int(input("Re-enter new PIN: "))
                if newpin == newpin2:
                    parol = newpin
                    print("Operation completed")
                    break
                else:
                    print("Re-enter the new PIN:")
        else:
            print("Old PIN is incorrect")
    if t == 5:
        print("Please take your card!")

else:
    if a == 3:
        print("Добро пожаловать")

    u = 3
    while u > 0:
        pin = int(input("Пожалуйста, введите PIN-код: "))
        if pin == parol:
            print("1. Снять наличные")
            print("2. Проверить баланс")
            print("3. Денежные переводы")
            print("4. Сменить PIN-код")
            print("5. Извлечь карту")
            break
        else:
            u -= 1
            print("Неверный PIN")
    if u == 0:
        print("Ваша карта заблокирована! Обратитесь в банк.")

    t = int(input(">>> "))
    if t == 1:
        p = int(input("Введите сумму: "))
        print(summa - p, "сум осталось на вашем счету")

    if t == 2:
        print(summa)

    if t == 3:
        card = input("Введите номер карты: ")
        if len(card) != 16:
            print("Неверный номер карты")
            exit()
        click = int(input("Введите сумму перевода: "))
        if click > summa:
            print("Операция не выполнена!")
        else:
            print("Операция выполнена")

    if t == 4:
        oldpin = int(input("Введите старый PIN-код: "))
        if oldpin == parol:
            while True:
                newpin = int(input("Введите новый PIN-код: "))
                newpin2 = int(input("Повторите новый PIN-код: "))
                if newpin == newpin2:
                    parol = newpin
                    print("Операция выполнена")
                    break
                else:
                    print("Повторите ввод нового PIN-кода")
        else:
            print("Неверный старый PIN-код")



            #
            # a = int(input())
            # b = int(input())
            # natija = 0
            # manfiy = 0
            # if b < 0:
            #     b = -b
            #     manfiy = 1
            #
            # if b == 1: natija = a
            # if b == 2: natija = a + a
            # if b == 3: natija = a + a + a
            # if b == 4: natija = a + a + a + a
            # if b == 5: natija = a + a + a + a + a
            # if b == 6: natija = a + a + a + a + a + a
            # if b == 7: natija = a + a + a + a + a + a + a
            # if b == 8: natija = a + a + a + a + a + a + a + a
            # if b == 9: natija = a + a + a + a + a + a + a + a + a
            # if b == 10: natija = a + a + a + a + a + a + a + a + a + a
            # if manfiy == 1:
            #     natija = -natija
            # print(natija)
            #









