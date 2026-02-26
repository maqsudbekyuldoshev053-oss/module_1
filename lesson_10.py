
"""
YODLASH KERAK
mutable - list, set, dict
immutable - int, float, bool, str, tuple
iterable - str, tuple, set, dict, list
hashable - int, float, bool, str, tuple
unhashable - list, set, dict
"""

l = ['132', '3214', '32424', '32']
def function_name(value):
    return int(value) < 1000


print(list(map(int, list(filter(function_name, l)))))
map()


l = ['123', '42', '512', '5386']
def func(val):
    return int(val) < 1000

print(list(map(int, list(filter(func, l)))))



s = "hello python pdp course programming"
l = s.split()

def func(value):
    return len(value) > 5

print(' '.join(list(filter(func, l))))

# 1049
n = input()
if "13" in n:
    print("omadsiz chipta")
else:
    print("omadli chipta")

print('omad'+['li','siz']['13' in input()],'chipta')


s = '010110001001010100000110100100'
print(s.split('1'))
print(len(max(input().split('1'), key=len)))

s = input()

_max = 0
c = 0
for i in s:
    if i == '0':
        c += 1
    else:
        _max = max(_max, c)
        c = 0

print(max(_max, c))


s = input()

_max = c = 0
for i in s:
    c = (c + 1) * (i == '0')
    _max = max(_max, c)

print(max(_max, c))

"""
Yuqoridagidan foydalanib
"""
"""

s = 'hello python world pdp python course programming'
# soz uzunligi 5 dan katta bolganlarini 1 chi harflarini kattada chiqing

['hello', 'python', 'world', 'pdp', 'python', 'course','programming']


1.  s = ['123', '42', '512', '5386']
1000 dan kichik bolgan sonlarni tartiblangan holatda chiqaring.
while ❌, for ❌

2. s = 'hello python world pdp python course programming'
uzunligi toq bo'lgan so'zlarni oxiriga unique belgilar sonini qoshib chiqing.

result = 'hello3 python world5 pdp1 python course6 programmingg'


3. palindromlar(sozlar) funksiyasi yozing — ro‘yxatdagi faqat palindrom so‘zlarni ajratib, yangi ro‘yxat sifatida qaytarsin.

4. soz_tartiblash(matn) funksiyasi yozing — berilgan matndagi so‘zlarni ularning uzunligiga qarab o‘sish tartibida tartiblasin.

5. raqamlar_yigindisi(n) funksiyasini yozing — butun sonning raqamlari yig‘indisini rekursiya yordamida hisoblasin.

6. eng_kop_harf(matn) funksiyasini yozing — berilgan matnda eng ko‘p uchragan harfni topib qaytarsin.
Masalan: eng_kop_harf("assalomu alaykum") → 'a'

"""





