Manual solve — no automated script captures the flag.

Reproduction:
  python3 -c 'd=open("handout/billie.jpg","rb").read();i=d.find(b"PK\x03\x04");open("extracted.zip","wb").write(d[i:])'
  fcrackzip -u -D -p rockyou.txt extracted.zip   # password: badguy
  unzip -P badguy extracted.zip                  # produces eilish.png
  # Open eilish.png and read the flag printed on the t-shirt: boroCTF{im_a_good_guy}
