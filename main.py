while True:
    print('Botga xush kelibsiz 😁')
    print('1. Salomlashish')
    print('2. Palindrom oyin')
    user = input('Menulardan birni tanlang: ')

    if user == '1':
        print('Salomlashish menusiga kirdingiz ✅')
        print('Menudan chiqish uchun exit yozing!')
        while True:

            user = input('Nima savolingiz bor?: ')
            if user == 'exit':
                break


            if user == 'isming nima?':
                print('Men It academy oquvchilari yaratgan botman')

            elif user == 'Yoshing nechida?':
                print('Mening yoshim yoq men yaqinda yaratildim')

            else:
                print('Men bunday savolga tayyor emasman')

    elif user == '2':
        print('Palindrom menusiga kirdingiz✅')
        print('Menudan chiqish uchun exit yozing!')
        while True:
            user = input('Soz kiriting: ')

            if user == 'exit':
                break

            if user == user[::-1]:
                print('Bu soz Palindrom: ', user)

            else:
                print('Bu soz palindrom emas: ', user[::-1])

    else:
        print('Buzda bunda menu yoq🥲')