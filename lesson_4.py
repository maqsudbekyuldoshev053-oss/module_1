"""one line, in, not in, reserved keyword, while, match
immutable, mutable, del, None, is
practice"""

n = (1, 0)

if n == 10:
    result = '1 xonali'
elif n == 100:
    result = '2 xonali'
elif n == 1000:
    result = '3 xonali'
elif n == 10000:
    result = '4 xonali'
else:
    result = 'n xonali'

#ikkinchi usul
"""
match n:
    case (1, 0):
        result = '1 xonali'
    case 100:
        result = '2 xonali'
    case 1000:
        result = '3 xonali'
    case _:
        result = '4 xonali'
"""
print(result)

n = int(input())

counter = 1
while counter <= n:
    print(counter, end=' ')
    counter += 1

    if counter == 2:
        break
else:
    print(counter)

print(counter)

for i in range(1, n + 1):
    print(i, end=' ')


"""
immutable - o'zgarmas (int, float, bool, str, tuple)
mutable - o'zgaruvchan (set, list, dict)
"""
a = 0
a = None

a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)  # qiymatlarni tekshiradi
print(a is b)  # xotira manzilini tekshiradi

print(hex(id(a)))
print(hex(id(b)))

s = 'python'

print(s)
print(hex(id(s)))
s = s.replace('p', 't')

print('----------------')
print(s)
print(hex(id(s)))

from copy import copy, deepcopy

l1 = [1, 2, 3, [1, 2, 3]]
# l2 = l1.copy()
# l2 = l1[:]
# l2 = l1[::]
# l2 = copy(l1)
l2 = deepcopy(l1)
l2[-1].append(4)
l2.append(4)

print(l1)
print(l2)
print(hex(id(l1)))
print(hex(id(l2)))

l1 = '1234'
l2 = l1
l2 += '4'

print(l1)
print(l2)

l1 = [1, 2, 3]
l2 = l1
l2.append(4)

print(l1)
print(l2)

a = [1, 2, 3]
a.append(4)
print(a)

del a[0]
print(a)

l = [1, 2, 3]
print(l)
print(hex(id(l)))
l.append(4)

print(l)
print(hex(id(l)))


s = 'hello'

# s[0] = 't'
print('t' + s[1:])
print(s)

l = ['1', 1, 2]
l[0] = 'valijon'
print(l)


#
l = [2, 3, 3, 4, 5]

print(5 in l)
print(5 not in l)

max()
min()
print()

import keyword
from pprint import pprint

print(keyword.kwlist)
pprint(keyword.kwlist)

as - alias

from string import ascii_letters as letter
from math import pi, floor, ceil
import math

print(math.pi)

print(letter)

print(pi)
print(floor(2))


a = 2
b = 3

if a > b:
    print('a katta')
else:
    print('b katta')


if a > b:
    result = 'a katta'
elif a < b:
    result = 'b katta'
else:
    result = 'teng'

print(result)

result = 'a katta' if a > b else 'b katta' if a < b else 'teng'

print(result)

result = 'a katta' if a > b else 'b katta'

"""
one line if - else required (majburiy)
"""
result = 'a katta' if a > b else 'b katta'
print(result)


2182

s = 'kepy'
v1
print(s.startswith('kep') or s.endswith('kep'))

v2
if s[:3] == 'kep' or s[-3:] == 'kep':
    print('Yes')
else:
    print('No')

v3
print(('No', 'Yes')[s[:3] == 'kep' or s[-3:] == 'kep'])


l = [2, 3, 4, 52, 14, 15]

for i in l:
    # if 9 < i and i < 100:
    if 9 < i < 100:
        print(i)

l = [2, 3, 2, 52, 14, 15]

for index, value in enumerate(l):
    # if index == 2 and value == 2:
    if index == value == 2:
        print(index, value)

n = int(input())
l = input().split()
for i in range(n):
    l[i] = int(l[i])

n = input()
l = list(map(int, input().split())) # 1 2 3 4 5 1 2

l.sort()
print(*l)



print(l)
print(sum(l))
s = '3 1 2 5 4'
print(s.split())

l = [1, 2, 3, 4, 5]
print(*l, sep=' ', end='\n')
print(l)
print(*l)


