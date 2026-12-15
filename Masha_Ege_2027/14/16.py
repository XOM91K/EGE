def v35(d):
    l = []
    while d > 0:
        l.append(d % 36)
        d //= 36
    return l[::-1]
c = 5 * 1296 ** 2021 - 4 * 216 ** 2022 + 3 * 36 ** 2023 - 2 * 6  ** 2024 - 2025
c = v35(c)
print(len([x for x in c if x % 2 == 0]))