import ipaddress
for x in ipaddress.ip_network('46.29.170.214/255.255.128.0', 0):
    x = str(x).split('.')
    if (int(x[0]) + int(x[1]) + int(x[2]) == int(x[3])) or (int(x[3]) + int(x[1]) + int(x[0]) == int(x[2])):
        print(x)