# 1
a = int(input("Yoshingizni kiriting: "))
print('kirish mumkin' if a > 18 else 'kirish mumkin emas')



# 2
c = 11
while c  :
    c -= 1
    print(c, end=' ')

#for i in range (10, -1, -1):
#    print(i)





# 3
a = input(' Ismingizni kiriting: ')
print(a[: :-1])



# 4
s = [12, 5, 8, 17, 24, 9, 3]
for i in s:
    if i % 2 == 0:
        print(i)



# 5
s = 'python123'
while True:
    n = input('parolni kiriting: ')
    if n == s:
        print("xush kelibsiz")
        break



# 6
a = int(input())
s = 0
if a > 0:
    for i in range(1, a):
      s += i
print(s)



# 7
m = ['olma', 'anor', 'banan', 'gilos']
for i, a in enumerate(m):
    print(i, a)



# 8
a = input()
if len(a) > 10:
    print("uzun matn")
else:
    print('qisqa matn')


# 9
for i in range(1, 30):
    if i % 3 == 0:
        print(i , "3 ga bo'linadi")
    else:
        print(i)


# 10
a = int(input())
if a % 2 == 0:
    print('juft')
else:
    print('toq')



# 11
s = ['kitob', 'daftar', 'qalam', 'stol', 'telefon', 'olma']
for i in s:
    if len(i) > 5:
        print(i)




# 13
c = 1
while c <= 100:
    if c % 7 == 0:
        print(c)
    c += 1


# 14
s = [5, 8, 12,  20, 7]
for i in s:
    a = sum(s)
print(a / len(s))


# 15
a = 'python'
for i, s in enumerate(a):
    print(i, s)


# 16
a = int(input())
if a % 2 == 0 and a % 5 == 0:
    print('2 va 5 ga bulinadi')
else:
    print("bo'linmaydi")


# 17
for i in range(1, 20):
    print(i, 'juft' if i % 2 == 0 else 'toq')


# 18
ism = input('ismingizni kiriting: ')
print(ism[: 3])



# 19
# r = [1, 2, 3, 4, 5, 6, 7, 8, 9]
r = list(range(1, 10))
for i in r:
    if i % 2 != 0:
        print(i ** 2)



# 20
n = int(input())
i = 1
k = 1
while i < n:
    k *= i
    i += 1
print(k)



#   1 mini kalkulyator
a = int(input("Birinchi sonni kiriting:  "))
b = int(input("Birinchi sonni kiriting:  "))
c = input("Amalni tanlang (+, - , * , / ): ")
if c == '+':
    result = a + b
if c == '-':
    result = a - b
if c == '*':
    result = a * b
if c == '/':
    result = a / b
if c != '+, - , * , / ':
    result = 'Xatolik'
print(result)


# 2 topshiriq tekshiruvchi
talaba = []
for i in range(1, 4):
    ism = input("Ismni kiritng: ")
    baho = int(input("Bahoni kiriting: "))

    if baho >= 60:
       natija = "O'tdi"
    else:
        natija = "Yiqildi"

    talaba.append((i, ism, natija))
for i, ism, natija in talaba:
   print(f"{i} {ism} - {natija}")

# 6 sonlarni tahlil qilish
l = [12, 5, 8, 17, 24,9, 3, 30, 45, 60]
juft = []
b3 = []
for i in l:
    if i % 2 == 0:
        juft.append(i)
    if i % 3 == 0:
        b3.append(i)

print("Juft son: ", juft)
print("3 ga bo'linadigan sonlar: ", b3)

# 8 sonlar o'yini
a = int(input('Son kiriting: '))
if a > 0:
    print("Musbat")
elif a < 0:
    print("Manfiy")
else:
    print("Dastur tugadi")


l = []
while True:
    print("1. Son qo'shish")
    print("2. Sonlar ro'yxatini ko'rish")
    print("3. Chiqish")
    a = int(input("Tanlovni kiriting: "))

    if a == 1:
        b = int(input("Son kiriting: "))
        l.append(b)
        print(l)
    if a == 2:
        print(l)
    if a == 3:
        print("Dastur tugadi")


