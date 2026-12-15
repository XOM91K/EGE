import ipaddress
for x in ipaddress.ip_network('185.249.55.138/255.255.192.0', 0):
    print(x)