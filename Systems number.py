print("""Hello User 
      
      1- Decimal to Binary
      2- Decimal to Octal
      3- Decimal to Hexadecimal
      4- Binary to Decimal
      5- Binary to Octal
      6- Binary to Hexadecimal
      7- Octal to Decimal
      8- Octal to Binary
      9- Octal to Hexadecimal
     10- Hexadecimal to Decimal
     11- Hexadecimal to Binary
     12- Hexadecimal to Octal
""") 
       
while True:  # كود التحقق من صحة الادخال           
    process = int(input("Please enter the process number: "))
    if 1 <= process <= 12:
        break
    else:
        print("Invalid Process Number ")

if process == 1:  # عشري الى ثنائي
    x = int(input("Enter number: "))
    binary = ""
    while x > 0:
        y = x % 2
        binary = str(y) + binary
        x = x // 2
    print("The Binary number is:", binary)

elif process == 2:  # عشري الى ثماني
    x = int(input("Enter number: "))
    octal = ''
    while x > 0:
        y = x % 8
        octal = str(y) + octal
        x = x // 8
    print("The Octal number is:", octal)

elif process == 3:  # عشري الى سداسي عشري
    x = int(input("Enter number: "))
    hexa = ''
    while x > 0:
        y = x % 16
        if y == 10:
            y = "A"
        elif y == 11:
            y = "B"
        elif y == 12:
            y = "C"
        elif y == 13:
            y = "D"
        elif y == 14:
            y = "E"
        elif y == 15:
            y = "F"
        hexa = str(y) + hexa
        x = x // 16
    print("The Hexadecimal number is:", hexa)

elif process == 4:  # ثنائي الى عشري
    x = input("Enter a binary number: ")
    decimal = 0
    power = 0
    for i in x[::-1]:
        decimal += int(i) * (2 ** power)
        power += 1
    print("The decimal number is:", decimal)

elif process == 5:  # ثنائي الى ثماني
    x = input("Enter a binary number: ")
    decimal = 0
    power = 0
    for i in x[::-1]:
        decimal += int(i) * (2 ** power)
        power += 1
    num = decimal
    octal = ''
    while num > 0:
        y = num % 8
        octal = str(y) + octal
        num = num // 8
    print("The Octal number is:", octal)

elif process == 6:  # ثنائي الى سداسي عشري
    x = input("Enter a binary number: ")
    decimal = 0
    power = 0
    for i in x[::-1]:
        decimal += int(i) * (2 ** power)
        power += 1
    num = decimal
    hexa = ''
    while num > 0:
        y = num % 16
        if y == 10:
            y = "A"
        elif y == 11:
            y = "B"
        elif y == 12:
            y = "C"
        elif y == 13:
            y = "D"
        elif y == 14:
            y = "E"
        elif y == 15:
            y = "F"
        hexa = str(y) + hexa
        num = num // 16
    print("The Hexadecimal number is:", hexa)

elif process == 7:  # ثماني الى عشري
    x = input("Enter an octal number: ")
    decimal = 0
    power = 0
    for i in x[::-1]:
        decimal += int(i) * (8 ** power)
        power += 1
    print("The decimal number is:", decimal)

elif process == 8:  # ثماني الى ثنائي
    x = input("Enter an octal number: ")
    decimal = 0
    power = 0
    for i in x[::-1]:
        decimal += int(i) * (8 ** power)
        power += 1
    num = decimal
    binary = ''
    while num > 0:
        y = num % 2
        binary = str(y) + binary
        num = num // 2
    print("The Binary number is:", binary)

elif process == 9:  # ثماني الى سداسي عشري
    x = input("Enter an octal number: ")
    decimal = 0
    power = 0
    for i in x[::-1]:
        decimal += int(i) * (8 ** power)
        power += 1
    num = decimal
    hexa = ''
    while num > 0:
        y = num % 16
        if y == 10:
            y = "A"
        elif y == 11:
            y = "B"
        elif y == 12:
            y = "C"
        elif y == 13:
            y = "D"
        elif y == 14:
            y = "E"
        elif y == 15:
            y = "F"
        hexa = str(y) + hexa
        num = num // 16
    print("The Hexadecimal number is:", hexa)

elif process == 10:  # سداسي عشري الى عشري
    x = input("Enter a hexadecimal number: ").upper()
    decimal = 0
    power = 0
    for i in x[::-1]:
        if i == 'A':
            i = 10
        elif i == 'B':
            i = 11
        elif i == 'C':
            i = 12
        elif i == 'D':
            i = 13
        elif i == 'E':
            i = 14
        elif i == 'F':
            i = 15
        else:
            i = int(i)
        decimal += i * (16 ** power)
        power += 1
    print("The Decimal number is:", decimal)

elif process == 11:  # سداسي عشري الى ثنائي
    x = input("Enter a hexadecimal number: ").upper()
    decimal = 0
    power = 0
    for i in x[::-1]:
        if i == 'A':
            i = 10
        elif i == 'B':
            i = 11
        elif i == 'C':
            i = 12
        elif i == 'D':
            i = 13
        elif i == 'E':
            i = 14
        elif i == 'F':
            i = 15
        else:
            i = int(i)
        decimal += i * (16 ** power)
        power += 1
    num = decimal
    binary = ''
    while num > 0:
        y = num % 2
        binary = str(y) + binary
        num = num // 2
    print("The Binary number is:", binary)

elif process == 12:  # سداسي عشري الى ثماني
    x = input("Enter a hexadecimal number: ").upper()
    decimal = 0
    power = 0
    for i in x[::-1]:
        if i == 'A':
            i = 10
        elif i == 'B':
            i = 11
        elif i == 'C':
            i = 12
        elif i == 'D':
            i = 13
        elif i == 'E':
            i = 14
        elif i == 'F':
            i = 15
        else:
            i = int(i)
        decimal += i * (16 ** power)
        power += 1
    num = decimal
    octal = ''
    while num > 0:
        y = num % 8
        octal = str(y) + octal
        num = num // 8
    print("The Octal number is:", octal)
