l = [[int(d) for d in x.split()] for x in open('21.txt')]
for x in l:
    povt2 = [y for y in x if x.count(y) == 2]
    nepovt = [y for y in x if x.count(y) == 1]
    if len(set(povt2)) == 2 and len(nepovt) == 3:
        if (max(nepovt) + min(nepovt)) / 2 < max(povt2):
            print(sum(x))