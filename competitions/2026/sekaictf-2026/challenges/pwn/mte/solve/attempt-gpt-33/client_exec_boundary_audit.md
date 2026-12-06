# Client/server post-handoff boundary audit

This is a focused recheck of the path that would let uid 1000 operate the `/dev/mte_driver` fd after the stale-fd handoff placed it in the setuid client.  It does not repeat the stale-fd exploit or the kernel UAF work; it asks whether public traffic can become authenticated hidden `EXEC` traffic or an arbitrary driver ioctl.

## Findings

- The `EXEC` token is recognized in the public parser, but only exact `EXEC` or `EXEC` followed by space/tab reaches the hidden helper at `0x1013890`.
- The hidden helper checks the received `SCM_CREDENTIALS` tuple before it clears the shellcode mmap or decodes hex.  The comparisons are `cred.pid == state+0x10`, `cred.uid == state+0x14`, and `cred.gid == state+0x18`; failure branches to the ordinary formatted error path.
- The hex decoder has a separate mmap-size bound check (`cmp x8, x11; b.hs fail`) before each byte store.  Long `EXEC` lines therefore do not give a pre-auth decoder overflow, and post-auth decode is capped by the mapped length.
- The Binder response parser copies server object payloads with explicit length checks before 0x44/0x48-byte stack copies.  The suspicious object handlers around `0x1014174` and `0x1014238` compare `offset + size` against the Binder buffer length before copying.
- The public server random/oracle path still uses fixed visible driver ioctl numbers (`0x4d11` and `0x40104d10`); I did not find a public field that becomes an arbitrary ioctl number.

## Evidence snippets

