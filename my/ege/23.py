def f(x, y):
    if x > y: # мы не сможем через эти команды вернутся снова, допустим в 72, если его превысим
        return 0
    if x == y:
        return 1
    if x < y:
        if '1' in str(x): # строчный x
            return f(x + 1, y) + f(int(str(x).replace('1', '3')), y)
        else:
            return f(x + 1, y)
        # объяснить почему нельзя так одной строкой
        # return f(x + 1, y) + f(int(str(x).replace('1', '3')) '1' in str(x) else x, y) или наподобие
print(f(13, 35) * f(35, 72)) #объяснить почему нельзя путать с + вместо *
