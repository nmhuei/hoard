#!/usr/bin/env bash
# Beyond the Homepage — BoroCTF 2026
# Flag is in an HTML comment on the homepage; curl + grep extracts it.
curl -s https://6ox3t3alzl51.boroctf.com/ | grep -o 'boroCTF{[^}]*}'
