data = bytes.fromhex('9d 90 8d 90 bc ab b9 84 8b 97 ce db a0 96 8c a0 91 cf 8b a0 91 90 8b a0 8b 97 cc a0 99 93 bf 98 82'.replace(' ',''))
flag = bytes(b ^ 0xFF for b in data).decode()
print(flag)
assert flag == 'boroCTF{th1$_is_n0t_not_th3_fl@g}'
