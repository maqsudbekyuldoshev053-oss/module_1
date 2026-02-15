
a = 17  # 10001
b = 7   #   111
print(a & b)  # 1
print(a | b)  # 10111
print(a ^ b)  # 01001


a = 9  # 1001
b = 13 # 1101

print(a & b)  # 1001
print(a | b)  # 1101
print(a ^ b)  # 100


a = 8 # 1000
b = 3 #   11
print(a & b)  #  0
print(a | b)  # 1011
print(a ^ b)  # 1011


# 1
l = []
l.extend(["apple", "banana", "cherry"])
print(l)

# 2
l.insert(2, "orange")
print(l)

# 3
l.remove("banana")
print(l)

# 4
print(l.index("cherry"))

# 5
fruits = ["apple", "apple", "banana", "apple", "cherry"]
print(fruits.count("apple"))

# 6
l1 = l.pop()
print(l)
print(l1)

# 7
l = [1, 4, 5, 3, 2]
l.sort()
print(l)

l.reverse()
print(l)

# 8
t = ("apple", "banana", "cherry")
t = list(t)
t.append("grape")
t = tuple(t)
print(t)

# 9
nums = [10, 20, 30, 40, 50]
print(nums[ : 3])

# 10
a = (1, 2, 3)
b = (4, 5, 6)
print(a + b)


