#!/usr/bin/env python3
# Decode chronos.pcap timing covert channel.
# Run abstimes.txt = `tshark -r chronos.pcap -T fields -e frame.time_relative`
t=[float(x) for x in open('abstimes.txt') if x.strip()]
gaps=[round((t[i+1]-t[i])/0.25) for i in range(len(t)-1)]   # gaps are 1 or 3 units of 0.25s
bits=''.join('0' if g==1 else '1' for g in gaps)            # short gap=0, long gap=1
bits='0'+bits                                               # prepend sync/start bit
flag=''.join(chr(int(bits[i:i+8],2)) for i in range(0,len(bits)-7,8))  # 8-bit MSB-first ASCII
print(flag)
