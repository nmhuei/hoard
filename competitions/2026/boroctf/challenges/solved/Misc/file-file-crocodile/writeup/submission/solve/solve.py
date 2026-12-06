#!/usr/bin/env python3
# File File Crocodile - PNG polyglot hiding a ZIP whose PK signatures were
# replaced with "FC" (the crocodile's mark). Fix sigs, then password = "croc".
data = open('handout/file_file_crocodile.png', 'rb').read()
i = data.find(b'IEND')
trail = data[i + 8:]                       # 239 bytes appended after IEND
zip_bytes = (trail
    .replace(b'FC\x03\x04', b'PK\x03\x04')   # local file header
    .replace(b'FC\x01\x02', b'PK\x01\x02')   # central directory header
    .replace(b'FC\x05\x06', b'PK\x05\x06'))  # end of central directory
open('recovered.zip', 'wb').write(zip_bytes)
# unzip -P croc recovered.zip  ->  flag.txt
# boroCTF{n3v3r_sm1l3_4t_4_p0lygl0t_cr0c0d1l3}
print("recovered.zip written; password = croc")
