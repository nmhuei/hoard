# George Orwell — BoroCTF 2026
# Decode the Chr() codepoint sequence embedded in the compiled AHK binary.
# Extracted via: strings big_brother | grep -A 20 'iloveboroctf'

codepoints = [
    98, 111, 114, 111, 67, 84, 70, 123,   # boroCTF{
    65, 72, 75, 95, 49, 115, 95,           # AHK_1s_
    108, 73, 115, 43, 101, 110, 105,       # lIs+eni
    52, 103, 125,                           # 4g}
]

flag = ''.join(chr(c) for c in codepoints)
print(flag)  # boroCTF{AHK_1s_lIs+eni4g}
