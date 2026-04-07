# def add_numbers(a, b):
#     print(a + b)

# add_numbers(3, 7)
# add_numbers(5, 10)

# # Qiymat qaytaruvchi funksiya
# # return-funksiya ichida natija qaytarish uchun ishlatiladi
# def add_numbers(c, d):
#     print()

# def isEven(number):
#     if number % 2 == 0:
#         return "Juft"
#     else:
#         return "Toq"

# print(isEven(4))
# print(isEven(7))

# def isEven(number):
#         return "Juft" if number % 2 == 0 else "Toq"
    
# print(isEven(4))
# print(isEven(7))

text = "python lessons"
print(len(text))
#string ichidagi har bir belgi indeksga ega(0 dan boshlanadi )
print(text[0])
print(text[1])
print(text[2])
print(text[6])
print(text[13])
print(text[-1])
print(text[-2])
#string ichidagi oxirgi belgini olish uchun -1 indeksidan foydalanish
print(text[-1])
print(text[len(text)-1])

# for sikl
for belgi in text:
    print(belgi)

# 2-usul:
for index in range(len(text)):
    print(index, text[index])

txt = "Bugun darsga men kelmadim."
print("Xursandbek" in txt)
print("Asadbek" in txt)
print("y" in txt)
print("a" in txt)