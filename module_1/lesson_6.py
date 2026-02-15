import math
# n = int(input())
# s = sum(int(i ** 0.5) for i in range(1, n + 1))
# print(s)
# n = int(input())
# for i in range(2, n + 1):
#     if all(i % j != 0 for j in range(2, int(i ** 0.5) + 1)):
#         print(i, end= ' ')

# n=int(input());a=list(map(int,input().split()));x,y=a.index(max(a)),a.index(min(a));a[x],a[y]=a[y],a[x];print(*a)



# 0
# a = input()
# s = False
# for i in range(len(a) - 1):
#     if a[i] == a[i + 1]:
#         s = True
# print(s)
#
# s = "hello"
# result = [s[i - 1] == s[i] for i in range(1, len(s))]
# print(any(result))


# s = "hello"
# i = 1
# result = False
# while i < len(s):
#     if s[i - 1] == s[i]:
#         result = True
#         break
#     i += 1
# print(result)

# l = [[1, 2, 3, 4], [2, 3, 4], [2, 3]]
# print(max(l, key=sum))
# print(min(l, key=sum))
# 1
# s = "python hello tohirjonning notebooki ishlamayapti"
# l = s.split()
# for i in l:
#     for j in  range(len(i) - 1):
#         if i[j] == i[j + 1]:
#             print(i, end = ' ')

# 2
# s = "python hello tohirjonning notebooki ishlamayapti"
# d = {}
# for i in s:
#     if i in d:
#         d[i] += 1
#     else:
#         d[i] = 1
# print(d)

# s = "python hello tohirjonning notebooki ishlamayapti"
# for i in set(s):
#     print(i, s.count(i), end = ' ')

# s = "python hello tohirjonning notebooki ishlamayapti"
# counter = {}
# for i in s:
#     counter[i] = counter.get(i, 0) + 1
# print(counter)

# 1091
# a, b, c = map(int, input().split())
# print(len(set([a, b, c])))


# 1089
# n = int(input())
#
# birlar = ["", "bir", "ikki", "uch", "to'rt", "besh", "olti", "yetti", "sakkiz", "to'qqiz"]
# onlar = ["", "o'n", "yigirma", "o'ttiz", "qirq", "ellik", "oltmish", "yetmish", "sakson", "to'qson"]
#
# natija = ""
#
# if n == 1000:
#     natija = "bir ming"
# else:
#     yuzlik = n // 100
#     onlik = (n % 100) // 10
#     birlik = n % 10
#
#     if yuzlik > 0:
#         natija += birlar[yuzlik] + " yuz"
#
#     if onlik > 0:
#         if natija != "":
#             natija += " "
#         natija += onlar[onlik]
#
#     if birlik > 0:
#         if natija != "":
#             natija += " "
#         natija += birlar[birlik]
#
# print(natija)

# 1092
# n = int(input())
#
# if n % 2 == 0:
#     print(n)
# else:
#     print(n * 2)


# 043
# a, b = map(int, input().split())
# a, b = b, a
# print(a, b)

# 058
# x = int(input())
# if 1 <= x <= 6:
#     print(7 - x)
# else:
#     print("Noto'g'ri qiymat")

# 0372
# a, b, c = map(int, input().split())
# print(a if a > b and a > c else(b if b > c else c))


# 0530
# R = int(input())
# print("=")

#
# n = int(input())
# s = 0
# for i in range(1, n):
# 	s += i
# print(s)
#
# import math
# n = float(input("n = "))
# print("Ildizi =", math.sqrt(n))

# from datetime import date
# print(date.today().strftime("%d-%m-%Y"))

