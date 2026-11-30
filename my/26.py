# # #!/usr/bin/env python3
# # import hashlib
# # import requests
# #
# # BASE_URL = "http://ctfinf.ru:10009/"
# #
# #
# # def find_flag():
# #     print("🔍 Поиск флага в заказах 1-50...")
# #     print("-" * 50)
# #
# #     for i in range(1, 51):
# #         order_id = hashlib.md5(str(i).encode()).hexdigest()
# #         url = f"{BASE_URL}/orders/{order_id}"
# #         print(url)
# #         try:
# #             response = requests.get(url, timeout=5)
# #             if "vsosh{" in response.text:
# #                 print(f"🎉 Флаг найден в заказе №{i}")
# #                 print(f"🆔 Order ID: {order_id}")
# #                 print(f"🔗 URL: {url}")
# #
# #                 import re
# #                 flag_match = re.search(r'vsosh\{[^}]+\}', response.text)
# #                 if flag_match:
# #                     print(f"🏴 Флаг: {flag_match.group(0)}")
# #                 break
# #         except:
# #             continue
# #
# #     print("-" * 50)
# #     print("Пример ID для проверки:")
# #     print(f"Заказ №19: {hashlib.md5('19'.encode()).hexdigest()}")
# #
# #
# # if __name__ == "__main__":
# #     find_flag()
# import hashlib, random
#
# _next_id = hashlib.md5(str(random.randint(1, 1000000)).encode()).hexdigest()
# print(_next_id)


import base64

data = """R0kyREFJQlNHUTJTQU1SVEdNUURFTkJWRUFaREdPQkFHSTJUR0lCU0dNNFNBTVJSRzRRREVNWlVFQVlUUU1SQUdJMkRBSUJSSEFZU0FNUlJHNFFERU1SWkVBWkRJTkJBR0kyVEtJQlNHUTNDQU1SVUdJUURDT0JTRUFaRENOWkFHSTJERUlCU0dNNENBTUpZR01RREVNWlNFQVpERU5KQUdFM1RTSUJTR1VZUT09PT0="""

numbers = list(map(int, base64.b32decode(base64.b64decode(data)).split()))

for key in range(256):
    flag = "".join(chr(n ^ key) for n in numbers)
    if all(32 <= ord(c) <= 126 for c in flag):
        print(f"Ключ {key}: {flag}")