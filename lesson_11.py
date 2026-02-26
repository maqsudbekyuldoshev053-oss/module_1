# lambda, zip

# lambda - anonym function

def func(a, b):
    return a + b


print(func(2, 5))
t = lambda a, b: a + b
print(t(2, 5))

print((lambda a, b: a + b)(2, 5))



def func(a, b):
    l = []
    for i in range(a + b):
        l.append(i)

    if sum(l) > 10:
        return a + b
    else:
        return a - b

print(func(2, 3))
print(func(4, 6))
print(func(2, 3))


s = ['34', '15', '20', '16']


def func(val):
    return int(val) // 2

print(list(map(func, s)))


print(list(map(lambda val: int(val) // 2, s)))
map(lambda i: int(i), input()) # 15
map(int, input()) # 15

s = {1, 2, 3, 4}


def func(i):
    return i * 2


print(list(map(lambda i: i * 2, s)))

s = [12, 14, 13, 6, 7, 3]
# ['juft', 'juft', 'toq', 'juft', 'toq', 'toq']
t = (lambda i: 'juft' if i % 2 == 0 else 'toq')
print(t(3))

"""
Yuqoridagidan foydalanib
"""

"""
Misollar
1. Son juft yoki toqligini aniqlash
2. Ikkita sonning eng kattasini topish
3. Berilgan ro‘yxatdan manfiy sonlarni olib tashlash
4. Ro‘yxatdagi sonlarni kvadratga ko‘paytirish
6. Uchta sonning o‘rtachasini hisoblash
7. Matndagi harfni katta qilish (1-harfi [capitalize, title] ❌)
8. Berilgan sonlar orasidan juft sonlar yig‘indisini topish
9. So‘zlar ichidan “a” harfi borlarini topish
10. Ro‘yxatdan unikal elementlarni chiqarish
11. l = ['python hello programming', 'hello world']
har bir sozni 1-harfini katta harfga otkazish kk
"""
l = ['python hello programming', 'hello world']

print(list(map(lambda i: ' '.join(list(map(lambda i: i[0].upper() + i[1:], i.split()))), l)))



new_l = {}
for i in s:
    new_l[i] = new_l.get(i, 0)+1
print(new_l)

# 0
s = [12, 14, 13, 6, 7, 3]
print(list(map(lambda i:" juft" if i % 2 == 0 else "toq", s)))

# 1
s = int(input())
print((lambda i:"juft" if i % 2 == 0 else "toq") (s))

# 2
a, b = map(int, input().split())

def func(a, b):
    return a if a > b else b

t = lambda a, b: a if a > b else b
print(t(a=a, b=b))

# 3
s = [2, 4, -4, 8, -78, -3]
print(list(filter(lambda i:i if i > 0 else "", s)))

# 4
s = [2, 3, 4, 5]
print(list(map(lambda i: i ** 2, s)))

# 6
t = (lambda a1, b1, c1:(a + b + c) / 3)
a, b, c = map(int, input().split())
print(t(a, b, c))

# 7
s = "salom pythonchi"
l = s.split()
def func(val):
    return val[0].upper()
print(func(s))


n = int(input())
print(n // 2 + 1)

n = int(input())
if n % 4 != 0:
    print(-1)
else:
    print(n // 2)

n = int(input())
foiz = n / 100
if foiz.is_integer():
    print(int(foiz))
else:
    print(foiz)

a, b = map(int, input().split())
print(a * 5 + b - 1)

c = float(input())
print(c + 273.15)
print(c * 1.80 + 32.00)

a, b = map(int, input().split())
if a >  b:
  a,b = b,a
s = 0
for i in range(a, b + 1):
    if i % 3 == 0 and i % 7 != 0:
        s += i
print(s)

for son in range(10, 100):
    if (son // 10) % 2 == 0:
        print(son, end=' ')



s = 'HelLo PyThoN woRlD'
print(''.join(list(map(func, s))))



s = 'python hello, python, computer rever world. Python is awesome, hello, world!'.lower()
s = s.replace(',', '').replace('.', '').replace('!', '')
#

counter = {}

for i in s.split():
    counter[i] = counter.get(i, 0) + 1

print(counter)

s = 'python hello, python, computer rever world. Python is awesome, hello, world!'.lower()
counter = {}
new_s = ''
for i in s:
    if i == ' ':
        counter[new_s] = counter.get(new_s, 0) + 1
        new_s = ''
    if i.isalpha():
        new_s += i

print(counter)


s = '00:01'
print(s)
hour, minute = list(map(int, s.split(':')))

minute += 1
if minute == 60:
    hour += 1
    minute = 0

if hour == 24:
    hour = 0

print(f'{hour:02}:{minute:02}')



"""
Yuqoridagilardan foydalanib
"""

"""
0. s = 'HelLo PyThoN woRlD'
map orqali barcha harflarni kichkina harflarga almashtiring.

1. s = 'python hello, python, computer rever world. Python is awesome, hello, world!'
har bir sozdan nechtadan ishlatilganlini chiqaring (katta kichik bir hil)
python 3
hello 2
world 2
...


2. berilgan soatga 1minut qo'shish kerak
19:59 -> 20:00
23:59 -> 00:00

s = '19:59'
print(result) # 20:00

3.

"""
