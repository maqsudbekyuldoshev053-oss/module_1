# 7
# l = []
# n = int(input())
# for i in range(1, n):
#     c = int(input())
#     l.append(c)
# print(l[-2::])

# l = []
# n = int(input())
# i = 0
# while i < n:
#     a = int(input())
#     l.append(a)
#     i += 1
# print(*l[-2:])

# b = 0
# n = int(input())
# for i in range(n):
#     b = n
#     n = input()
# print(b, n)
#print(hash('python'))

# s = {1, 2, 3, 2, 6,6,4, 4, 7}
# print(s)
# print(type(s))

# s = 'python salom mmanos'
# print(s[::-1])
# print(''.join(reversed(s)))

# s = {2, 3, 9, 1, 4, 3, 6}
# print(sorted(s))

# n = int(input())
# for i in range(2, n + 1):
#     if all(i % j != 0 for j in range(2, i)):
#         print(i, end = ' ')


# import random
# son = random.randint(1, 10)
# print(son)

# for i in range(1, 1000 + 1):
#     print(i)

# import math
# n = 65536
# daraja = int(math.log2(n))
# print(daraja)

# a = {1, 2, 4, 6, 3, 9}
# b = {1, 4, 9, 5, 7}
# print(a.intersection(b))
# print(a.union(b))
# print(a.difference(b))
# print(a.symmetric_difference(b))

# # 1
# p = "salom dunyo python"
# print(" ".join(x[::-1] for x in p.split()))
#  2
# matn = input()
# s = matn.split()
# n = ""
# for i in s:
#     if len(i) > 5:
#         n += i + str(len(i)) + " "
#     else:
#         n += i + " "
# print(n)

#  3
# matn = input()
# kattaHarf = 0
# kichikHarf = 0
# raqam = 0
# belgi = 0
# for i in matn:
#     if i.isupper():
#         kattaHarf += 1
#     elif i.islower():
#         kichikHarf += 1
#     elif i.isdigit():
#         raqam += 1
#     else:
#         belgi += 1
# print("Katta harf: ", kattaHarf )
# print("Kichik harf: ", kichikHarf )
# print("Raqam: ", raqam )
# print("Belgi: ", belgi )

#  4
# l = [[1, 2], [3, 4, 5], [6], [7, 8]]
# l1 = [s for i in l for s in i]
# print(l1)

#  5
# l = ['level', 'python', 'madam', 'car']
# l1 = []
# for i in l:
#     if i == i[::-1]:
#         l1.append(i)
# print(l1)

#  6
# p = input()
# for i in p:
#     s = ord(i)
#     if s % 2 != 0:
#         print(ord(i), end = '')
#     else:
#         print(i, end = '')

