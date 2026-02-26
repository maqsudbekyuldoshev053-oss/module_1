l = [[1, 2, 3, 4], [2, 3, 4, 5], [2, 3, 4]]
print(l)
from string import ascii_lowercase

# v4
l = [[1, 2, 3, 4], [2, 3, 4, 5], [2, 3, 4]]
new_l = [j for i in l for j in i]
print(new_l)


n = 5

for i in [n]:
    print(i)


l = [2, [1, 2, 3, 4], [2, 3, 4, 5], [2, 3, 4]]
new_l = [j for i in l for j in (i if type(i) == list else [i])]
print(new_l)


l = [2, [1, 2, 3, 4], [2, 3, 4, 5], [2, 3, 4]]
# new_l = []
for i in l:
    if type(i) == list:
        for j in i:
            new_l.append(j)
    else:
        new_l.append(i)
print(new_l)


# # v3
print(sum(l, []))
print([] + [1, 2, 3, 4] + [2, 3, 4, 5] + [2, 3, 4])

# # v1
new_list = []
for i in l:
    new_list.extend(i)

print(new_list)


# v2
new_list = []
i = 0
while i < len(l):
    new_list.extend(l[i])
    i += 1
print(new_list)


s1 = 'hello'
s2 = 'world'
print('hello' ' ' 'world')
print(s1 + ' ' + s2)
print(''.join([s1, ' ', s2]))
print(' '.join([s1, s2]))

# mutable list, set, dict

# v3
s = 'HellO PyThon'
new_s = ''.join([i.lower() if i.isupper() else i.upper() for i in s])
print(new_s)


# v2
s = 'HellO PyThon'
new_s = ''
for i in s:
    new_s += i.lower() if i.isupper() else i.upper()
print(new_s)

# v1
s = 'HellO PyThon'
new_s = ''
for i in s:
    if i.isupper():
        new_s += i.lower()
    else:
        new_s += i.upper()

print(new_s)

# v0
print(s.swapcase())


s = 'hello python'
new_s = ''.join([i for i in set(s) if s.count(i) == 1 and i.isalpha()])
print(new_s)

d = {}
for i in s:
    d[i] = d.get(i, 0) + 1
print(d.items())

new_s = ''
for k, v in d.items():
    if v == 1 and k.isalpha():
        new_s += k
print(new_s)


s = 'hello python'
new_s = ''
for i in set(s):
    if s.count(i) == 1 and i.isalpha(): # i in ascii_letters
        new_s += i

print(new_s)


l = [5, 1, -2, -5, -7, -3, -1, -8, -11, 2, -6, 6, 0, 7, 2, 3, 9]
CPU, RAM

l = [1, 3, 5, 7, 9, -1, -3, -5, -7, -11, 0, 2, 2, 6, -2, -6, -8]

def func(val):
    if val % 2 == 0:
        if val > 0:
            return (True, val < 0, val)
        else:
            return (True, val < 0, -val)
    if val > 0:
        return (False, val < 0, val)
    else:
        return (False, val < 0, -val)

l.sort(key=func)
print(l)
l = [5, 1, -2, -5, -7, -3, -1, -8, -11, 2, -6, 6, 0, 7, 2, 3, 9]

l.sort(key=lambda val: (val % 2 == 0, val < 0, val * (-1, 1)[val > 0]))
print(l)

ll = [
    (False, 5),
    (False, 1),
    (True, -2),
    (True, -6),
    (False, 7),
    (True, -2),
    (False, 3),
    (False, 9)
]
ll.sort()
print(ll)

filter, map, zip



new_l = []
for i in range(50):
    if i % 15 == 0:
        new_l.append(i)

print(new_l)

new_l = [i for i in range(50) if i % 15 == 0]
print(new_l)

def func(val):
    return val % 15 == 0

print(list(filter(func, range(50))))

s = 'hello python world tashkent sergili p37 gruppa'

vowels = 'aoiue'


def func(val):
    return val[-1] not in vowels

result = ' '.join(list(filter(func, s.split())) )
print(result)


students = {
    'jorabek': {
        'name': "Jo'rabek",
        'ball': 40,
    },
    'tohir': {
        'name': 'Tohir',
        'ball': 55,
    },
    'abdulaziz': {
        'name': 'Abdulaziz',
        'ball': 62
    },
    'botirjon': {
        'name': 'Botirjon',
        'ball': 65,
    }
}

def func(val):
    print(val)
    # return students[val]['ball'] >= 60


list(filter(func, students))


l = ['hello', 123, 2.2, 'botir', [2, 3, 4], (2, 3, 4), {2, 3, 4}, 9, 2]
# int, float

def func(val):
    return type(val) in (int, float)
    # return type(val) == int or type(val) == float

print(list(filter(func, l)))


l = ['123', 3, '32', '3', 2, 6, 1]


def func(val):
    if type(val) == str:
        return int(val)
    return val


print(list(map(func, l)))

print(list(map(func, s)))
print(list(map(int, input().split())))
filter()

l = [i + 4 if i == 4 else i for i in l if i % 2 == 0]

"""
yuqoridagidan foydalanib
"""

"""
1. l = [[1, 2, 3, 4], [2,3,4,5], [2,3,4]]
new_list ga [1, 2, 3, 4, 2, 3, 4, 5, 2, 3, 4]

2. s = 'HellO PyThon'
katta harfni kichikka, kichikni katta harfga otkazish kerak
(swapcase methodi ishlatilmasin)

3. s = 'hello python'
1tadan ishlatilgan harflarni chiqaring.

4. l = [5, 1, 2, 6, 7, 2, 3, 9]
tartiblash kerak
l = [1, 3, 5, 7, 9, 6, 2, 2]

"""
