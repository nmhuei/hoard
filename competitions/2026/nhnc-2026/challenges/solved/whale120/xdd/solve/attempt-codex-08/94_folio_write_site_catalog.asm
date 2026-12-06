
solve/attempt-codex-08/work/53_folio.so:     file format elf64-x86-64


Disassembly of section .init:

0000000000001000 <.init>:
    1000:	48 83 ec 08          	sub    rsp,0x8
    1004:	48 8b 05 b5 2f 00 00 	mov    rax,QWORD PTR [rip+0x2fb5]        # 3fc0 <__gmon_start__@Base>
    100b:	48 85 c0             	test   rax,rax
    100e:	74 02                	je     1012 <getpid@plt-0x1e>
    1010:	ff d0                	call   rax
    1012:	48 83 c4 08          	add    rsp,0x8
    1016:	c3                   	ret    

Disassembly of section .plt:

0000000000001020 <getpid@plt-0x10>:
    1020:	ff 35 ca 2f 00 00    	push   QWORD PTR [rip+0x2fca]        # 3ff0 <get_module@@Base+0x27e0>
    1026:	ff 25 cc 2f 00 00    	jmp    QWORD PTR [rip+0x2fcc]        # 3ff8 <get_module@@Base+0x27e8>
    102c:	0f 1f 40 00          	nop    DWORD PTR [rax+0x0]

0000000000001030 <getpid@plt>:
    1030:	ff 25 ca 2f 00 00    	jmp    QWORD PTR [rip+0x2fca]        # 4000 <getpid@GLIBC_2.2.5>
    1036:	68 00 00 00 00       	push   0x0
    103b:	e9 e0 ff ff ff       	jmp    1020 <getpid@plt-0x10>

0000000000001040 <fclose@plt>:
    1040:	ff 25 c2 2f 00 00    	jmp    QWORD PTR [rip+0x2fc2]        # 4008 <fclose@GLIBC_2.2.5>
    1046:	68 01 00 00 00       	push   0x1
    104b:	e9 d0 ff ff ff       	jmp    1020 <getpid@plt-0x10>

0000000000001050 <zend_parse_arg_str_slow@plt>:
    1050:	ff 25 ba 2f 00 00    	jmp    QWORD PTR [rip+0x2fba]        # 4010 <zend_parse_arg_str_slow@Base>
    1056:	68 02 00 00 00       	push   0x2
    105b:	e9 c0 ff ff ff       	jmp    1020 <getpid@plt-0x10>

0000000000001060 <zend_wrong_parameters_count_error@plt>:
    1060:	ff 25 b2 2f 00 00    	jmp    QWORD PTR [rip+0x2fb2]        # 4018 <zend_wrong_parameters_count_error@Base>
    1066:	68 03 00 00 00       	push   0x3
    106b:	e9 b0 ff ff ff       	jmp    1020 <getpid@plt-0x10>

0000000000001070 <memset@plt>:
    1070:	ff 25 aa 2f 00 00    	jmp    QWORD PTR [rip+0x2faa]        # 4020 <memset@GLIBC_2.2.5>
    1076:	68 04 00 00 00       	push   0x4
    107b:	e9 a0 ff ff ff       	jmp    1020 <getpid@plt-0x10>

0000000000001080 <fgets@plt>:
    1080:	ff 25 a2 2f 00 00    	jmp    QWORD PTR [rip+0x2fa2]        # 4028 <fgets@GLIBC_2.2.5>
    1086:	68 05 00 00 00       	push   0x5
    108b:	e9 90 ff ff ff       	jmp    1020 <getpid@plt-0x10>

0000000000001090 <memcpy@plt>:
    1090:	ff 25 9a 2f 00 00    	jmp    QWORD PTR [rip+0x2f9a]        # 4030 <memcpy@GLIBC_2.14>
    1096:	68 06 00 00 00       	push   0x6
    109b:	e9 80 ff ff ff       	jmp    1020 <getpid@plt-0x10>

00000000000010a0 <add_assoc_str_ex@plt>:
    10a0:	ff 25 92 2f 00 00    	jmp    QWORD PTR [rip+0x2f92]        # 4038 <add_assoc_str_ex@Base>
    10a6:	68 07 00 00 00       	push   0x7
    10ab:	e9 70 ff ff ff       	jmp    1020 <getpid@plt-0x10>

00000000000010b0 <zend_wrong_parameter_error@plt>:
    10b0:	ff 25 8a 2f 00 00    	jmp    QWORD PTR [rip+0x2f8a]        # 4040 <zend_wrong_parameter_error@Base>
    10b6:	68 08 00 00 00       	push   0x8
    10bb:	e9 60 ff ff ff       	jmp    1020 <getpid@plt-0x10>

00000000000010c0 <_zend_new_array_0@plt>:
    10c0:	ff 25 82 2f 00 00    	jmp    QWORD PTR [rip+0x2f82]        # 4048 <_zend_new_array_0@Base>
    10c6:	68 09 00 00 00       	push   0x9
    10cb:	e9 50 ff ff ff       	jmp    1020 <getpid@plt-0x10>

00000000000010d0 <fopen@plt>:
    10d0:	ff 25 7a 2f 00 00    	jmp    QWORD PTR [rip+0x2f7a]        # 4050 <fopen@GLIBC_2.2.5>
    10d6:	68 0a 00 00 00       	push   0xa
    10db:	e9 40 ff ff ff       	jmp    1020 <getpid@plt-0x10>

00000000000010e0 <strtoul@plt>:
    10e0:	ff 25 72 2f 00 00    	jmp    QWORD PTR [rip+0x2f72]        # 4058 <strtoul@GLIBC_2.2.5>
    10e6:	68 0b 00 00 00       	push   0xb
    10eb:	e9 30 ff ff ff       	jmp    1020 <getpid@plt-0x10>

