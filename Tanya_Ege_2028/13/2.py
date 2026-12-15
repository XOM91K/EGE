import ipaddress
for x in ipaddress.ip_network('137.142.233.95/255.255.255.128', 0):
    print(x)