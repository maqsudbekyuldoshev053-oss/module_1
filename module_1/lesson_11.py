# 0
# s = "HelLo PyThoN woRlD"
# for i in range(len(s)):
#     print(s[i].lower(), end='')

# s = "HelLo PyThoN woRlD"
# print(''.join(map(str.lower, s)))

# 1
# s =  "python hello, python, computer rever world. Python is awesome, hello, world!".lower()
# l = s.split()
# def func(val):
#     return val.strip(', . !')
# s = list(map(func, l))


# new_l = {}
# for i in s:
#     new_l[i] = new_l.get(i, 0)+1
# print(new_l)

# 0
# s = [12, 14, 13, 6, 7, 3]
# print(list(map(lambda i:" juft" if i % 2 == 0 else "toq", s)))

# 1
# s = int(input())
# print((lambda i:"juft" if i % 2 == 0 else "toq") (s))

# 2
# a, b = map(int, input().split())

# def func(a, b):
#     return a if a > b else b
#
# t = lambda a, b: a if a > b else b
# print(t(a=a, b=b))

# 3
# s = [2, 4, -4, 8, -78, -3]
# print(list(filter(lambda i:i if i > 0 else "", s)))

# 4
# s = [2, 3, 4, 5]
# print(list(map(lambda i: i ** 2, s)))

# 6
# t = (lambda a1, b1, c1:(a + b + c) / 3)
# a, b, c = map(int, input().split())
# print(t(a, b, c))

# 7
# s = "salom pythonchi"
# l = s.split()
# def func(val):
#     return val[0].upper()
# print(func(s))


# n = int(input())
# print(n // 2 + 1)

# n = int(input())
# if n % 4 != 0:
#     print(-1)
# else:
#     print(n // 2)

# n = int(input())
# foiz = n / 100
# if foiz.is_integer():
#     print(int(foiz))
# else:
#     print(foiz)

# a, b = map(int, input().split())
# print(a * 5 + b - 1)

# c = float(input())
# print(c + 273.15)
# print(c * 1.80 + 32.00)

# a, b = map(int, input().split())
# if a >  b:
#   a,b = b,a
# s = 0
# for i in range(a, b + 1):
#     if i % 3 == 0 and i % 7 != 0:
#         s += i
# print(s)

# for son in range(10, 100):
#     if (son // 10) % 2 == 0:
#         print(son, end=' ')

