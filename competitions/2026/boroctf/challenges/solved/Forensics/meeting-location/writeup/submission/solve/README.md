Manual solve — no standalone script. See the archive writeup for full reproduction steps.

Commands that capture the flag:
  tshark -r meeting.pcap -Y "icmp && data.len==1" -T fields -e data.data
  python3 -c 'import base64; print("boroCTF{" + base64.b64decode("WWFzX01hcmluYV9DaXJjdWl0").decode() + "}")'