00000000000010f0 <_emalloc@plt>:
    10f0:	ff 25 6a 2f 00 00    	jmp    QWORD PTR [rip+0x2f6a]        # 4060 <_emalloc@Base>
    10f6:	68 0c 00 00 00       	push   0xc
    10fb:	e9 20 ff ff ff       	jmp    1020 <getpid@plt-0x10>

0000000000001100 <usleep@plt>:
    1100:	ff 25 62 2f 00 00    	jmp    QWORD PTR [rip+0x2f62]        # 4068 <usleep@GLIBC_2.2.5>
    1106:	68 0d 00 00 00       	push   0xd
    110b:	e9 10 ff ff ff       	jmp    1020 <getpid@plt-0x10>

Disassembly of section .plt.got:

0000000000001110 <__cxa_finalize@plt>:
    1110:	ff 25 ba 2e 00 00    	jmp    QWORD PTR [rip+0x2eba]        # 3fd0 <__cxa_finalize@GLIBC_2.2.5>
    1116:	66 90                	xchg   ax,ax

Disassembly of section .text:

0000000000001120 <zif_folio_frame@@Base-0x390>:
    1120:	bf 03 00 00 00       	mov    edi,0x3
    1125:	be 03 00 00 00       	mov    esi,0x3
    112a:	45 31 ff             	xor    r15d,r15d
    112d:	31 ed                	xor    ebp,ebp
    112f:	e8 2c ff ff ff       	call   1060 <zend_wrong_parameters_count_error@plt>
    1134:	bf 01 00 00 00       	mov    edi,0x1
    1139:	31 c9                	xor    ecx,ecx
    113b:	e9 84 05 00 00       	jmp    16c4 <zif_folio_frame@@Base+0x214>
    1140:	48 8d 3d 01 30 00 00 	lea    rdi,[rip+0x3001]        # 4148 <folio_module_entry@@Base+0xa8>
    1147:	48 8d 05 fa 2f 00 00 	lea    rax,[rip+0x2ffa]        # 4148 <folio_module_entry@@Base+0xa8>
    114e:	48 39 f8             	cmp    rax,rdi
    1151:	74 15                	je     1168 <__cxa_finalize@plt+0x58>
    1153:	48 8b 05 56 2e 00 00 	mov    rax,QWORD PTR [rip+0x2e56]        # 3fb0 <get_module@@Base+0x27a0>
    115a:	48 85 c0             	test   rax,rax
    115d:	74 09                	je     1168 <__cxa_finalize@plt+0x58>
    115f:	ff e0                	jmp    rax
    1161:	0f 1f 80 00 00 00 00 	nop    DWORD PTR [rax+0x0]
    1168:	c3                   	ret    
    1169:	0f 1f 80 00 00 00 00 	nop    DWORD PTR [rax+0x0]
    1170:	48 8d 3d d1 2f 00 00 	lea    rdi,[rip+0x2fd1]        # 4148 <folio_module_entry@@Base+0xa8>
    1177:	48 8d 35 ca 2f 00 00 	lea    rsi,[rip+0x2fca]        # 4148 <folio_module_entry@@Base+0xa8>
    117e:	48 29 fe             	sub    rsi,rdi
    1181:	48 89 f0             	mov    rax,rsi
    1184:	48 c1 ee 3f          	shr    rsi,0x3f
    1188:	48 c1 f8 03          	sar    rax,0x3
    118c:	48 01 c6             	add    rsi,rax
    118f:	48 d1 fe             	sar    rsi,1
    1192:	74 14                	je     11a8 <__cxa_finalize@plt+0x98>
    1194:	48 8b 05 2d 2e 00 00 	mov    rax,QWORD PTR [rip+0x2e2d]        # 3fc8 <get_module@@Base+0x27b8>
    119b:	48 85 c0             	test   rax,rax
    119e:	74 08                	je     11a8 <__cxa_finalize@plt+0x98>
    11a0:	ff e0                	jmp    rax
    11a2:	66 0f 1f 44 00 00    	nop    WORD PTR [rax+rax*1+0x0]
    11a8:	c3                   	ret    
    11a9:	0f 1f 80 00 00 00 00 	nop    DWORD PTR [rax+0x0]
    11b0:	f3 0f 1e fa          	endbr64 
    11b4:	80 3d a5 2f 00 00 00 	cmp    BYTE PTR [rip+0x2fa5],0x0        # 4160 <folio_module_entry@@Base+0xc0>
    11bb:	75 2b                	jne    11e8 <__cxa_finalize@plt+0xd8>
    11bd:	55                   	push   rbp
    11be:	48 83 3d 0a 2e 00 00 	cmp    QWORD PTR [rip+0x2e0a],0x0        # 3fd0 <get_module@@Base+0x27c0>
    11c5:	00 
    11c6:	48 89 e5             	mov    rbp,rsp
    11c9:	74 0c                	je     11d7 <__cxa_finalize@plt+0xc7>
    11cb:	48 8b 3d ae 2e 00 00 	mov    rdi,QWORD PTR [rip+0x2eae]        # 4080 <get_module@@Base+0x2870>
    11d2:	e8 39 ff ff ff       	call   1110 <__cxa_finalize@plt>
    11d7:	e8 64 ff ff ff       	call   1140 <__cxa_finalize@plt+0x30>
    11dc:	c6 05 7d 2f 00 00 01 	mov    BYTE PTR [rip+0x2f7d],0x1        # 4160 <folio_module_entry@@Base+0xc0>
    11e3:	5d                   	pop    rbp
    11e4:	c3                   	ret    
    11e5:	0f 1f 00             	nop    DWORD PTR [rax]
    11e8:	c3                   	ret    
    11e9:	0f 1f 80 00 00 00 00 	nop    DWORD PTR [rax+0x0]
    11f0:	f3 0f 1e fa          	endbr64 
    11f4:	e9 77 ff ff ff       	jmp    1170 <__cxa_finalize@plt+0x60>
    11f9:	0f 1f 80 00 00 00 00 	nop    DWORD PTR [rax+0x0]
    1200:	48 8b 05 81 2e 00 00 	mov    rax,QWORD PTR [rip+0x2e81]        # 4088 <get_module@@Base+0x2878>
    1207:	48 31 f8             	xor    rax,rdi
    120a:	48 89 44 24 f8       	mov    QWORD PTR [rsp-0x8],rax
    120f:	48 8b 44 24 f8       	mov    rax,QWORD PTR [rsp-0x8]
    1214:	48 8b 54 24 f8       	mov    rdx,QWORD PTR [rsp-0x8]
    1219:	48 8b 4c 24 f8       	mov    rcx,QWORD PTR [rsp-0x8]
    121e:	48 c1 e0 07          	shl    rax,0x7
    1222:	48 c1 ea 03          	shr    rdx,0x3
    1226:	48 09 d0             	or     rax,rdx
    1229:	48 ba 15 7c 4a 7f b9 	movabs rdx,0x9e3779b97f4a7c15
    1230:	79 37 9e 
    1233:	48 31 c8             	xor    rax,rcx
    1236:	48 89 44 24 f8       	mov    QWORD PTR [rsp-0x8],rax
    123b:	48 8b 44 24 f8       	mov    rax,QWORD PTR [rsp-0x8]
    1240:	48 01 d0             	add    rax,rdx
    1243:	48 89 44 24 f8       	mov    QWORD PTR [rsp-0x8],rax
    1248:	48 8b 44 24 f8       	mov    rax,QWORD PTR [rsp-0x8]
    124d:	48 8b 44 24 f8       	mov    rax,QWORD PTR [rsp-0x8]
    1252:	48 8b 44 24 f8       	mov    rax,QWORD PTR [rsp-0x8]
    1257:	48 8b 15 2a 2e 00 00 	mov    rdx,QWORD PTR [rip+0x2e2a]        # 4088 <get_module@@Base+0x2878>
    125e:	48 83 c0 53          	add    rax,0x53
    1262:	48 31 d0             	xor    rax,rdx
    1265:	48 89 05 1c 2e 00 00 	mov    QWORD PTR [rip+0x2e1c],rax        # 4088 <get_module@@Base+0x2878>
    126c:	66 90                	xchg   ax,ax
    126e:	0f 1f 00             	nop    DWORD PTR [rax]
    1271:	c3                   	ret    
    1272:	66 66 2e 0f 1f 84 00 	data16 cs nop WORD PTR [rax+rax*1+0x0]
    1279:	00 00 00 00 
    127d:	0f 1f 00             	nop    DWORD PTR [rax]
    1280:	31 c0                	xor    eax,eax
    1282:	48 8d 35 17 2f 00 00 	lea    rsi,[rip+0x2f17]        # 41a0 <folio_module_entry@@Base+0x100>
    1289:	48 8d 0d f9 0d 00 00 	lea    rcx,[rip+0xdf9]        # 2089 <get_module@@Base+0x879>
    1290:	0f b6 14 01          	movzx  edx,BYTE PTR [rcx+rax*1]
    1294:	83 f2 5a             	xor    edx,0x5a
    1297:	88 14 06             	mov    BYTE PTR [rsi+rax*1],dl
    129a:	48 83 c0 01          	add    rax,0x1
    129e:	48 83 f8 05          	cmp    rax,0x5
    12a2:	75 ec                	jne    1290 <__cxa_finalize@plt+0x180>
    12a4:	8b 05 e6 0d 00 00    	mov    eax,DWORD PTR [rip+0xde6]        # 2090 <get_module@@Base+0x880>
    12aa:	c6 05 f4 2e 00 00 00 	mov    BYTE PTR [rip+0x2ef4],0x0        # 41a5 <folio_module_entry@@Base+0x105>
    12b1:	48 8d 35 00 2f 00 00 	lea    rsi,[rip+0x2f00]        # 41b8 <folio_module_entry@@Base+0x118>
    12b8:	48 8d 0d c4 0d 00 00 	lea    rcx,[rip+0xdc4]        # 2083 <get_module@@Base+0x873>
    12bf:	c6 05 e6 2e 00 00 00 	mov    BYTE PTR [rip+0x2ee6],0x0        # 41ac <folio_module_entry@@Base+0x10c>
    12c6:	89 05 dc 2e 00 00    	mov    DWORD PTR [rip+0x2edc],eax        # 41a8 <folio_module_entry@@Base+0x108>
    12cc:	8b 05 c2 0d 00 00    	mov    eax,DWORD PTR [rip+0xdc2]        # 2094 <get_module@@Base+0x884>
    12d2:	c6 05 db 2e 00 00 00 	mov    BYTE PTR [rip+0x2edb],0x0        # 41b4 <folio_module_entry@@Base+0x114>
    12d9:	89 05 d1 2e 00 00    	mov    DWORD PTR [rip+0x2ed1],eax        # 41b0 <folio_module_entry@@Base+0x110>
    12df:	31 c0                	xor    eax,eax
    12e1:	0f 1f 80 00 00 00 00 	nop    DWORD PTR [rax+0x0]
    12e8:	0f b6 14 01          	movzx  edx,BYTE PTR [rcx+rax*1]
    12ec:	83 f2 5a             	xor    edx,0x5a
    12ef:	88 14 06             	mov    BYTE PTR [rsi+rax*1],dl
    12f2:	48 83 c0 01          	add    rax,0x1
    12f6:	48 83 f8 06          	cmp    rax,0x6
    12fa:	75 ec                	jne    12e8 <__cxa_finalize@plt+0x1d8>
    12fc:	c6 05 bb 2e 00 00 00 	mov    BYTE PTR [rip+0x2ebb],0x0        # 41be <folio_module_entry@@Base+0x11e>
    1303:	31 c0                	xor    eax,eax
    1305:	48 8d 35 b4 2e 00 00 	lea    rsi,[rip+0x2eb4]        # 41c0 <folio_module_entry@@Base+0x120>
    130c:	48 8d 0d 6a 0d 00 00 	lea    rcx,[rip+0xd6a]        # 207d <get_module@@Base+0x86d>
    1313:	0f 1f 44 00 00       	nop    DWORD PTR [rax+rax*1+0x0]
    1318:	0f b6 14 01          	movzx  edx,BYTE PTR [rcx+rax*1]
    131c:	83 f2 5a             	xor    edx,0x5a
    131f:	88 14 06             	mov    BYTE PTR [rsi+rax*1],dl
    1322:	48 83 c0 01          	add    rax,0x1
    1326:	48 83 f8 06          	cmp    rax,0x6
    132a:	75 ec                	jne    1318 <__cxa_finalize@plt+0x208>
    132c:	c6 05 93 2e 00 00 00 	mov    BYTE PTR [rip+0x2e93],0x0        # 41c6 <folio_module_entry@@Base+0x126>
    1333:	c6 05 46 2e 00 00 01 	mov    BYTE PTR [rip+0x2e46],0x1        # 4180 <folio_module_entry@@Base+0xe0>
    133a:	c3                   	ret    
    133b:	0f 1f 44 00 00       	nop    DWORD PTR [rax+rax*1+0x0]
    1340:	41 57                	push   r15
    1342:	49 89 f3             	mov    r11,rsi
    1345:	41 56                	push   r14
    1347:	41 55                	push   r13
    1349:	41 54                	push   r12
    134b:	49 89 d4             	mov    r12,rdx
    134e:	55                   	push   rbp
    134f:	48 89 fd             	mov    rbp,rdi
    1352:	53                   	push   rbx
    1353:	48 83 ec 08          	sub    rsp,0x8
    1357:	80 3d 22 2e 00 00 00 	cmp    BYTE PTR [rip+0x2e22],0x0        # 4180 <folio_module_entry@@Base+0xe0>
    135e:	75 05                	jne    1365 <__cxa_finalize@plt+0x255>
    1360:	e8 1b ff ff ff       	call   1280 <__cxa_finalize@plt+0x170>
    1365:	4d 85 e4             	test   r12,r12
    1368:	0f 84 2a 01 00 00    	je     1498 <__cxa_finalize@plt+0x388>
    136e:	4b 8d 04 23          	lea    rax,[r11+r12*1]
    1372:	31 db                	xor    ebx,ebx
    1374:	48 89 04 24          	mov    QWORD PTR [rsp],rax
    1378:	0f 1f 84 00 00 00 00 	nop    DWORD PTR [rax+rax*1+0x0]
    137f:	00 
    1380:	45 0f b6 0b          	movzx  r9d,BYTE PTR [r11]
    1384:	4c 8d 2d d5 0c 00 00 	lea    r13,[rip+0xcd5]        # 2060 <get_module@@Base+0x850>
    138b:	45 31 f6             	xor    r14d,r14d
    138e:	4d 89 cf             	mov    r15,r9
    1391:	49 c1 e1 08          	shl    r9,0x8
    1395:	eb 0d                	jmp    13a4 <__cxa_finalize@plt+0x294>
    1397:	66 0f 1f 84 00 00 00 	nop    WORD PTR [rax+rax*1+0x0]
    139e:	00 00 
    13a0:	49 83 c5 04          	add    r13,0x4
    13a4:	49 83 c6 01          	add    r14,0x1
    13a8:	45 0f b6 65 00       	movzx  r12d,BYTE PTR [r13+0x0]
    13ad:	41 0f b6 75 01       	movzx  esi,BYTE PTR [r13+0x1]
    13b2:	4c 89 f7             	mov    rdi,r14
    13b5:	45 0f b6 45 02       	movzx  r8d,BYTE PTR [r13+0x2]
    13ba:	45 0f b6 55 03       	movzx  r10d,BYTE PTR [r13+0x3]
    13bf:	4c 31 cf             	xor    rdi,r9
    13c2:	e8 39 fe ff ff       	call   1200 <__cxa_finalize@plt+0xf0>
    13c7:	41 80 fc ef          	cmp    r12b,0xef
    13cb:	74 7b                	je     1448 <__cxa_finalize@plt+0x338>
    13cd:	41 80 fc 71          	cmp    r12b,0x71
    13d1:	75 cd                	jne    13a0 <__cxa_finalize@plt+0x290>
    13d3:	44 31 c6             	xor    esi,r8d
    13d6:	8b 0d ec 2d 00 00    	mov    ecx,DWORD PTR [rip+0x2dec]        # 41c8 <folio_module_entry@@Base+0x128>
    13dc:	83 f6 37             	xor    esi,0x37
    13df:	41 38 f7             	cmp    r15b,sil
    13e2:	75 bc                	jne    13a0 <__cxa_finalize@plt+0x290>
    13e4:	41 0f b6 c2          	movzx  eax,r10b
    13e8:	48 8d 15 89 0c 00 00 	lea    rdx,[rip+0xc89]        # 2078 <get_module@@Base+0x868>
    13ef:	0f b6 14 02          	movzx  edx,BYTE PTR [rdx+rax*1]
    13f3:	48 85 ed             	test   rbp,rbp
    13f6:	74 28                	je     1420 <__cxa_finalize@plt+0x310>
    13f8:	48 8d 0d a1 2d 00 00 	lea    rcx,[rip+0x2da1]        # 41a0 <folio_module_entry@@Base+0x100>
    13ff:	48 8d 44 1d 00       	lea    rax,[rbp+rbx*1+0x0]
    1404:	4a 8d 34 d1          	lea    rsi,[rcx+r10*8]
    1408:	83 fa 08             	cmp    edx,0x8
    140b:	73 53                	jae    1460 <__cxa_finalize@plt+0x350>
    140d:	f6 c2 04             	test   dl,0x4
    1410:	75 78                	jne    148a <__cxa_finalize@plt+0x37a>
    1412:	85 d2                	test   edx,edx
    1414:	74 0a                	je     1420 <__cxa_finalize@plt+0x310>
    1416:	0f b6 0e             	movzx  ecx,BYTE PTR [rsi]
    1419:	88 08                	mov    BYTE PTR [rax],cl
    141b:	f6 c2 02             	test   dl,0x2
    141e:	75 7c                	jne    149c <__cxa_finalize@plt+0x38c>
    1420:	48 01 d3             	add    rbx,rdx
    1423:	49 83 c3 01          	add    r11,0x1
    1427:	4c 39 1c 24          	cmp    QWORD PTR [rsp],r11
    142b:	0f 85 4f ff ff ff    	jne    1380 <__cxa_finalize@plt+0x270>
    1431:	48 83 c4 08          	add    rsp,0x8
    1435:	48 89 d8             	mov    rax,rbx
    1438:	5b                   	pop    rbx
    1439:	5d                   	pop    rbp
    143a:	41 5c                	pop    r12
    143c:	41 5d                	pop    r13
    143e:	41 5e                	pop    r14
    1440:	41 5f                	pop    r15
    1442:	c3                   	ret    
    1443:	0f 1f 44 00 00       	nop    DWORD PTR [rax+rax*1+0x0]
    1448:	48 85 ed             	test   rbp,rbp
    144b:	74 05                	je     1452 <__cxa_finalize@plt+0x342>
    144d:	44 88 7c 1d 00       	mov    BYTE PTR [rbp+rbx*1+0x0],r15b
    1452:	48 83 c3 01          	add    rbx,0x1
    1456:	eb cb                	jmp    1423 <__cxa_finalize@plt+0x313>
    1458:	0f 1f 84 00 00 00 00 	nop    DWORD PTR [rax+rax*1+0x0]
    145f:	00 
    1460:	48 8b 0e             	mov    rcx,QWORD PTR [rsi]
    1463:	48 8d 78 08          	lea    rdi,[rax+0x8]
    1467:	48 83 e7 f8          	and    rdi,0xfffffffffffffff8
    146b:	48 89 08             	mov    QWORD PTR [rax],rcx
    146e:	48 8b 4c 32 f8       	mov    rcx,QWORD PTR [rdx+rsi*1-0x8]
    1473:	48 89 4c 02 f8       	mov    QWORD PTR [rdx+rax*1-0x8],rcx
    1478:	48 29 f8             	sub    rax,rdi
    147b:	48 29 c6             	sub    rsi,rax
    147e:	01 d0                	add    eax,edx
    1480:	c1 e8 03             	shr    eax,0x3
    1483:	89 c1                	mov    ecx,eax
    1485:	f3 48 a5             	rep movs QWORD PTR es:[rdi],QWORD PTR ds:[rsi]
    1488:	eb 96                	jmp    1420 <__cxa_finalize@plt+0x310>
    148a:	8b 0e                	mov    ecx,DWORD PTR [rsi]
    148c:	89 08                	mov    DWORD PTR [rax],ecx
    148e:	8b 4c 32 fc          	mov    ecx,DWORD PTR [rdx+rsi*1-0x4]
    1492:	89 4c 02 fc          	mov    DWORD PTR [rdx+rax*1-0x4],ecx
    1496:	eb 88                	jmp    1420 <__cxa_finalize@plt+0x310>
    1498:	31 db                	xor    ebx,ebx
    149a:	eb 95                	jmp    1431 <__cxa_finalize@plt+0x321>
    149c:	0f b7 4c 32 fe       	movzx  ecx,WORD PTR [rdx+rsi*1-0x2]
    14a1:	66 89 4c 02 fe       	mov    WORD PTR [rdx+rax*1-0x2],cx
    14a6:	e9 75 ff ff ff       	jmp    1420 <__cxa_finalize@plt+0x310>
    14ab:	0f 1f 44 00 00       	nop    DWORD PTR [rax+rax*1+0x0]