### `EXEC` dispatch gate
```asm
 1012efc:      	cmp	x23, #0x4
 1012f00:      	b.eq	0x1012f18 <.text+0xc28>
 1012f04:      	ldrb	w8, [x24, #0x4]
 1012f08:      	cmp	w8, #0x20
 1012f0c:      	b.eq	0x1012f18 <.text+0xc28>
 1012f10:      	cmp	w8, #0x9
 1012f14:      	b.ne	0x1012d7c <.text+0xa8c>
 1012f18:      	ldr	w1, [sp, #0x54]
 1012f1c:      	ldp	x2, x3, [sp, #0x30]
 1012f20:      	ldr	w0, [sp, #0x74]
 1012f24:      	mov	x4, x24
 1012f28:      	mov	x5, x23
 1012f2c:      	add	w8, w1, #0x1
 1012f30:      	str	w8, [sp, #0x44]
 1012f34:      	bl	0x1013890 <.text+0x15a0>
```
### Hidden `EXEC` credential check before decode
```asm
 1013890:      	sub	sp, sp, #0x80
 1013894:      	stp	x30, x23, [sp, #0x50]
 1013898:      	stp	x22, x21, [sp, #0x60]
 101389c:      	stp	x20, x19, [sp, #0x70]
 10138a0:      	mov	w19, w1
 10138a4:      	mov	w20, w0
 10138a8:      	cbz	x3, 0x1013998 <.text+0x16a8>
 10138ac:      	ldr	w8, [x3]
 10138b0:      	ldr	w9, [x2, #0x10]
 10138b4:      	mov	x21, x2
 10138b8:      	cmp	w8, w9
 10138bc:      	b.ne	0x1013998 <.text+0x16a8>
 10138c0:      	ldr	w8, [x3, #0x4]
 10138c4:      	ldr	w9, [x21, #0x14]
 10138c8:      	cmp	w8, w9
 10138cc:      	b.ne	0x1013998 <.text+0x16a8>
 10138d0:      	ldr	w8, [x3, #0x8]
 10138d4:      	ldr	w9, [x21, #0x18]
 10138d8:      	cmp	w8, w9
 10138dc:      	b.ne	0x1013998 <.text+0x16a8>
 10138e0:      	ldp	x0, x2, [x21]
 10138e4:      	mov	w1, wzr
 10138e8:      	mov	x22, x4
 10138ec:      	sub	x23, x5, #0x4
 10138f0:      	bl	0x101e5f0 <.text+0xc300>
 10138f4:      	cbz	x23, 0x1013a4c <.text+0x175c>
```
### Hidden `EXEC` hex decode bound
```asm
 1013914:      	ldrb	w16, [x9], #0x1
 1013918:      	lsl	x15, x12, x16
 101391c:      	cmp	w16, #0x20
 1013920:      	and	x15, x15, x13
 1013924:      	ccmp	x15, #0x0, #0x4, ls
 1013928:      	b.eq	0x1013938 <.text+0x1648>
 101392c:      	subs	x23, x23, #0x1
 1013930:      	b.ne	0x1013914 <.text+0x1624>
 1013934:      	b	0x10139bc <.text+0x16cc>
 1013938:      	sub	w15, w16, #0x30
 101393c:      	cmp	w15, #0x9
 1013940:      	b.ls	0x1013968 <.text+0x1678>
 1013944:      	sub	w15, w16, #0x61
 1013948:      	cmp	w15, #0x5
 101394c:      	b.hi	0x1013958 <.text+0x1668>
 1013950:      	sub	w15, w16, #0x57
 1013954:      	b	0x1013968 <.text+0x1678>
 1013958:      	sub	w15, w16, #0x41
 101395c:      	cmp	w15, #0x5
 1013960:      	b.hi	0x1013a4c <.text+0x175c>
 1013964:      	sub	w15, w16, #0x37
 1013968:      	tbnz	w15, #0x1f, 0x1013a4c <.text+0x175c>
 101396c:      	tbnz	w14, #0x1f, 0x1013990 <.text+0x16a0>
 1013970:      	cmp	x8, x11
 1013974:      	b.hs	0x1013a4c <.text+0x175c>
 1013978:      	orr	w14, w15, w14, lsl #4
 101397c:      	add	x15, x8, #0x1
 1013980:      	strb	w14, [x10, x8]
 1013984:      	mov	w14, #-0x1              // =-1
 1013988:      	mov	x8, x15
 101398c:      	b	0x101392c <.text+0x163c>
 1013990:      	mov	w14, w15
 1013994:      	b	0x101392c <.text+0x163c>
 1013998:      	adrp	x2, 0x1000000
 101399c:      	add	x2, x2, #0x4aa
 10139a0:      	mov	w0, w20
 10139a4:      	mov	w1, w19
 10139a8:      	ldp	x20, x19, [sp, #0x70]
 10139ac:      	ldp	x22, x21, [sp, #0x60]
 10139b0:      	ldp	x30, x23, [sp, #0x50]
 10139b4:      	add	sp, sp, #0x80
 10139b8:      	b	0x1013a58 <.text+0x1768>
 10139bc:      	tbz	w14, #0x1f, 0x1013a4c <.text+0x175c>
 10139c0:      	cbz	x8, 0x1013a4c <.text+0x175c>
 10139c4:      	ldr	x0, [x21]
```
### Hidden `EXEC` shellcode call after auth/decode
```asm
 10139c4:      	ldr	x0, [x21]
 10139c8:      	add	x1, x0, x8
 10139cc:      	bl	0x1021178 <.text+0xee88>
 10139d0:      	ldur	d0, [x21, #0x1c]
 10139d4:      	adrp	x8, 0x1000000
 10139d8:      	ldr	x9, [x21]
 10139dc:      	add	x1, sp, #0x8
 10139e0:      	mov	w0, w20
 10139e4:      	mov	w2, #0x48               // =72
 10139e8:      	stur	d0, [sp, #0x14]
 10139ec:      	ldr	d0, [x8, #0x200]
 10139f0:      	ldr	w8, [x21, #0x34]
 10139f4:      	str	w20, [sp, #0x10]
 10139f8:      	str	d0, [sp, #0x8]
 10139fc:      	ldur	q0, [x21, #0x24]
 1013a00:      	str	w8, [sp, #0x1c]
 1013a04:      	ldr	x8, [x21, #0x38]
 1013a08:      	stur	q0, [sp, #0x20]
 1013a0c:      	ldr	q0, [x21, #0x40]
 1013a10:      	str	x8, [sp, #0x30]
 1013a14:      	ldr	x8, [x21, #0x50]
 1013a18:      	stur	q0, [sp, #0x38]
 1013a1c:      	str	x8, [sp, #0x48]
 1013a20:      	blr	x9
 1013a24:      	adrp	x2, 0x1000000
```
### Binder response parser length checks before larger copies
```asm
 1013f40:      	ldr	w19, [sp, #0x88]
 1013f44:      	add	x1, sp, #0x7e0
 1013f48:      	mov	w0, w19
 1013f4c:      	mov	w2, #0x20               // =32
 1013f50:      	bl	0x101f1e0 <.text+0xcef0>
 1013f54:      	tbz	x0, #0x3f, 0x1013f6c <.text+0x1c7c>
 1013f58:      	bl	0x101561c <.text+0x332c>
 1013f5c:      	ldr	w8, [x0]
 1013f60:      	cmp	w8, #0x4
 1013f64:      	b.eq	0x1013f44 <.text+0x1c54>
 1013f68:      	b	0x10142e8 <.text+0x1ff8>
 1013f6c:      	cmp	x0, #0x20
 1013f70:      	b.ne	0x1014408 <.text+0x2118>
 1013f74:      	ldr	w8, [sp, #0x7e0]
 1013f78:      	mov	w9, #0x5743             // =22339
 1013f7c:      	movk	w9, #0x3150, lsl #16
 1013f80:      	cmp	w8, w9
 1013f84:      	b.ne	0x101445c <.text+0x216c>
 1013f88:      	ldrh	w8, [sp, #0x7e4]
 1013f8c:      	cmp	w8, #0x1
 1013f90:      	b.ne	0x101445c <.text+0x216c>
 1013f94:      	ldr	w8, [sp, #0x7e8]
 1013f98:      	cmp	w8, #0x20
 1013f9c:      	b.ne	0x101445c <.text+0x216c>
 1013fa0:      	ldrh	w2, [sp, #0x7e6]
 1013fa4:      	cmp	w2, #0x9
 1013fa8:      	b.hi	0x101445c <.text+0x216c>
 1013fac:      	lsl	w8, w22, w2
 1013fb0:      	mov	w9, #0x2ee              // =750
 1013fb4:      	tst	w8, w9
 1013fb8:      	b.eq	0x101445c <.text+0x216c>
 1013fbc:      	ldr	w8, [sp, #0xe4]
 1013fc0:      	cbz	w8, 0x1014000 <.text+0x1d10>
 1013fc4:      	cmp	w2, #0x9
 1013fc8:      	b.eq	0x1013fec <.text+0x1cfc>
 1013fcc:      	ldrh	w8, [sp, #0xe0]
 1013fd0:      	cmp	w2, w8
 1013fd4:      	b.ne	0x1013fec <.text+0x1cfc>
 1013fd8:      	ldr	w9, [sp, #0xe8]
 1013fdc:      	ldr	w8, [sp, #0xdc]
 1013fe0:      	add	w9, w8, w9
 1013fe4:      	cmp	w9, #0x3
 1013fe8:      	b.lo	0x101406c <.text+0x1d7c>
 1013fec:      	ldr	w1, [sp, #0x7ec]
 1013ff0:      	add	x0, sp, #0x80
 1013ff4:      	mov	w3, #0x1                // =1
 1013ff8:      	bl	0x1014598 <.text+0x22a8>
 1013ffc:      	b	0x1013f40 <.text+0x1c50>
 1014000:      	ldr	x8, [sp, #0xa8]
 1014004:      	add	x9, sp, #0x6ed
 1014008:      	cmp	w2, #0x3
 101400c:      	ldur	d0, [x9, #0xff]
 1014010:      	strh	w2, [sp, #0xe0]
 1014014:      	add	x9, x8, #0x1
 1014018:      	str	wzr, [sp, #0xb8]
 101401c:      	stp	x9, x8, [sp, #0xa8]
 1014020:      	ldr	w9, [sp, #0x7f4]
 1014024:      	ldr	x8, [sp, #0x7f8]
 1014028:      	stur	d0, [x21, #0x3c]
 101402c:      	str	w9, [sp, #0xc4]
 1014030:      	str	x8, [sp, #0xc8]
 1014034:      	str	wzr, [sp, #0xdc]
 1014038:      	stur	d8, [x21, #0x64]
 101403c:      	b.ne	0x1014050 <.text+0x1d60>
 1014040:      	add	x0, x23, #0x74
 1014044:      	mov	w1, wzr
 1014048:      	mov	w2, #0xa4               // =164
 101404c:      	bl	0x101e5f0 <.text+0xc300>
 1014050:      	add	x0, sp, #0x80
 1014054:      	bl	0x10146d0 <.text+0x23e0>
 1014058:      	tbnz	w0, #0x1f, 0x1014080 <.text+0x1d90>
 101405c:      	ldr	w8, [sp, #0xe8]
 1014060:      	add	w8, w8, #0x1
 1014064:      	str	w8, [sp, #0xe8]
 1014068:      	b	0x1013f40 <.text+0x1c50>
 101406c:      	add	w9, w8, #0x1
 1014070:      	ldr	w10, [sp, #0x7ec]
 1014074:      	str	w9, [sp, #0xdc]
 1014078:      	str	w10, [x26, x8, lsl #2]
 101407c:      	b	0x1013f40 <.text+0x1c50>
 1014080:      	add	x0, sp, #0x80
 1014084:      	mov	w1, #0x2                // =2
 1014088:      	bl	0x10144ec <.text+0x21fc>
 101408c:      	b	0x1013f40 <.text+0x1c50>
 1014090:      	add	x0, sp, #0x7e0
 1014094:      	mov	w1, wzr
 1014098:      	mov	w2, #0x200              // =512
 101409c:      	bl	0x101e5f0 <.text+0xc300>
 10140a0:      	ldr	q0, [sp, #0x20]
 10140a4:      	ldr	w1, [sp, #0x80]
 10140a8:      	mov	w2, #0x6201             // =25089
 10140ac:      	add	x3, sp, #0x9e0
 10140b0:      	mov	w0, #0x1d               // =29
 10140b4:      	movk	w2, #0xc030, lsl #16
 10140b8:      	str	xzr, [sp, #0x9e8]
 10140bc:      	str	xzr, [sp, #0x9e0]
 10140c0:      	stur	q0, [x20, #0x18]
 10140c4:      	str	xzr, [sp, #0x9f0]
 10140c8:      	str	x29, [sp, #0xa08]
 10140cc:      	bl	0x10174f8 <.text+0x5208>
 10140d0:      	tbnz	w0, #0x1f, 0x10142f4 <.text+0x2004>
 10140d4:      	ldr	x19, [sp, #0xa00]
 10140d8:      	cmp	x19, #0x4
 10140dc:      	b.lo	0x1014304 <.text+0x2014>
 10140e0:      	mov	w23, #0x7201            // =29185
 10140e4:      	str	x26, [sp, #0x8]
 10140e8:      	mov	x9, xzr
 10140ec:      	mov	w25, wzr
 10140f0:      	mov	w26, #0x2               // =2
 10140f4:      	mov	w8, #0x4                // =4
 10140f8:      	movk	w23, #0x8048, lsl #16
 10140fc:      	ldr	w10, [x29, x9]
 1014100:      	cmp	w10, w23
 1014104:      	b.le	0x1014138 <.text+0x1e48>
 1014108:      	mov	w11, #-0x7205           // =-29189
 101410c:      	add	w11, w10, w11
 1014110:      	cmp	w11, #0xf
 1014114:      	b.hi	0x1014228 <.text+0x1f38>
 1014118:      	lsl	w12, w22, w11
 101411c:      	mov	w13, #0x7183            // =29059
...
```
### Public server-visible driver ioctls
```asm
 1012a80:      	mov	x19, x0
 1012a84:      	add	x0, x22, #0x8
 1012a88:      	mov	w1, wzr
 1012a8c:      	mov	w2, #0x670              // =1648
 1012a90:      	and	w24, w8, #0x1
 1012a94:      	bl	0x10179d0 <.text+0x5c60>
 1012a98:      	mov	x8, #0x544d             // =21581
 1012a9c:      	mov	w9, #0x678              // =1656
 1012aa0:      	ldr	q0, [x21, #0x10]
 1012aa4:      	movk	x8, #0x3145, lsl #16
 1012aa8:      	str	w9, [sp, #0x50]
 1012aac:      	ldr	x9, [x19, #0x8]
 1012ab0:      	movk	x8, #0x1, lsl #32
 1012ab4:      	stur	q0, [sp, #0x58]
 1012ab8:      	movk	x8, #0xa, lsl #48
 1012abc:      	str	w24, [sp, #0x74]
 1012ac0:      	str	x8, [sp, #0x48]
 1012ac4:      	ldr	w8, [x21, #0x20]
 1012ac8:      	str	w8, [sp, #0x68]
 1012acc:      	cbz	x9, 0x1012b70 <.text+0xe00>
 1012ad0:      	ldr	w0, [x19, #0x4]
 1012ad4:      	tbnz	w0, #0x1f, 0x1012b70 <.text+0xe00>
 1012ad8:      	ldr	w8, [x21, #0x2c]
 1012adc:      	cmp	w8, #0x1
 1012ae0:      	csinc	w23, w8, wzr, hi
 1012ae4:      	cmp	w8, #0x64
 1012ae8:      	b.hi	0x1012b70 <.text+0xe00>
 1012aec:      	str	w23, [sp, #0x78]
 1012af0:      	cbnz	w24, 0x1012b4c <.text+0xddc>
 1012af4:      	cmp	w8, #0x8
 1012af8:      	b.hi	0x1012b70 <.text+0xe00>
 1012afc:      	mov	x21, xzr
 1012b00:      	mov	x24, xzr
 1012b04:      	add	x25, sp, #0x48
 1012b08:      	ldr	w0, [x19, #0x4]
 1012b0c:      	mov	w1, #0x4d11             // =19729
 1012b10:      	bl	0x101446c <.text+0x26fc>
 1012b14:      	tbnz	w0, #0x1f, 0x1012b70 <.text+0xe00>
 1012b18:      	ubfx	w9, w0, #4, #4
 1012b1c:      	add	x8, x25, x21
 1012b20:      	and	w10, w0, #0xf
 1012b24:      	str	w24, [x8, #0x38]
 1012b28:      	add	x24, x24, #0x1
 1012b2c:      	add	x9, x21, x9, lsl #56
 1012b30:      	cmp	x23, x24
 1012b34:      	add	x21, x21, #0x10
 1012b38:      	strb	w10, [x8, #0x3c]
 1012b3c:      	strb	w0, [x8, #0x3d]
 1012b40:      	str	x9, [x8, #0x40]
 1012b44:      	b.ne	0x1012b08 <.text+0xd98>
 1012b48:      	b	0x1012c18 <.text+0xea8>
 1012b4c:      	ldr	x9, [x21, #0x30]
 1012b50:      	mov	w1, #0x4d10             // =19728
 1012b54:      	mov	w8, #0x1                // =1
 1012b58:      	mov	x2, sp
 1012b5c:      	movk	w1, #0x4010, lsl #16
 1012b60:      	stp	w23, w8, [sp]
 1012b64:      	str	x9, [sp, #0x8]
 1012b68:      	bl	0x101446c <.text+0x26fc>
 1012b6c:      	cbz	w0, 0x1012bdc <.text+0xe6c>
 1012b70:      	mov	w8, #0x2                // =2
 1012b74:      	str	w8, [sp, #0x70]
 1012b78:      	adrp	x8, 0x1000000
 1012b7c:      	adrp	x9, 0x1000000
 1012b80:      	ldr	d0, [x8, #0x228]
 1012b84:      	stp	xzr, xzr, [sp, #0x10]
 1012b88:      	mov	w8, #0x6300             // =25344
 1012b8c:      	ldr	w0, [x19]
 1012b90:      	movk	w8, #0x4040, lsl #16
 1012b94:      	mov	x1, sp
 1012b98:      	stur	d0, [sp, #0x14]
 1012b9c:      	ldr	q0, [x9, #0x600]
 1012ba0:      	mov	w2, #0x44               // =68
 1012ba4:      	str	xzr, [sp, #0x8]
 1012ba8:      	str	wzr, [sp, #0x20]
 1012bac:      	stp	w8, w20, [sp]
 1012bb0:      	stur	q0, [sp, #0x24]
 1012bb4:      	stur	x22, [sp, #0x34]
 1012bb8:      	stur	xzr, [sp, #0x3c]
 1012bbc:      	bl	0x1011e30 <.text+0xc0>
 1012bc0:      	add	sp, sp, #0x6c0
```
