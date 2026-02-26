"""
operations
list, tuple - method
sanoq sistemalari


2
8
10
16
+, -, *, /, //, %
&, |, ^, ~

"""

a = 17  # 10001

n = 2
print(a >> n)
print(a // 2 // 2)


print(a << n)
print(a * pow(2, n))

a = 7  # 1110
b = 4  # 100

print(a << 1)
print(a >> 2)

011
100
111

print(a ^ b)

print(a & b)  # AND
print(a * b)  # multiply
print(a | b)  # OR
print(a ^ b)  # XOR


2 * 3 = 6
2 + 3 = 5


a = b = 2
a, b = 2, 3
a = 2
b = 3
b = b + a
b %= a # b = b + a
print(b)

a = 5  # 101

print(bin(a))  # binary
print(oct(a))  # octal
print(a)
print(hex(a))  # hexadecimal


10 -> n (2, 8, 16)
print(bin(a))  # binary
print(oct(a))  # octal
print(a)
print(hex(a))  # hexadecimal


n(2, 8, 16) -> 10
a = '101'
print(int(a, 2))

"""
a = 7 2^3
a = 15

1000
111

17
10001
101011
2^5 + 2^3 + 3

24
16 + 8
10000
 1000
11000


45
32 + 8 + 4 + 1
101101
"""

a = 18
print(a % 2)
print(a & 1)


a = 11 # 1011
b = 45 # 101101

print(a & b) # 9 AND
print(a | b) # 47 OR
print(a ^ b) # 38 XOR
"""

-n - 1
-2 - 1 = -3
-45 - 1 = -46
45 - 1 = 44
"""
print(~45)
print(~(-1))

# int, bool, float, str, list, tuple, set, dict

l = [2, 4, 3, 4]
print(l[-1])


l.append(2)  # [2, 3, 4]
l.clear() # []
l.pop() # oxirgini ochirish
l.remove(4) # 4chi qiymat ochirish
l.sort(reverse=True) # sortlab teskari qilish
l.insert(1, 5) # 1-indexga 5ni qoshish
l2 = l.copy() # myopia qilish
l.extend([2, 3, 4]) # oxiriga elementlarni qoshish
print(l.count(4)) # 4 sonini sanash
print(l.index(4, 2)) # 2chi indexdan keyingi 4 sonini indexni topish
l.reverse() # teskari qilish

print(l)
print(l2)


l = [0, 1, 2, 3, 4, 5]

slice, slicing
print(l[1:3])  # [1, 2]
print(l[:3])  # [0, 1, 2]
print(l[2:])  # [2, 3, 4, 5]
print(l[:])  # [0, 1, 2, 3, 4, 5]
print(l[::2])  # [0, 2, 4]

print(l[-1:-4:-1])  # [5, 4, 3]
print(l[-1:-4:-2])  # [5, 3]



l = [1, 2, 3, 4]

l[-2] = [2,3,4,5]
print(l)

l = []
l = list()

t = ()
t = tuple()
t = 12, 3, 5  # packing
t = (1, 2, 3, 4)  # unpacking

print(type(t))

a, b = 2, (3, 3, 4, 5)
a, *b, c = 2, 3, 3, 4, 5
print(a, c)
print(type(b))

a = 2, 3, 4, 5 # packing
print(a)
a = 2, 3 # packing

b, d = a # unpacking
print(b, d)

a = 2, 3, 4, 5
print(a)
print(*a)

b = [2, 3, 4, 5]
print(b)
print(*b)

print('123')
print(123)


t = (2, 3, 4, 3)
t = list(t)
t[-2] = 5
t = tuple(t)
print(t)

print(t[2:])
t.index()
print(t.count())




#  10
a = input()
b = input()
print(a + b)


# 23
a = input()
print(a(0))


# 22
a = int(input())
b = int(input())

if (a % b ==  0):
    print("True")
elif (b % a == 0):
    print("True")
else:
    print("False")

# 21

n = int(input())
j = n * (n + 1) * (n + 2)
print(j % 6)
16
n = int(input())
for i in  range(1, n):
  n *= i
print(n)

'''
s = "helLo PyTHoN"
for i in range(len(s)):
    if s[i].isupper():
        print(s[i].lower(), end= '')
    else:
        print(s[i].upper(), end='')
'''




a = input()
d = input()
print(f"{a}{d}")
s = 'salom dasturchi. mening ismim dasturchi'
print(s.find('dasturchi'))
print(s.rfind('m'))
print(s.find('dasturchi') + 'dasturchi'.index('i'))
print(s.swapcase())
print(s.lower())
print(s.upper())
print(s.startswith('salom'))
print(s.endswith('chi'))
print(s.split(' '))
print(s.title())
result = s.replace('dastur', 'piton', 1)
print(result)

s = 'trtrcherrytrt'
print(s.strip('try'))

import string
print(string.ascii_letters)
print(string.ascii_lowercase)
print(string.ascii_uppercase)
print(string.digits)




s = 'DGGGFFH'
print(s.isdigit())
print(s.isalpha())
print(s.isupper())

result = '|'.join(['botir', 'shokir', 'tohir'])
print(result)
result = '|'.join(['botir', 'shokir', 'tohir'])
print(result.split('|'))

s = 'name_ Botir'
print(s.removesuffix('Botir'))
print(s.removeprefix('name_'))



# 1
for i in range(1, 1000):
    print(i)

# 2
a = int(input())
b = a // 10
c = a % 10
print(c * 10 + b)

#  3
n = int(input())
if n % 10 == 5:
   print("Yes")
else:
   print("No")

# 4
# 5

# 7
import string
print(string.ascii_lowercase)

# 8
for i in range(100, 1000):
   print(i)

# 9
yil = 2021
while True:
   yil += 1
   s = str(yil)
   if len(set(s)) == len(s):
       print(yil)
       break

# 10
s = input()
if len(s) == 4 and s.isdigit():
   print("Yes")
else:
   print('No')

# 11
s = int(input())
b = s % 100
c = b // 10
print(c)

# 12
a = int(input())
b = int(input())
m = int(input())
c = a ** b
print(c % m)

# 13
a = int(input())
b = int(input())
print((a + b) / 2)

# 14
s = input()
count = sum(1 for ch in s if ch.isalpha() and ch.isascii())
print(count)

# 15
s = input()
print(s.count("1"))

# 16
print(int(input()) + int(input()))

# 17
n = int(input())

if n % 2 == 0 and n >= 4:
   print("Yes")
else:
   print("No")

# 18
a = int(input())
b = int(input())
if b == 0:
   print('inf')
else:
   print( a // b)

# 19
import math
x = float(input())
y = math.sin(x)
print(y)

# 20
import math
radian = float(input())
gradus = radian * 180 / math.pi
print(gradus)

#1
s = 'HELLO PYTHON'
print(s.lower())

#2
s = 'python dasturchi'
print(s.title())

#3
s = input()
print('salom', s)

#4
s = input()
n = sum(int(i) for i in s)
print(n)

#5
s = input()
c = input()
print(s + c)



