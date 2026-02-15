'''
# 1
a = int(input("Yoshingizni kiriting: "))
print('kirish mumkin' if a > 18 else 'kirish mumkin emas')
'''

'''
# 2
c = 11
while c  :
    c -= 1
    print(c, end=' ')

#for i in range (10, -1, -1):
#    print(i)

'''


'''
# 3
a = input(' Ismingizni kiriting: ')
print(a[: :-1])
'''

'''
# 4
s = [12, 5, 8, 17, 24, 9, 3]
for i in s:
    if i % 2 == 0:
        print(i)
'''

'''
# 5
s = 'python123'
while True:
    n = input('parolni kiriting: ')
    if n == s:
        print("xush kelibsiz")
        break
'''

'''
# 6
a = int(input())
s = 0
if a > 0:
    for i in range(1, a):
      s += i
print(s)
'''

#
# # 7
# m = ['olma', 'anor', 'banan', 'gilos']
# for i, a in enumerate(m):
#     print(i, a)


'''
# 8
a = input()
if len(a) > 10:
    print("uzun matn")
else:
    print('qisqa matn')
'''
'''
# 9
for i in range(1, 30):
    if i % 3 == 0:
        print(i , "3 ga bo'linadi")
    else:
        print(i)
'''
'''
# 10
a = int(input())
if a % 2 == 0:
    print('juft')
else:
    print('toq')
'''

'''
# 11
s = ['kitob', 'daftar', 'qalam', 'stol', 'telefon', 'olma']
for i in s:
    if len(i) > 5:
        print(i)
'''

'''
# 12
a = int(input())
b = int(input())
print(('a' if a > b else 'b') + ' katta' if )
'''

'''
# 13
c = 1
while c <= 100:
    if c % 7 == 0:
        print(c)
    c += 1
'''
'''
# 14
s = [5, 8, 12,  20, 7]
for i in s:
    a = sum(s)
print(a / len(s))
'''
'''
# 15
a = 'python'
for i, s in enumerate(a):
    print(i, s)
'''
'''
# 16
a = int(input())
if a % 2 == 0 and a % 5 == 0:
    print('2 va 5 ga bulinadi')
else:
    print("bo'linmaydi")
'''
'''
# 17
for i in range(1, 20):
    print(i, 'juft' if i % 2 == 0 else 'toq')
'''
'''
# 18
ism = input('ismingizni kiriting: ')
print(ism[: 3])
'''

'''
# 19
# r = [1, 2, 3, 4, 5, 6, 7, 8, 9]
r = list(range(1, 10))
for i in r:
    if i % 2 != 0:
        print(i ** 2)
'''

'''
# 20
n = int(input())
i = 1
k = 1
while i < n:
    k *= i
    i += 1
print(k)
'''


#   1 mini kalkulyator
# a = int(input("Birinchi sonni kiriting:  "))
# b = int(input("Birinchi sonni kiriting:  "))
# c = input("Amalni tanlang (+, - , * , / ): ")
# if c == '+':
#     result = a + b
# if c == '-':
#     result = a - b
# if c == '*':
#     result = a * b
# if c == '/':
#     result = a / b
# if c != '+, - , * , / ':
#     result = 'Xatolik'
# print(result)


# 2 topshiriq tekshiruvchi
# talaba = []
# for i in range(1, 4):
#     ism = input("Ismni kiritng: ")
#     baho = int(input("Bahoni kiriting: "))
#
#     if baho >= 60:
#        natija = "O'tdi"
#     else:
#         natija = "Yiqildi"
#
#     talaba.append((i, ism, natija))
# for i, ism, natija in talaba:
#    print(f"{i} {ism} - {natija}")

# 3 so'zlarni filtrlash
# 4 Parol tekshirish

# 6 sonlarni tahlil qilish
# l = [12, 5, 8, 17, 24,9, 3, 30, 45, 60]
# juft = []
# b3 = []
# for i in l:
#     if i % 2 == 0:
#         juft.append(i)
#     if i % 3 == 0:
#         b3.append(i)
#
# print("Juft son: ", juft)
# print("3 ga bo'linadigan sonlar: ", b3)

# 8 sonlar o'yini
# a = int(input('Son kiriting: '))
# if a > 0:
#     print("Musbat")
# elif a < 0:
#     print("Manfiy")
# else:
#     print("Dastur tugadi")

# 10 mini menu
#

# l = []
# while True:
#     print("1. Son qo'shish")
#     print("2. Sonlar ro'yxatini ko'rish")
#     print("3. Chiqish")
#     a = int(input("Tanlovni kiriting: "))
#
#     if a == 1:
#         b = int(input("Son kiriting: "))
#         l.append(b)
#         print(l)
#     if a == 2:
#         print(l)
#     if a == 3:
#         print("Dastur tugadi")