00000000000014b0 <zif_folio_frame@@Base>:
    14b0:	41 57                	push   r15
    14b2:	41 56                	push   r14
    14b4:	41 55                	push   r13
    14b6:	41 54                	push   r12
    14b8:	55                   	push   rbp
    14b9:	53                   	push   rbx
    14ba:	48 83 ec 38          	sub    rsp,0x38
    14be:	8b 6f 2c             	mov    ebp,DWORD PTR [rdi+0x2c]
    14c1:	83 fd 03             	cmp    ebp,0x3
    14c4:	0f 85 56 fc ff ff    	jne    1120 <__cxa_finalize@plt+0x10>
    14ca:	80 7f 58 06          	cmp    BYTE PTR [rdi+0x58],0x6
    14ce:	49 89 fe             	mov    r14,rdi
    14d1:	48 89 f3             	mov    rbx,rsi
    14d4:	0f 85 b6 01 00 00    	jne    1690 <zif_folio_frame@@Base+0x1e0>
    14da:	48 8b 47 50          	mov    rax,QWORD PTR [rdi+0x50]
    14de:	48 8d 48 18          	lea    rcx,[rax+0x18]
    14e2:	41 80 7e 68 06       	cmp    BYTE PTR [r14+0x68],0x6
    14e7:	4c 8b 60 10          	mov    r12,QWORD PTR [rax+0x10]
    14eb:	48 89 4c 24 18       	mov    QWORD PTR [rsp+0x18],rcx
    14f0:	0f 85 ea 01 00 00    	jne    16e0 <zif_folio_frame@@Base+0x230>
    14f6:	49 8b 46 60          	mov    rax,QWORD PTR [r14+0x60]
    14fa:	4c 8d 68 18          	lea    r13,[rax+0x18]
    14fe:	48 8b 40 10          	mov    rax,QWORD PTR [rax+0x10]
    1502:	41 80 7e 78 06       	cmp    BYTE PTR [r14+0x78],0x6
    1507:	48 89 04 24          	mov    QWORD PTR [rsp],rax
    150b:	0f 85 f7 01 00 00    	jne    1708 <zif_folio_frame@@Base+0x258>
    1511:	4d 8b 4e 70          	mov    r9,QWORD PTR [r14+0x70]
    1515:	49 8d 7c 24 20       	lea    rdi,[r12+0x20]
    151a:	49 8b 69 10          	mov    rbp,QWORD PTR [r9+0x10]
    151e:	4c 89 4c 24 10       	mov    QWORD PTR [rsp+0x10],r9
    1523:	48 83 e7 f8          	and    rdi,0xfffffffffffffff8
    1527:	e8 c4 fb ff ff       	call   10f0 <_emalloc@plt>
    152c:	48 8b 14 24          	mov    rdx,QWORD PTR [rsp]
    1530:	4c 89 ee             	mov    rsi,r13
    1533:	31 ff                	xor    edi,edi
    1535:	4c 8b 15 5c 0b 00 00 	mov    r10,QWORD PTR [rip+0xb5c]        # 2098 <get_module@@Base+0x888>
    153c:	48 c7 40 08 00 00 00 	mov    QWORD PTR [rax+0x8],0x0
    1543:	00 
    1544:	49 89 c6             	mov    r14,rax
    1547:	4c 89 60 10          	mov    QWORD PTR [rax+0x10],r12
    154b:	4c 89 10             	mov    QWORD PTR [rax],r10
    154e:	e8 ed fd ff ff       	call   1340 <__cxa_finalize@plt+0x230>
    1553:	48 8d 78 20          	lea    rdi,[rax+0x20]
    1557:	48 89 44 24 08       	mov    QWORD PTR [rsp+0x8],rax
    155c:	48 83 e7 f8          	and    rdi,0xfffffffffffffff8
    1560:	e8 8b fb ff ff       	call   10f0 <_emalloc@plt>
    1565:	4c 8b 15 2c 0b 00 00 	mov    r10,QWORD PTR [rip+0xb2c]        # 2098 <get_module@@Base+0x888>
    156c:	48 8b 54 24 08       	mov    rdx,QWORD PTR [rsp+0x8]
    1571:	4c 89 ee             	mov    rsi,r13
    1574:	48 c7 40 08 00 00 00 	mov    QWORD PTR [rax+0x8],0x0
    157b:	00 
    157c:	48 8d 78 18          	lea    rdi,[rax+0x18]
    1580:	49 89 c7             	mov    r15,rax
    1583:	4c 89 10             	mov    QWORD PTR [rax],r10
    1586:	48 89 50 10          	mov    QWORD PTR [rax+0x10],rdx
    158a:	48 8b 14 24          	mov    rdx,QWORD PTR [rsp]
    158e:	e8 ad fd ff ff       	call   1340 <__cxa_finalize@plt+0x230>
    1593:	48 8d 7d 20          	lea    rdi,[rbp+0x20]
    1597:	41 c6 44 07 18 00    	mov    BYTE PTR [r15+rax*1+0x18],0x0
    159d:	48 83 e7 f8          	and    rdi,0xfffffffffffffff8
    15a1:	49 89 47 10          	mov    QWORD PTR [r15+0x10],rax
    15a5:	e8 46 fb ff ff       	call   10f0 <_emalloc@plt>
    15aa:	4c 8b 15 e7 0a 00 00 	mov    r10,QWORD PTR [rip+0xae7]        # 2098 <get_module@@Base+0x888>
    15b1:	4c 8b 4c 24 10       	mov    r9,QWORD PTR [rsp+0x10]
    15b6:	48 89 ea             	mov    rdx,rbp
    15b9:	48 c7 40 08 00 00 00 	mov    QWORD PTR [rax+0x8],0x0
    15c0:	00 
    15c1:	48 8d 78 18          	lea    rdi,[rax+0x18]
    15c5:	49 89 c5             	mov    r13,rax
    15c8:	4c 89 10             	mov    QWORD PTR [rax],r10
    15cb:	49 8d 71 18          	lea    rsi,[r9+0x18]
    15cf:	48 89 68 10          	mov    QWORD PTR [rax+0x10],rbp
    15d3:	e8 b8 fa ff ff       	call   1090 <memcpy@plt>
    15d8:	8b 05 ea 2b 00 00    	mov    eax,DWORD PTR [rip+0x2bea]        # 41c8 <folio_module_entry@@Base+0x128>
    15de:	41 c6 44 2d 18 00    	mov    BYTE PTR [r13+rbp*1+0x18],0x0
    15e4:	a8 01                	test   al,0x1
    15e6:	0f 85 8c 00 00 00    	jne    1678 <zif_folio_frame@@Base+0x1c8>
    15ec:	49 8d 7e 18          	lea    rdi,[r14+0x18]
    15f0:	49 8d 54 24 01       	lea    rdx,[r12+0x1]
    15f5:	31 f6                	xor    esi,esi
    15f7:	e8 74 fa ff ff       	call   1070 <memset@plt>
    15fc:	48 8b 74 24 18       	mov    rsi,QWORD PTR [rsp+0x18]
    1601:	4c 89 e2             	mov    rdx,r12
    1604:	48 89 c7             	mov    rdi,rax
    1607:	e8 34 fd ff ff       	call   1340 <__cxa_finalize@plt+0x230>
    160c:	41 c6 44 06 18 00    	mov    BYTE PTR [r14+rax*1+0x18],0x0
    1612:	e8 a9 fa ff ff       	call   10c0 <_zend_new_array_0@plt>
    1617:	4c 89 f1             	mov    rcx,r14
    161a:	48 89 df             	mov    rdi,rbx
    161d:	ba 04 00 00 00       	mov    edx,0x4
    1622:	48 89 03             	mov    QWORD PTR [rbx],rax
    1625:	48 8d 35 d4 09 00 00 	lea    rsi,[rip+0x9d4]        # 2000 <get_module@@Base+0x7f0>
    162c:	c7 43 08 07 03 00 00 	mov    DWORD PTR [rbx+0x8],0x307
    1633:	e8 68 fa ff ff       	call   10a0 <add_assoc_str_ex@plt>
    1638:	4c 89 f9             	mov    rcx,r15
    163b:	48 89 df             	mov    rdi,rbx
    163e:	ba 04 00 00 00       	mov    edx,0x4
    1643:	48 8d 35 bb 09 00 00 	lea    rsi,[rip+0x9bb]        # 2005 <get_module@@Base+0x7f5>
    164a:	e8 51 fa ff ff       	call   10a0 <add_assoc_str_ex@plt>
    164f:	48 83 c4 38          	add    rsp,0x38
    1653:	4c 89 e9             	mov    rcx,r13
    1656:	48 89 df             	mov    rdi,rbx
    1659:	ba 07 00 00 00       	mov    edx,0x7
    165e:	5b                   	pop    rbx
    165f:	48 8d 35 a4 09 00 00 	lea    rsi,[rip+0x9a4]        # 200a <get_module@@Base+0x7fa>
    1666:	5d                   	pop    rbp
    1667:	41 5c                	pop    r12
    1669:	41 5d                	pop    r13
    166b:	41 5e                	pop    r14
    166d:	41 5f                	pop    r15
    166f:	e9 2c fa ff ff       	jmp    10a0 <add_assoc_str_ex@plt>
    1674:	0f 1f 40 00          	nop    DWORD PTR [rax+0x0]
    1678:	bf 90 d0 03 00       	mov    edi,0x3d090
    167d:	e8 7e fa ff ff       	call   1100 <usleep@plt>
    1682:	e9 65 ff ff ff       	jmp    15ec <zif_folio_frame@@Base+0x13c>
    1687:	66 0f 1f 84 00 00 00 	nop    WORD PTR [rax+rax*1+0x0]
    168e:	00 00 
    1690:	4c 8d 7f 50          	lea    r15,[rdi+0x50]
    1694:	ba 01 00 00 00       	mov    edx,0x1
    1699:	48 8d 74 24 28       	lea    rsi,[rsp+0x28]
    169e:	4c 89 ff             	mov    rdi,r15
    16a1:	e8 aa f9 ff ff       	call   1050 <zend_parse_arg_str_slow@plt>
    16a6:	89 c2                	mov    edx,eax
    16a8:	48 8b 44 24 28       	mov    rax,QWORD PTR [rsp+0x28]
    16ad:	84 d2                	test   dl,dl
    16af:	0f 85 29 fe ff ff    	jne    14de <zif_folio_frame@@Base+0x2e>
    16b5:	bf 09 00 00 00       	mov    edi,0x9
    16ba:	b9 04 00 00 00       	mov    ecx,0x4
    16bf:	bd 01 00 00 00       	mov    ebp,0x1
    16c4:	48 83 c4 38          	add    rsp,0x38
    16c8:	4d 89 f8             	mov    r8,r15
    16cb:	89 ee                	mov    esi,ebp
    16cd:	31 d2                	xor    edx,edx
    16cf:	5b                   	pop    rbx
    16d0:	5d                   	pop    rbp
    16d1:	41 5c                	pop    r12
    16d3:	41 5d                	pop    r13
    16d5:	41 5e                	pop    r14
    16d7:	41 5f                	pop    r15
    16d9:	e9 d2 f9 ff ff       	jmp    10b0 <zend_wrong_parameter_error@plt>
    16de:	66 90                	xchg   ax,ax
    16e0:	4d 8d 7e 60          	lea    r15,[r14+0x60]
    16e4:	48 8d 74 24 28       	lea    rsi,[rsp+0x28]
    16e9:	ba 02 00 00 00       	mov    edx,0x2
    16ee:	4c 89 ff             	mov    rdi,r15
    16f1:	e8 5a f9 ff ff       	call   1050 <zend_parse_arg_str_slow@plt>
    16f6:	84 c0                	test   al,al
    16f8:	74 36                	je     1730 <zif_folio_frame@@Base+0x280>
    16fa:	48 8b 44 24 28       	mov    rax,QWORD PTR [rsp+0x28]
    16ff:	e9 f6 fd ff ff       	jmp    14fa <zif_folio_frame@@Base+0x4a>
    1704:	0f 1f 40 00          	nop    DWORD PTR [rax+0x0]
    1708:	4d 8d 7e 70          	lea    r15,[r14+0x70]
    170c:	48 8d 74 24 28       	lea    rsi,[rsp+0x28]
    1711:	ba 03 00 00 00       	mov    edx,0x3
    1716:	4c 89 ff             	mov    rdi,r15
    1719:	e8 32 f9 ff ff       	call   1050 <zend_parse_arg_str_slow@plt>
    171e:	84 c0                	test   al,al
    1720:	74 26                	je     1748 <zif_folio_frame@@Base+0x298>
    1722:	4c 8b 4c 24 28       	mov    r9,QWORD PTR [rsp+0x28]
    1727:	e9 e9 fd ff ff       	jmp    1515 <zif_folio_frame@@Base+0x65>
    172c:	0f 1f 40 00          	nop    DWORD PTR [rax+0x0]
    1730:	bf 09 00 00 00       	mov    edi,0x9
    1735:	b9 04 00 00 00       	mov    ecx,0x4
    173a:	bd 02 00 00 00       	mov    ebp,0x2
    173f:	eb 83                	jmp    16c4 <zif_folio_frame@@Base+0x214>
    1741:	0f 1f 80 00 00 00 00 	nop    DWORD PTR [rax+0x0]
    1748:	bf 09 00 00 00       	mov    edi,0x9
    174d:	b9 04 00 00 00       	mov    ecx,0x4
    1752:	e9 6d ff ff ff       	jmp    16c4 <zif_folio_frame@@Base+0x214>
    1757:	66 0f 1f 84 00 00 00 	nop    WORD PTR [rax+rax*1+0x0]
    175e:	00 00 

