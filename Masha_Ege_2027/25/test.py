# def dels(d):
#     l = []
#     for x in range(1, int(d ** 0.5) + 1):
#         if d % x == 0:
#             l.append(x)
#             l.append(d // x)
#     return sorted(set(l))
# print(dels(121))
def is_prime(d):
    for x in range(2, int(d ** 0.5) + 1):
        if d % x == 0:
            return False
    return d > 1
print(is_prime(31))
print(is_prime(649))
print(is_prime(137))
print(is_prime(1))