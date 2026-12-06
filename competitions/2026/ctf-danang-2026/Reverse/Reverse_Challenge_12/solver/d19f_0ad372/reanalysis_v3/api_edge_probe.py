import requests, urllib3, json, time
urllib3.disable_warnings()
base='https://d19f0767-2712-4178-a6a2-8abd353a8984.172.31.102.101.nip.io'
url=base+'/api/verify'
CA='7c5038ea9f6b42d1'
probes=[]
# normal controls
probes.append(('json_str_candidate', {'password': CA}, None))
probes.append(('json_int_list_candidate', {'password':[ord(c) for c in CA]}, None))
# alternate key names
for k in ['candidate','input','passwd','pass','submission','flag','data']:
    probes.append((f'altkey_{k}', {k:CA}, None))
# multi key
probes.append(('password_plus_candidate', {'password':'A'*16,'candidate':CA}, None))
probes.append(('candidate_plus_password', {'candidate':CA,'password':'A'*16}, None))
# raw duplicate-key JSON strings: parsers usually keep last key
probes.append(('dup_password_last_candidate', None, '{"password":"AAAAAAAAAAAAAAAA","password":"'+CA+'"}'))
probes.append(('dup_password_first_candidate', None, '{"password":"'+CA+'","password":"AAAAAAAAAAAAAAAA"}'))
# list/string weird but valid JSON
probes += [
 ('nested_list', {'password':[[ord(c) for c in CA]]}, None),
 ('tuple_like_liststr', {'password':list(CA)}, None),
 ('dict_len16', {'password':{str(i):ord(CA[i]) for i in range(16)}}, None),
 ('bool_list', {'password':[True]*16}, None),
 ('nulls', {'password':[None]*16}, None),
 ('unicode_8chars_16bytes', {'password':'é'*8}, None),
 ('unicode_16chars_32bytes', {'password':'é'*16}, None),
 ('spaces_then_candidate_field', {'password':' '*16,'candidate':CA}, None),
]
# form variants via /verify
form_url=base+'/verify'
for name,obj,raw in probes:
    try:
        if raw is not None:
            r=requests.post(url,data=raw,headers={'Content-Type':'application/json'},verify=False,timeout=4)
        else:
            r=requests.post(url,json=obj,verify=False,timeout=4)
        print(name, r.status_code, r.headers.get('content-type',''), r.text.strip()[:180])
    except Exception as e:
        print(name,'ERR',repr(e))
    time.sleep(0.05)
# one form control only
try:
    r=requests.post(form_url,data={'password':CA},verify=False,timeout=4,allow_redirects=False)
    print('form_candidate', r.status_code, r.headers.get('location',''), r.text.strip()[:180])
except Exception as e: print('form_candidate ERR',repr(e))