0000000000001760 <zm_startup_folio@@Base>:
    1760:	41 54                	push   r12
    1762:	55                   	push   rbp
    1763:	53                   	push   rbx
    1764:	48 83 c4 80          	add    rsp,0xffffffffffffff80
    1768:	80 3d 11 2a 00 00 00 	cmp    BYTE PTR [rip+0x2a11],0x0        # 4180 <folio_module_entry@@Base+0xe0>
    176f:	75 05                	jne    1776 <zm_startup_folio@@Base+0x16>
    1771:	e8 0a fb ff ff       	call   1280 <__cxa_finalize@plt+0x170>
    1776:	48 8d 35 95 08 00 00 	lea    rsi,[rip+0x895]        # 2012 <get_module@@Base+0x802>
    177d:	48 8d 3d 90 08 00 00 	lea    rdi,[rip+0x890]        # 2014 <get_module@@Base+0x804>
    1784:	e8 47 f9 ff ff       	call   10d0 <fopen@plt>
    1789:	48 89 c5             	mov    rbp,rax
    178c:	48 85 c0             	test   rax,rax
    178f:	74 7b                	je     180c <zm_startup_folio@@Base+0xac>
    1791:	49 bc 54 72 61 63 65 	movabs r12,0x6950726563617254
    1798:	72 50 69 
    179b:	48 89 e3             	mov    rbx,rsp
    179e:	66 90                	xchg   ax,ax
    17a0:	48 89 ea             	mov    rdx,rbp
    17a3:	be 80 00 00 00       	mov    esi,0x80
    17a8:	48 89 df             	mov    rdi,rbx
    17ab:	e8 d0 f8 ff ff       	call   1080 <fgets@plt>
    17b0:	48 85 c0             	test   rax,rax
    17b3:	74 53                	je     1808 <zm_startup_folio@@Base+0xa8>
    17b5:	4c 39 23             	cmp    QWORD PTR [rbx],r12
    17b8:	75 e6                	jne    17a0 <zm_startup_folio@@Base+0x40>
    17ba:	66 81 7b 08 64 3a    	cmp    WORD PTR [rbx+0x8],0x3a64
    17c0:	75 de                	jne    17a0 <zm_startup_folio@@Base+0x40>
    17c2:	31 f6                	xor    esi,esi
    17c4:	48 8d 7c 24 0a       	lea    rdi,[rsp+0xa]
    17c9:	ba 0a 00 00 00       	mov    edx,0xa
    17ce:	31 db                	xor    ebx,ebx
    17d0:	e8 0b f9 ff ff       	call   10e0 <strtoul@plt>
    17d5:	85 c0                	test   eax,eax
    17d7:	0f 95 c3             	setne  bl
    17da:	48 89 ef             	mov    rdi,rbp
    17dd:	e8 5e f8 ff ff       	call   1040 <fclose@plt>
    17e2:	89 1d e0 29 00 00    	mov    DWORD PTR [rip+0x29e0],ebx        # 41c8 <folio_module_entry@@Base+0x128>
    17e8:	e8 43 f8 ff ff       	call   1030 <getpid@plt>
    17ed:	83 f0 44             	xor    eax,0x44
    17f0:	48 63 f8             	movsxd rdi,eax
    17f3:	e8 08 fa ff ff       	call   1200 <__cxa_finalize@plt+0xf0>
    17f8:	48 83 ec 80          	sub    rsp,0xffffffffffffff80
    17fc:	31 c0                	xor    eax,eax
    17fe:	5b                   	pop    rbx
    17ff:	5d                   	pop    rbp
    1800:	41 5c                	pop    r12
    1802:	c3                   	ret    
    1803:	0f 1f 44 00 00       	nop    DWORD PTR [rax+rax*1+0x0]
    1808:	31 db                	xor    ebx,ebx
    180a:	eb ce                	jmp    17da <zm_startup_folio@@Base+0x7a>
    180c:	31 db                	xor    ebx,ebx
    180e:	eb d2                	jmp    17e2 <zm_startup_folio@@Base+0x82>

0000000000001810 <get_module@@Base>:
    1810:	48 8b 05 a1 27 00 00 	mov    rax,QWORD PTR [rip+0x27a1]        # 3fb8 <get_module@@Base+0x27a8>
    1817:	c3                   	ret    

Disassembly of section .fini:

0000000000001818 <.fini>:
    1818:	48 83 ec 08          	sub    rsp,0x8
    181c:	48 83 c4 08          	add    rsp,0x8
    1820:	c3                   	ret    
