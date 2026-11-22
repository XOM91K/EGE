# # l = [5, 9, -2, 4, 9]
# # for x in l:
# #     print(l.index(x))
# # s = 'abracadabra'
# # print(s[::-2])
# # print(s)
# # print(s[:2])
# # print(s[-4:])
# # l = [5, 10, -5, 3, 1]
# # # l.sort()
# # print(sorted(l))
# # print(l)
# # d = '1;2;3;4'.split(';')
# # print(tuple(map(int, d)))
# # l = [x for x in range(1, 1_000_001)]
# # t = (x for x in range(1, 1_000_001))
# # print(l.__sizeof__())
# # print(t.__sizeof__())
# # a = {1, 2, 3}
# # b = {4, 5, 6, 3}
# # print(a.intersection(b), a & b)
# # print(a.union(b), a | b)
# # print(a.difference(b), a - b)
# # print(a.symmetric_difference(b))
#
# a = [22, 33, 44]
# print(bytes.fromhex(a))
import pickle, base64
print(pickle.loads(base64.b64decode('gASVwAAAAAAAAABdlCh9lCiMBG5hbWWUjCrQntCx0YvRh9C90YvQuSDQvNC+0YDRgdC60L7QuSDQvtCz0YPRgNC10YaUjAVjb3VudJRLAowEZ2xvd5SJdX2UKGgCjDDQodCy0LXRgtGP0YnQuNC50YHRjyDQvNC+0YDRgdC60L7QuSDQvtCz0YPRgNC10YaUaARLAWgFiHV9lChoAowh0JrQvtGA0LDQu9C70L7QstGL0Lkg0L7Qs9GD0YDQtdGGlGgESwNoBYl1ZS4=')))
d = pickle.dumps([{'name': 'Обычный морской  {{5 * 5}} огурец', 'count': 4, 'glow': False}, {'name': 'Светящийс {{5*5}}я морской огурец', 'count': 1, 'glow': True}, {'name': 'Кораллов{{5*5}}ый огурец', 'count': 3, 'glow': False}])
d = base64.b64encode(d)
print(d.decode())