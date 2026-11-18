l = [[int(d) for d in x.split()] for x in open('4.txt')]
ravno = 0
for x in l:
    povt2 = [d for d in x if x.count(d) == 2]
    povt1 = [d for d in x if x.count(d) == 1]
    if len(povt2) == 2:
        if len(povt1) == 4: # abs
            minus = [d for d in x if d < 0]
            plus = [d for d in x if d > 0]
            if abs(sum(minus)) > sum(plus):
                ravno = ravno + 1
print(ravno)