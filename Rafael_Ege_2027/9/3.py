l = [[int(d) for d in x.split()] for x in open('3.txt')]
ct = 0
for x in l:
    # 70 70 70 50 50 50 46
    povt3 = [d for d in x if x.count(d) == 3]
    if len(povt3) == 6:
        if max(povt3) > sum(x) - sum(povt3):
            print(x)