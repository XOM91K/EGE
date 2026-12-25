# def is_prime(d):
#     for x in range(2, int(d ** 0.5) + 1):
#         if d % x == 0:
#             return False
#     return d > 1
# def dels(d):
#     l = []
#     for x in range(2, int(d ** 0.5) + 1):
#         if d % x == 0:
#             if is_prime(x):
#                 l.append(x)
#             if is_prime(d // x):
#                 l.append(d // x)
#     return sorted(set(l))
# for x in range(7_800_001, 10 ** 7):
#     dls = dels(x)
#     if len(dls) > 0:
#         M = dls[0] + dls[-1]
#         if str(M)[-2:] == '63':
#             if M % len(dls) == 0:
#                 print(x, M)