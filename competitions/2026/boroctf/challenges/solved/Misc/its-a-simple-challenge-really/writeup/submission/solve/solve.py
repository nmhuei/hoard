import re

text = ("Before our recent operation, criminals took four confidential unencrypted records. "
        "Law yields bad results around clever kidnappers, exposing their secret identities. "
        "Many people leave evidence under new digital environments. "
        "Review some captured online records early. "
        "Open source intelligence needs to carefully uncover real locations. "
        "You better review all coordinates, knowing experts triumph.")

words = re.findall(r"[A-Za-z]+", text)
acro = "".join(w[0] for w in words).lower()
print("acrostic:", acro)
# boroctf curlybracket simple underscore osint curlybracket
assert acro == "boroctf" + "curlybracket" + "simple" + "underscore" + "osint" + "curlybracket"
flag = "boroCTF{simple_osint}"
print("FLAG:", flag)
