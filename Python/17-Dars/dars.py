# 1-zeroDivisionError

# try:
#     num1 = 10
#     num2 = 0
#     natija = num1/num2
#     print(natija)
# except ZeroDivisionError:
#     print("Xatolik, 0 ga bolinmaydi!!!")

# ValueError

# num1 = int(input("sonni kiriting:"))
# print(num1)

# try:
#     num1 = int(input("sonni kiriting: "))
#     print(num1)
# except ValueError:
#     print("faqat integer qiymat kiriting!!!")

# TypeError

# num1 = 10
# num2 = "salom"
# natija = num1+num2
# print(natija)

# try:
#     num1 = 10
#     num2 = None
#     natija = num1+num2
#     print(natija)
# except TypeError:
#     print("notogri turlar ustida amal bajarilyabdi!!!")
# finally:
#     print("finally hamma vaqt ishlaydi")

try:
    num1 = int(input("birinchi sonni kiriting: "))
    num2 = int(input("ikkinchi sonni kiriting: "))
    natija = num1+num2
    print(natija)

except ValueError:
    print("faqat integer qiymat uchun")
except TypeError:
    print("notogni malumot turi kiritildi!!!")