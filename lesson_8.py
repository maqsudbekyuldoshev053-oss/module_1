"""
0-savol
s = 'hello'
agar sozda ketma ket bir hil harf bolsa True qaytarsin, aks holda False

1-savol
s = 'python hello tohirjonning notebooki ishlamayabdi.'
ketma-ket 1ta harf kelgan sozni ekranga chiqing.

2-savol
s = 'python hello tohirjonning notebooki ishlamayabdi.'
har bir belgidan nechtadan ishlatilganligini chiqaring.

3-savol
s = '''
Ammo Kannavaroning murabbiylik faoliyatini ko‘pchilik yaxshi bilmaydi. U Xitoy terma jamoasi bosh murabbiyi bo‘lgan paytda O‘zbekistonga yutqazganini ham ko‘pchilik eshitmagan bo‘lsa kerak. Endilikda esa italiyalik mutaxassis O‘zbekiston milliy terma jamoasini boshqarishi mumkinligi haqida xabarlar tarqaldi. Insayder Fabritsio Romano og‘zaki kelishuv imzolangani, yaqin kunlar ichida rasmiy e’lon qilinishi mumkinligini ma’lum qildi.
'''
berilgan matndagi, eng ko'p so'z ishlatilgan gapdagi eng uzun so'zni chiqaring.

4-savol
s = 'salom_pythonchilar_bu_soz_oraligini_topish_kerak'
_ lar orasidagi eng uzun masofani toping

5-savol
s = 'hello python programmers'
unli harflar sonini chiqaring (unli harflar - auioe)


6-savol
s = 'aabbcmmcttddeeff'
string dagi harflar ketma-ket 2tadanmi?


"""



# 1-misol

s = 'hello'
result = False
for i in range(1, len(s)):
    if s[i - 1] == s[i]:
        result = True
        break

print(result)

l = [True, True, False]

print(any(l))
print(all(l))

all() - [True, False, True] -> False
any() - [False, False, True] -> True
sum()
max()
min()


# v2
i = 1
result = False
while i < len(s):
    if s[i - 1] == s[i]:
        result = True
        break
    i += 1
print(result)


# v3
s = 'hello'

result = [s[i - 1] == s[i] for i in range(1, len(s))]
print(any(result))

# v1

l = [[2, 3, 4, 5], [2, 3, 4], [6, 1], [2, 3], [9, 9]]

print(max(l, key=sum))
print(min(l, key=len))


# 2-savol

s = 'python hello tohirjonning notebooki ishlamayabdi.'
s = 'hellol'


# v1
from collections import Counter
print(dict(Counter(s)))



# v2
counter = {}

for i in s:
    if i in counter:
        counter[i] = counter[i] + 1
    else:
        counter[i] = 1
print(counter)



# v3
for i in set(s):
    print(i, s.count(i))


# v4
counter = {}

for i in s:
    counter[i] = counter.get(i, 0) + 1

print(counter)

for i in s:
    if i in counter:
        counter[i] = counter[i] + 1
    else:
        counter[i] = 1

print(counter)


# max, min, sum, len, any, all
print(any([True, False, True, False]))
print(all([0, 1, 5, 2, 8]))
s = {False, 0, 0.0, .0, 0.}
print(s)
print(False == 0.0)
print(False == .0)
print(False is 0.)


def summa():
    pass
for i in range(2):
    pass
# function, lambda, map, filter, zip

def summa1(a, b, c):
    a + b

def summa2(a, b):
    a + b
    return

def summa3(a, b):
    a + b
    return None


print(summa1(2, 3, 4))

def summa(n, k):
    total = 0
    for i in range(1, n + 1):
        print(i, end=' ')
        total = total + i
        if k == i:
            return total
    return total


n = 5
print(summa(0, 3))

# position based
def summa(a, b):
    return a + b

result = summa(2, 3)
# print(result)

# keyword based
def summa(a, b):
    return a - b

result = summa(a=2, b=3)
print(result)


def summa(a=2, b=0):
    return a + b

print(summa(2, 5)) #7
print(summa(9)) # 9
print(summa()) # 2

print(summa(b=6)) # 8
print(summa(a=6)) # 6


def summa(n, m=7, *args): # arguments
    summa_1 = 0
    print(args)
    for i in args:
        summa_1 += i

    return summa_1

l = [2, 2, 4, 1, 2]
print(summa(2, 2, *l))

print(summa(2, 2, 3))
print(summa(2))
print(summa(2,  6, 2, 1, 1, 3, 5))

