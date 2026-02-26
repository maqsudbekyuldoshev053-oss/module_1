
n = int(input())  # 5

l = []
for i in range(n):
    l.append(input())
i = 0
while i < n:
    l.append(input())
    i += 1

n = int(input())
b = a = 0
for i in range(n):
    k = input()
    if n - 2 == i:
        b = k
    if n - 1 == i:
        a = k

print(b, a)

n = int(input())
b = a = input()
for i in range(n - 1):
    b = a
    a = input()

print(b, a)

"""
4
14
17
18
20

"""

print()


print(*list(range(2, 50, 2)))

for i in range(1, 50):
    if i % 2 == 0:
        print(i, end=' ')

result = [i for i in range(1, 50) if i % 2 == 0]
print(result)

l = ['botir', 'valijon', 'tohirjon', 'alibek', 'alijon']

# list comprehension
new_list = [f"{i}-{len(i)}" if 'a' in i else i for i in l if i.endswith('jon')]
print(new_list)

['valijon-7', 'tohirjon', 'alijon-6']


# set comprehension

# 1-10
# s = {i * i if i % 2 == 0 else i ** 3 for i in range(10)}
# print(sorted(s))
# new_list = []
# for i in l:
#     if i.endswith('jon'):
        if 'a' in i:
            new_list.append(f"{i}-{len(i)}")
        else:
            new_list.append(i)

print(new_list)
int, float, bool, str, list, tuple, set

s = set()

print(s)
print(type(s))
l = [1, 2, 3, 3, 2]
t = (1, 2, 3, 3, 2)
l.sort(reverse=True)

print(sorted(t, reverse=True))
s = 'python'

for i in reversed(s):
    print(i, end=' ')
print(s[::-1])
print(''.join(reversed(s)))
print(list(range(5)))

print(chr(65)) #  ascii -> char
print(ord('A')) # char  -> ascii

s = '512352'

print(sorted(s))
s = '12345'

for i in s:
    print(i)

s = {1, 2, 3, 4, 4, 4}
print(s[-1::])

t = ()
t = tuple()
l = list()
l = []

n = 5
str = 'hello' # X
str(n)

mutable - set, list, dict
s = {3, 2, 1, 2, 3, 5, (2, 3, 4,(2,3,43,(3,434),4))}
set ichida - set, dict, list larni yozib bolmaydi

print(s)
print(hash('python')) # 2677673822158321874
print(hash('python')) # 4464306999292845600


"""
encrypt(encode)
decrypt(decode)
hash

a b c d
1 2 3 4

dada
4141

4141
dada

11a4a60b518bf24989d481468076e5d5982884626aed9faeb35b8576fcd223e1
11a4a60b518bf24989d481468076e5d5982884626aed9faeb35b8576fcd223e1

"""
"""
set - ichida hashable data type bolish kerak
immutable ~ hashable
mutable ~ unhashable

print(sorted(s))
print(reversed(s))
"""


s = {2, 3, 4}
print(s)
s.add(5)
print(s)

s = {'1gruppa 37', '2python', '3salom', '4notebook'}
print(s)

a = {1, 2, 4, 5}
b = {4, 5, 6, 7, 8}

print((a | b) - (a & b))
print(a.union(b) - a.intersection(b))
print(a.symmetric_difference(b))


a = a.symmetric_difference(b)
a.symmetric_difference_update(b)
print(a)

print(a.issubset(b))
print(b.issubset(a))
print(a.issuperset(b))

print(len(a.intersection(b)) == 0)
print(a.isdisjoint(b))

a.intersection_update(b)
a = a.intersection(b)
print(a)

a.difference_update(b)
a = a.difference(b)
print(a)
print(a.difference(b)) # a - b
print(b.difference(a)) # b - a

print(a.union(b)) # a | b 2lasidagi hammasini oladi
print(a.intersection(b)) # a & b 2lasida ham borlari


s.remove(14)
s.discard(31)
print(s)
s.discard(3)

from copy import copy
s1 = copy(s)
s1 = s.copy()
s1.pop()

print(s1)
print(s)
s.add(2)
s.update([1, 2, 3, 4, 5])
print(s)



if 2 in s:
    s.remove(2)
    print(s)
print(s.pop())
print(s)
s.clear()
print(s)

s.add(3)
print(s)





import math
n = int(input())
s = sum(int(i ** 0.5) for i in range(1, n + 1))
print(s)
n = int(input())
for i in range(2, n + 1):
    if all(i % j != 0 for j in range(2, int(i ** 0.5) + 1)):
        print(i, end= ' ')

n=int(input());a=list(map(int,input().split()));x,y=a.index(max(a)),a.index(min(a));a[x],a[y]=a[y],a[x];print(*a)



# 0
a = input()
s = False
for i in range(len(a) - 1):
    if a[i] == a[i + 1]:
        s = True
print(s)

s = "hello"
result = [s[i - 1] == s[i] for i in range(1, len(s))]
print(any(result))


s = "hello"
i = 1
result = False
while i < len(s):
    if s[i - 1] == s[i]:
        result = True
        break
    i += 1
print(result)

l = [[1, 2, 3, 4], [2, 3, 4], [2, 3]]
print(max(l, key=sum))
print(min(l, key=sum))
1
s = "python hello tohirjonning notebooki ishlamayapti"
l = s.split()
for i in l:
    for j in  range(len(i) - 1):
        if i[j] == i[j + 1]:
            print(i, end = ' ')

# 2
s = "python hello tohirjonning notebooki ishlamayapti"
d = {}
for i in s:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1
print(d)

s = "python hello tohirjonning notebooki ishlamayapti"
for i in set(s):
    print(i, s.count(i), end = ' ')

s = "python hello tohirjonning notebooki ishlamayapti"
counter = {}
for i in s:
    counter[i] = counter.get(i, 0) + 1
print(counter)

# 1091
a, b, c = map(int, input().split())
print(len(set([a, b, c])))


# 1089
n = int(input())

birlar = ["", "bir", "ikki", "uch", "to'rt", "besh", "olti", "yetti", "sakkiz", "to'qqiz"]
onlar = ["", "o'n", "yigirma", "o'ttiz", "qirq", "ellik", "oltmish", "yetmish", "sakson", "to'qson"]

natija = ""

if n == 1000:
    natija = "bir ming"
else:
    yuzlik = n // 100
    onlik = (n % 100) // 10
    birlik = n % 10

    if yuzlik > 0:
        natija += birlar[yuzlik] + " yuz"

    if onlik > 0:
        if natija != "":
            natija += " "
        natija += onlar[onlik]

    if birlik > 0:
        if natija != "":
            natija += " "
        natija += birlar[birlik]

print(natija)

# 1092
n = int(input())

if n % 2 == 0:
    print(n)
else:
    print(n * 2)


# 043
a, b = map(int, input().split())
a, b = b, a
print(a, b)

# 058
x = int(input())
if 1 <= x <= 6:
    print(7 - x)
else:
    print("Noto'g'ri qiymat")

# 0372
a, b, c = map(int, input().split())
print(a if a > b and a > c else(b if b > c else c))


# 0530
R = int(input())
print("=")

#
n = int(input())
s = 0
for i in range(1, n):
	s += i
print(s)

import math
n = float(input("n = "))
print("Ildizi =", math.sqrt(n))

from datetime import date
print(date.today().strftime("%d-%m-%Y"))

