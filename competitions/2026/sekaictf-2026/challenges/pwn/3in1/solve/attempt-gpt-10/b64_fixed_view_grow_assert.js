// Extends the attempt-gpt-08 setFromBase64() VERIFY bug:
// a fixed-length view on a growable ArrayBuffer/SAB remains length 42, but
// growing the backing buffer to 45 inside an options getter lets the decoder
// write/count 45 bytes and then hit the same `written <= byte_length` VERIFY.
let s = "l5uHAHg9s7fy4g0nlcJE1+dml/jud\nGN2\n4XyKAUMJ\t/MOOtxOlz8jlHd8CK";
let ab = new ArrayBuffer(42, { maxByteLength: 100 });
let u = new Uint8Array(ab, 0, 42); // fixed-length view
let opts = { get alphabet() { ab.resize(45); return "base64"; } };
u.setFromBase64(s, opts);
