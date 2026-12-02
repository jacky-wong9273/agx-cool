// Init-gate reference for export_js.py; never exported. This is the weight
// loader of the posted cash24 s011 file (sha256 c25b7c72..., export_runtime.js
// at 1bfb3de), which official rsi-poker-4.1 admission rejected with init_failed
// at run 0, seed 0, step 0. Code unchanged; its comment lines are dropped.
// export_js runs it on a blob the size of that file's and requires a
// candidate's load to take at most INIT_RATIO_MAX of its CPU on the same
// machine.
const CN_F32 = typeof Float32Array === 'function' ? Float32Array : Array;
const CN_POW2 = (function () {
  const t = new Array(401);
  t[200] = 1;
  for (let e = 1; e <= 200; e++) { t[200 + e] = t[199 + e] * 2; t[200 - e] = t[201 - e] / 2; }
  return t;
})();

function cnPow2_(e) { return CN_POW2[200 + e]; }
const CN_B64P = (function () {
  const t = typeof Uint16Array === 'function' ? new Uint16Array(16384) : new Array(16384);
  for (let i = 0; i < 16384; i++) t[i] = 65535;
  const s = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
  for (let i = 0; i < 64; i++) {
    const ca = s.charCodeAt(i);
    for (let j = 0; j < 64; j++) t[(ca << 7) | s.charCodeAt(j)] = (i << 6) | j;
  }
  return t;
})();
function cnBytes_(text) {
  const n = text.length;
  let pad = 0;
  if (n > 0 && text.charCodeAt(n - 1) === 61) pad = n > 1 && text.charCodeAt(n - 2) === 61 ? 2 : 1;
  const size = ((n - pad) * 3) >> 2;
  const out = typeof Uint8Array === 'function' ? new Uint8Array(size) : new Array(size).fill(0);
  const stop = pad ? n - 4 : n;
  let o = 0;
  for (let i = 0; i < stop; i += 4) {
    const c0 = text.charCodeAt(i), c1 = text.charCodeAt(i + 1), c2 = text.charCodeAt(i + 2), c3 = text.charCodeAt(i + 3);
    const ab = c0 < 128 && c1 < 128 ? CN_B64P[(c0 << 7) | c1] : 65535;
    const cd = c2 < 128 && c3 < 128 ? CN_B64P[(c2 << 7) | c3] : 65535;
    if ((ab | cd) > 4095) throw new Error('blob');
    out[o++] = ab >>> 4;
    out[o++] = ((ab & 15) << 4) | (cd >>> 8);
    out[o++] = cd & 255;
  }
  if (pad === 1) {
    const c0 = text.charCodeAt(stop), c1 = text.charCodeAt(stop + 1), c2 = text.charCodeAt(stop + 2);
    const ab = c0 < 128 && c1 < 128 ? CN_B64P[(c0 << 7) | c1] : 65535;
    const c = c2 < 128 ? CN_B64P[(c2 << 7) | 65] : 65535;
    if (ab > 4095 || c > 4095) throw new Error('blob');
    out[o++] = ab >>> 4;
    out[o++] = ((ab & 15) << 4) | (c >>> 8);
  } else if (pad === 2) {
    const c0 = text.charCodeAt(stop), c1 = text.charCodeAt(stop + 1);
    const ab = c0 < 128 && c1 < 128 ? CN_B64P[(c0 << 7) | c1] : 65535;
    if (ab > 4095) throw new Error('blob');
    out[o++] = ab >>> 4;
  }
  return out;
}
function cnReadF32_(b, o) {
  const bits = (b[o] | (b[o + 1] << 8) | (b[o + 2] << 16) | (b[o + 3] << 24)) >>> 0;
  const sign = bits >>> 31 ? -1 : 1, e = (bits >>> 23) & 255, m = bits & 0x7fffff;
  if (e === 255) return m ? NaN : sign * Infinity;
  if (e === 0) return sign * m * cnPow2_(-149);
  return sign * (m + 8388608) * cnPow2_(e - 150);
}
function cnReadF16_(b, o) {
  const h = b[o] | (b[o + 1] << 8);
  const sign = h & 0x8000 ? -1 : 1, e = (h >> 10) & 31, m = h & 1023;
  if (e === 31) return m ? NaN : sign * Infinity;
  if (e === 0) return sign * m * cnPow2_(-24);
  return sign * (m + 1024) * cnPow2_(e - 25);
}
function cnLoad_() {
  const bytes = cnBytes_(CASHNN_BLOB), out = {};
  for (const t of CASHNN_META.tensors) {
    const name = t[0], kind = t[1], shape = t[2], off = t[3];
    let n = 1;
    for (const d of shape) n *= d;
    let arr;
    if (kind === 'u8') {
      arr = new Array(n);
      for (let i = 0; i < n; i++) arr[i] = bytes[off + i];
    } else if (kind === 'f32') {
      arr = new CN_F32(n);
      for (let i = 0; i < n; i++) arr[i] = cnReadF32_(bytes, off + 4 * i);
    } else if (kind === 'f16') {
      arr = new CN_F32(n);
      for (let i = 0; i < n; i++) arr[i] = cnReadF16_(bytes, off + 2 * i);
    } else if (kind === 'i8') {
      arr = new CN_F32(n);
      const rows = shape[0], cols = n / rows, scales = t[4], lut = new CN_F32(256);
      for (let r = 0; r < rows; r++) {
        const s = cnReadF32_(bytes, scales + 4 * r);
        for (let q = 0; q < 256; q++) lut[q] = Math.fround((q < 128 ? q : q - 256) * s);
        const base = off + r * cols, dst = r * cols;
        for (let c = 0; c < cols; c++) arr[dst + c] = lut[bytes[base + c]];
      }
    } else throw new Error('tensor kind ' + kind);
    out[name] = arr;
  }
  return out;
}
let CN_W = null, CN_ERR = null;
try { CN_W = cnLoad_(); } catch (e) { CN_W = null; CN_ERR = String((e && e.message) || e); }
