# def g(S, p):
#     if S >= 313 and p == 2:
#         return 1
#     elif S < 313 and p == 2:
#         return 0
#     elif S >= 313 and p < 2:
#         return 0
#     if p % 2 == 0:
#         return g(S + 2, p + 1) and g(S + 3, p + 1) and g(S * 3, p + 1)
#     else:
#         return g(S + 2, p + 1) or g(S + 3, p + 1) or g(S * 3, p + 1)
# for S in range(1, 313):
#     if g(S, 0):
#         print(S)


# def g(S, p):
#     if S >= 313 and p == 3:
#         return 1
#     elif S < 313 and p == 3:
#         return 0
#     elif S >= 313 and p < 3:
#         return 0
#     if p % 2 != 0:
#         return g(S + 2, p + 1) and g(S + 3, p + 1) and g(S * 3, p + 1)
#     else:
#         return g(S + 2, p + 1) or g(S + 3, p + 1) or g(S * 3, p + 1)
# for S in range(1, 313):
#     if g(S, 0):
#         print(S)



def g(S, p):
    if S >= 313 and (p == 2 or p == 4):
        return 1
    elif S < 313 and p == 4:
        return 0
    elif S >= 313 and p < 4:
        return 0
    if p % 2 == 0:
        return g(S + 2, p + 1) and g(S + 3, p + 1) and g(S * 3, p + 1)
    else:
        return g(S + 2, p + 1) or g(S + 3, p + 1) or g(S * 3, p + 1)
for S in range(1, 313):
    if g(S, 0):
        print(S)