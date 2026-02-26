
"""
dict, dict comprehension, map, filter, zip
"""
d = {'key' : 'value'}

d = [('key', 'value'), ('key1', 'value1')]

d = dict(d)
print(d['key1'])
print(list(d.items()))
b = d.copy()

d = {
    'key': 'value',
}
d = {}
d = dict()

# list comprehension
l = [i // 3 if i % 3 == 0 else i // 2 for i in range(50) if i % 2 == 0]
print(l)

# set comprehension
s = {i // 3 if i % 3 == 0 else i // 2 for i in range(50) if i % 2 == 0}
print(s)

# dict comprehension
d = {i: i for i in range(50) if i % 2 == 0}
print(list(d.items()))

d = {
    'key': 'value',
    'key1': 'value1',
    # 'key2': 'value2',
    '4324': 'value2',
}

print(list(d.items()))
d.setdefault('key1', '1515')
d.setdefault('botir', '123')
print(list(d.items()))

print('-' * 40)

d = {
    'key': 'value',
    'key1': 'value1',
    # 'key2': 'value2',
    '4324': 'value2',
}

d['key']

"""
list 1000ta element
1ta
789

dict 1000ta element
1ta
789

50ta ballar 50-100

83 O(n)
tohirov botir 83

memory
speed O(n)
"""

print(list(d.items()))
d.update({'key1': '1515', 'botir': '123'})

print(list(d.items()))


l = [1, 2, 3, 4]
print(d.fromkeys(l, '234567'))

k, v = d.popitem()
print(v)

print(list(d.items())) # enumerate orqali index value


print(d.get('key1', '123466'))
print(d['key12'])

d.update(key='valijon', key1='tohirjon')
print(d.values())
d.update({('key2', 2): 'yangi', 'k': '123'})
print(d.values())


d['key'] = 'valijon'
d.copy()
d.clear()

s = {1,2,3}
s.pop()
s.remove(3)
s.update({4})
s.copy()
s.clear()

l = [1]
l.copy()
l.clear()
l.pop(0)
l.insert(0, 5)
l[0] = 5

d1 = d.copy()
d.pop('key')
print(d1.values())
print(d.values())
print(d.values())
if 'key123' in d.keys():
    print(d.pop('key123'))
else:
    print('yoq')
print(d.pop('key123', 'yoq'))


list, set, dict
print(d[(3, 3, 4, 4, ((2, 2), 2))])

print(sorted(d))
l = [3, 2, 1]

l.sort()


# 1
l = [[1, 2, 3, 4], [2, 3, 4, 5], [2, 3, 4]]
new_list = []
for i in l:
    new_list += i
print(new_list)

l = [[1, 2, 3, 4], [2, 3, 4, 5], [2, 3, 4]]
print(sum(l, []))

l = [[1, 2, 3, 4], [2, 3, 4, 5], [2, 3, 4]]
new_l= [j for i in l for j in (i if type(i) == list else [i])]
print(new_l)

2
s = "HellO PyThon"
for i in range(len(s)):
    if s[i].isupper():
        print(s[i].lower(), end = '')
    else:
        print(s[i].upper(), end = '')

s = "HellO PyThon"
for i in range(len(s)):
    print(s[i].lower() if s[i].isupper() else s[i].upper(), end= '')

3
s = 'hello python'
for i in s:
    if s.count(i) == 1 and i.isalpha():
        print(i, end =' ')


4

a, b = map(int, input().split())
p = (a + b) * 2
s = a * b
print(s if s > p else p)


n = input().strip()
s = all(int(n) % 2 != 0 for d in n)
a = len(n) % 2 != 0
if s and a:
    print("Yes")
else:
    print("Not")

N = input().strip()

if all(c in '13579' for c in N) and len(N) % 2 == 1:
    print("YES")
else:
    print("NO")

n = int(input())
a, b, c = map(int, input().split())
if n <= a + b + c:
    print("Yes")
else:
    print("No")


n, k = map(int, input().split())
print(int(k / n))

n, k = map(int, input().split())
print(int(k % n))

n = int(input())
if n % 1 == 0:
    print("Yes")
else:
    print("No")

l = [[1, 2, 3, 4], [2, 3, 4, 5], [2, 3, 4]]

a = int(input())
b = int(input())
natija = sum(a for i in range(b))
print(natija)


l = [5, 1, 2, 6, 7, 2, 3, 9]
def func(val):
    if val % 2 == 0:
        return (True, -val)
    if val % 2 != 0:
        return(False, val)

l.sort(key=func)
print(l)

l = [5, -1, 1, 2, -11, -5,  6, 7, -4, -9,  2, -2, 3, 9]
def func(val):
    if val % 2 == 0:
        return (True, val < 0, val)
    if val > 0:
        return (False, val < 0, val)
    else:
        return(False, val < 0, -val)

l.sort(key=func)
print(l)

l = [5, -1, 1, 2, -11, -5,  6, 7, -4, -9,  2, -2, 3, 9]
def func(val):
    return((True, val < 0, val) if val % 2 == 0 else((False, val < 0, val) if val > 0 else (False, val < 0, -val) ))

l.sort(key=func)
print(l)
