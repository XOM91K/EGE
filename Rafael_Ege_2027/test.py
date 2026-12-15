# print(12 // 10)
# print()
# print(9 % 5)
# print(12 % 10)
# print(4 % 2)
# print(a + b)
# print(a  -b)
# print(a * b)
# print(a / b)
# print(a ** b)
#t = 3.5 + 2
# b = True
# k = False
# print(5 == 5)
# print(5 > 5)
# print('2' not in '2132312312')
# print(2 + 6)
# print('2' + '6') # склеивание
# print('4' * 10) # дублироване
# print('2' + 4)
# s = 'Helloasdiugqwdiuqwgdqiudgdwiugwqduwidwgdiwq     auigdasuidau' # str
# # Функции
# print(len(s))
# # Методы
# print(s.count('l')) # считает кол-во символов
# print(s.replace('l', 'Y')) # заменяет
# print(s.index('l'), s.rindex('l'))
# print(s.)
# print(s.isupper())
# print(s.islower())
# print(s.istitle())
# Срезы s[старт:конец:шаг]
# print(s[::])
# print(s[1::2])
# print(s[::3])
# print(s[:4])
#print(s[-3:-1])
# print(s[-3:])
# print(s[-1])
# print(s[-3])
# print(s)
# print(s[2])
# print(s[4])
# print(s[1])
# int float bool str  => int str
# list tuple set dict
# l = [100, -50, 1500, 200, 400, 900, 100, 1000]
# l = sorted(l)
# s = 'ololololo'
# s = s.replace('o', 'O')
# print(s)
# print(sorted(l))
# l.append(400)
# print(l)
# Методы
# l = sorted(l, reverse=True)
# print(l)
# print(sorted(l))
# print(l)
# l.sort()
# print(l)
# l.count(400)
# print(l.count(100)) # возвращает
# print(l.index(-50)) # возвращает
# l.append(500) # не возвращает
# # print(l.append(990))
# print(l)
# # Функции
# print(sorted(l))
# print(sorted(l)[::-1])
# print(sorted(l)[::-1]) # [10, -5, 20]   [20, -5, 10]   [-5, 10, 20]  => [20, 10, -5]
# print(sum(l))
# print(len(l))
# print(max(l))
# print(min(l))

# print(l[-2][-1])
# print(l[1][2])
# print(len(l))
# print(l[1] + l[2])
# print(l[3] + l[-1])
# print(l[:2])
# s = 'privEt'
# print(s[::-1])

# Кортеж tuple
# l = [x for x in range(1, 1_000_000)] # изменяемый
# t = (x for x in range(1, 1_000_000)) # неизменяемый
# print(l.__sizeof__())
# print(l)
# print(t)
# print(t.__sizeof__())
# l[0] = 500
# print(l)
# t[0] = 500
# print(l)

# print(t[1], l[1])
# print(tuple(sorted(t)))

# Множества set
# s = 'abracadabra' # неупорядоченный
# s = set(s)
# print(s[2])
# print(list(s))
# print(tuple(s))
# print(len(set(s)))
# s2 = {3, 4, 4, 4, 5}
# print(s2)
# print(2 + 9)
# print(int('2') + int('9'))
# R = 1231 + 5
# # print(int(R) + 5)
# R = input()
# print(int(R) + 7)

# Ветвления (условия)
# days = 4
# if days > 7:
#     print('Прошла неделя')
# else:
#     print('Не прошла неделя')
# d = 7
# if d % 2 == 0:
#     print('четное')
# else:
#     print('нечетное')
# s = 'asidhas'
# if 'a' in s:
#     print('да есть')
# else:
#     print('нет')
# a = 9
# b = 'hello'
# if a % 2 == 0 and 'h' in b:
#     print('Да')
# else:
#     print('net')
# for x in range(10, 21):
#     print(x)
# for x in range(1, 101):
#     if x % 2 == 0:
#         print(x)
# s = 'abracadabra'
# for x in s:
#     print(x)
# s = '1238721361783925321873212193263218'
# # все четные цифры заменить на #
# for x in '02468':
#     s = s.replace(x, '#')
# s = s.replace('0', '#')
# s = s.replace('2', '#')
# s = s.replace('4', '#')
# s = s.replace('6', '#')
# s = s.replace('8', '#')
# print(s)
# for x in range(2, 101, 2):
#         print(x)

# 1 3 4 6 7 11 12
# 2 5 8 9 10 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27
# l = [9, 10, 11, -2, -3, 4] # 9 11 -3  = 17
# print(sum([x for x in l if x % 2 != 0]))
# # легендари генераторы списков

# x = [2, 10, 2, 1, 1, 3, -7] # < 3
# print(sum([d for d in x if d < 3])) # шаблон ГС

# x = []
# for d in range(1, 101):
#     if d % 2 == 0:
#         x.append(d)
# x = [d for d in range(1, 101) if d % 2 == 0]
# print(x)
for x in range(10, 1, -1):
    print(x)