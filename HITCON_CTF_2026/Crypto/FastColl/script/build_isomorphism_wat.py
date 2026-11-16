"""Generate the auditable, bounded-search WAT baseline (standard library only)."""
from pathlib import Path
import isomorphism_solver as ref


def load(base, offset=0):
    return f'(i64.load offset={offset} {base})'


def const(value):
    return f'(i64.const {value & ref.MASK64})'


def store(address, value):
    return f'(i64.store (i32.const {address}) {value})'


def generate():
    s = ['''(module
  ;; Bounded-search baseline. No full-domain hidden-seed guarantee.
  (import "env" "xx_hash" (func $host_hash (param i32 i32 i32) (result i32)))
  (memory (export "memory") 2 1024)
  (global $calls (export "calls") (mut i32) (i32.const 0))
  (global $started (mut i32) (i32.const 0))
  (global $result_i (export "result_i") (mut i32) (i32.const -1))
  (global $result_j (export "result_j") (mut i32) (i32.const -1))
  ;; Secret 2048; accumulator 2304; baseline 2400; targets 2464;
  ;; coefficients 2528; lifting variables 2592; messages 4096,4352;
  ;; zero probe 4608; host outputs 5000,5016,5032; local output 5056.
  (func $secret (param $seed i64)
''']
    for i in range(24):
        k = ref.word(ref.kSecret, i * 8)
        s.append(store(2048 + 8 * i, f'(i64.{"add" if i % 2 == 0 else "sub"} {const(k)} (local.get $seed))'))
    s.append(')\n(func $accumulate (param $msg i32) (local $d i64) (local $k i64)')
    for i, value in enumerate(ref.INITIAL):
        s.append(store(2304 + 8 * i, const(value)))
    for stripe, key_offset in enumerate((0, 8, 16, 121)):
        for lane in range(8):
            a, b = 2304 + 8 * lane, 2304 + 8 * (lane ^ 1)
            s.extend([f'(local.set $d {load("(local.get $msg)", 64 * stripe + 8 * lane)})',
                      f'(local.set $k (i64.xor (local.get $d) {load(f"(i32.const {2048 + key_offset + 8 * lane})")}))',
                      store(b, f'(i64.add {load(f"(i32.const {b})")} (local.get $d))'),
                      store(a, f'(i64.add {load(f"(i32.const {a})")} (i64.mul (i64.and (local.get $k) (i64.const 4294967295)) (i64.shr_u (local.get $k) (i64.const 32))))')])
    s.append(''' )
  (func $fold (param $a i64) (param $b i64) (result i64)
    (local $p00 i64) (local $p01 i64) (local $p10 i64) (local $middle i64) (local $hi i64)
    (local.set $p00 (i64.mul (i64.and (local.get $a) (i64.const 4294967295)) (i64.and (local.get $b) (i64.const 4294967295))))
    (local.set $p01 (i64.mul (i64.and (local.get $a) (i64.const 4294967295)) (i64.shr_u (local.get $b) (i64.const 32))))
    (local.set $p10 (i64.mul (i64.shr_u (local.get $a) (i64.const 32)) (i64.and (local.get $b) (i64.const 4294967295))))
    (local.set $middle (i64.add (i64.add (i64.shr_u (local.get $p00) (i64.const 32)) (i64.and (local.get $p01) (i64.const 4294967295))) (i64.and (local.get $p10) (i64.const 4294967295))))
    (local.set $hi (i64.add (i64.add (i64.mul (i64.shr_u (local.get $a) (i64.const 32)) (i64.shr_u (local.get $b) (i64.const 32))) (i64.shr_u (local.get $p01) (i64.const 32))) (i64.add (i64.shr_u (local.get $p10) (i64.const 32)) (i64.shr_u (local.get $middle) (i64.const 32)))))
    (i64.xor (i64.mul (local.get $a) (local.get $b)) (local.get $hi)))
  (func $avalanche (param $v i64) (result i64)
    (local.set $v (i64.xor (local.get $v) (i64.shr_u (local.get $v) (i64.const 37))))
    (local.set $v (i64.mul (local.get $v) (i64.const 0x165667919e3779f9)))
    (i64.xor (local.get $v) (i64.shr_u (local.get $v) (i64.const 32))))
  (func $merge (param $offset i32) (param $value i64) (result i64)
''')
    for lane in range(0, 8, 2):
        a = f'(i64.xor {load(f"(i32.const {2304 + 8 * lane})")} {load("(local.get $offset)", 2048 + 8 * lane)})'
        b = f'(i64.xor {load(f"(i32.const {2304 + 8 * (lane + 1)})")} {load("(local.get $offset)", 2048 + 8 * (lane + 1))})'
        s.append(f'(local.set $value (i64.add (local.get $value) (call $fold {a} {b})))')
    s.append('''(call $avalanche (local.get $value)))
  (func $hash (export "local_hash") (param $msg i32) (param $seed i64) (param $out i32)
    (local $lo i64) (local $hi i64)
    (call $secret (local.get $seed))
    (call $accumulate (local.get $msg))
''')
    s.append(f'(local.set $lo (call $merge (i32.const 11) {const(256 * ref.XXH_PRIME64_1)}))')
    s.append(f'(local.set $hi (call $merge (i32.const 117) {const(~(256 * ref.XXH_PRIME64_2))}))')
    for i in range(16):
        s.append(f'(i64.store8 offset={i} (local.get $out) (i64.shr_u (local.get ${"hi" if i < 8 else "lo"}) (i64.const {56 - 8 * (i % 8)})))')
    s.append(''' )
  (func $cross (param $lane i32) (param $q i64) (result i64)
    (local $a i64) (local $b i64)
    (local.set $a (i64.and (i64.load offset=2048 (i32.mul (local.get $lane) (i32.const 8))) (i64.const 4294967295)))
    (local.set $b (i64.and (i64.load offset=2056 (i32.mul (local.get $lane) (i32.const 8))) (i64.const 4294967295)))
    (i64.add (i64.sub (i64.xor (local.get $a) (local.get $q)) (local.get $a)) (i64.sub (i64.xor (local.get $b) (local.get $q)) (local.get $b))))
  (func $synthesize (export "synthesize") (param $seed i64) (param $msg i32)
    (local $high i64) (local $bit i64) (local $residual i64)
    (call $secret (local.get $seed))
''')
    for i in range(32):
        s.append(f'(i64.store offset={8 * i} (local.get $msg) (i64.const 0))')
    for lane in range(8):
        k = [load(f'(i32.const {2048 + 8 * (t + lane)})') for t in range(3)]
        highs = [f'(i64.shr_u {w} (i64.const 32))' for w in k]
        s.append(f'(local.set $high (i64.sub (i64.const 1) (i64.and (i64.add {highs[0]} {highs[1]}) (i64.const 1))))')
        s.append(store(2528 + 8 * lane, f'(i64.add (i64.xor {highs[0]} (local.get $high)) {highs[1]})'))
        s.append(store(2464 + 8 * lane, load(f'(i32.const {2048 + (11 if lane % 2 == 0 else 117) + 8 * lane})')))
        s.append(store(2592 + 8 * lane, '(i64.const 0)'))
        for t in range(3):
            value = f'(i64.and {k[t]} (i64.const 4294967295))'
            if t == 0:
                value = f'(i64.or {value} (i64.shl (local.get $high) (i64.const 32)))'
            s.append(f'(i64.store offset={64 * t + 8 * lane} (local.get $msg) {value})')
    s.append('(call $accumulate (local.get $msg))')
    for lane in range(8):
        s.append(store(2400 + 8 * lane, load(f'(i32.const {2304 + 8 * lane})')))
    s.append('(local.set $bit (i64.const 0)) (loop $lift')
    for lane in range(8):
        target, baseline, coef, q = [load(f'(i32.const {base + 8 * lane})') for base in (2464, 2400, 2528, 2592)]
        cross = f'(call $cross (i32.const {lane ^ 1}) {load(f"(i32.const {2592 + 8 * (lane ^ 1)})")})'
        s.append(f'(local.set $residual (i64.sub (i64.sub (i64.sub {target} {baseline}) (i64.mul {coef} {q})) {cross}))')
        s.append(f'(if (i64.ne (i64.and (i64.shr_u (local.get $residual) (local.get $bit)) (i64.const 1)) (i64.const 0)) (then {store(2592 + 8 * lane, f"(i64.or {q} (i64.shl (i64.const 1) (local.get $bit)))")}))')
    s.append('(local.set $bit (i64.add (local.get $bit) (i64.const 1))) (br_if $lift (i64.lt_u (local.get $bit) (i64.const 32))))')
    for lane in range(8):
        for t in (0, 1):
            offset = 64 * t + 8 * lane
            s.append(f'(i64.store offset={offset} (local.get $msg) (i64.xor {load("(local.get $msg)", offset)} {load(f"(i32.const {2592 + 8 * lane})")}))')
    s.append('(call $accumulate (local.get $msg))')
    for lane in range(8):
        offset = 128 + 8 * lane
        correction = f'(i64.sub {load(f"(i32.const {2464 + 8 * (lane ^ 1)})")} {load(f"(i32.const {2304 + 8 * (lane ^ 1)})")})'
        s.append(f'(i64.store offset={offset} (local.get $msg) (i64.add {load("(local.get $msg)", offset)} {correction}))')
    s.append(''' )
  (func $equal16 (param $a i32) (param $b i32) (result i32)
    (i32.and (i64.eq (i64.load (local.get $a)) (i64.load (local.get $b)))
             (i64.eq (i64.load offset=8 (local.get $a)) (i64.load offset=8 (local.get $b)))))
  (func $submit (param $msg i32) (param $out i32)
    (drop (call $host_hash (local.get $msg) (i32.const 256) (local.get $out)))
    (global.set $calls (i32.add (global.get $calls) (i32.const 1))))
  (func $pair (param $coordinate i64) (result i32)
    (call $synthesize (local.get $coordinate) (i32.const 4096))
    (call $synthesize (i64.add (local.get $coordinate) (i64.const 1)) (i32.const 4352))
    (call $submit (i32.const 4096) (i32.const 5000))
    (call $submit (i32.const 4352) (i32.const 5016))
    ;; Distinctness follows from the preserved low32 word at offset 128.
    (if (call $equal16 (i32.const 5000) (i32.const 5016))
      (then
        (global.set $result_i (i32.sub (global.get $calls) (i32.const 2)))
        (global.set $result_j (i32.sub (global.get $calls) (i32.const 1)))
        (return (i32.const 1))))
    (i32.const 0))
  (func (export "control") (param $known_coordinate i64) (result i32)
    (if (global.get $started) (then (return (i32.const -2))))
    (global.set $started (i32.const 1))
    (call $pair (local.get $known_coordinate)))
  (func (export "search") (param $start i64) (param $count i64) (result i32)
    (local $candidate i64) (local $remaining i64)
    (if (global.get $started) (then (return (i32.const -2))))
    (global.set $started (i32.const 1))
    (if (i64.eqz (local.get $count)) (then (return (i32.const 0))))
    (local.set $candidate (local.get $start))
    (local.set $remaining (local.get $count))
    (call $submit (i32.const 4608) (i32.const 5032))
    (loop $search
      (call $hash (i32.const 4608) (local.get $candidate) (i32.const 5056))
      (if (call $equal16 (i32.const 5032) (i32.const 5056))
        (then
          (if (i32.gt_u (global.get $calls) (i32.const 999998)) (then (return (i32.const -1))))
          (if (call $pair (i64.add (local.get $candidate) (i64.extend_i32_u (global.get $calls))))
            (then (return (i32.const 1))))))
      (local.set $candidate (i64.add (local.get $candidate) (i64.const 1)))
      (local.set $remaining (i64.sub (local.get $remaining) (i64.const 1)))
      (br_if $search (i64.ne (local.get $remaining) (i64.const 0))))
    (i32.const 0))
)''')
    return '\n'.join(s) + '\n'


if __name__ == '__main__':
    Path('isomorphism_baseline.wat').write_text(generate())
