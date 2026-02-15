# 1
# l = [[1, 2, 3, 4], [2, 3, 4, 5], [2, 3, 4]]
# new_list = []
# for i in l:
#     new_list += i
# print(new_list)

# l = [[1, 2, 3, 4], [2, 3, 4, 5], [2, 3, 4]]
# print(sum(l, []))

# l = [[1, 2, 3, 4], [2, 3, 4, 5], [2, 3, 4]]
# new_l= [j for i in l for j in (i if type(i) == list else [i])]
# print(new_l)

# 2
# s = "HellO PyThon"
# for i in range(len(s)):
#     if s[i].isupper():
#         print(s[i].lower(), end = '')
#     else:
#         print(s[i].upper(), end = '')

# s = "HellO PyThon"
# for i in range(len(s)):
#     print(s[i].lower() if s[i].isupper() else s[i].upper(), end= '')

# 3
# s = 'hello python'
# for i in s:
#     if s.count(i) == 1 and i.isalpha():
#         print(i, end =' ')


# 4

# a, b = map(int, input().split())
# p = (a + b) * 2
# s = a * b
# print(s if s > p else p)


# n = input().strip()
# s = all(int(n) % 2 != 0 for d in n)
# a = len(n) % 2 != 0
# if s and a:
#     print("Yes")
# else:
#     print("Not")
#
# N = input().strip()
#
# if all(c in '13579' for c in N) and len(N) % 2 == 1:
#     print("YES")
# else:
#     print("NO")

# n = int(input())
# a, b, c = map(int, input().split())
# if n <= a + b + c:
#     print("Yes")
# else:
#     print("No")

#
# n, k = map(int, input().split())
# print(int(k / n))
#
# n, k = map(int, input().split())
# print(int(k % n))
#
# n = int(input())
# if n % 1 == 0:
#     print("Yes")
# else:
#     print("No")

# l = [[1, 2, 3, 4], [2, 3, 4, 5], [2, 3, 4]]

# a = int(input())
# b = int(input())
# natija = sum(a for i in range(b))
# print(natija)

#
# l = [5, 1, 2, 6, 7, 2, 3, 9]
# def func(val):
#     if val % 2 == 0:
#         return (True, -val)
#     if val % 2 != 0:
#         return(False, val)
#
# l.sort(key=func)
# print(l)

# l = [5, -1, 1, 2, -11, -5,  6, 7, -4, -9,  2, -2, 3, 9]
# def func(val):
#     if val % 2 == 0:
#         return (True, val < 0, val)
#     if val > 0:
#         return (False, val < 0, val)
#     else:
#         return(False, val < 0, -val)
#
# l.sort(key=func)
# print(l)
#
# l = [5, -1, 1, 2, -11, -5,  6, 7, -4, -9,  2, -2, 3, 9]
# def func(val):
#     return((True, val < 0, val) if val % 2 == 0 else((False, val < 0, val) if val > 0 else (False, val < 0, -val) ))
#
# l.sort(key=func)
# print(l)
