#!/usr/bin/env python3
"""Build a clean, chunk-free 320x176 RGBA PNG for the PS3 XMB ICON0.PNG.

PS3 VSH hangs on XMB launch if ICON0.PNG contains certain ImageMagick chunks
such as cHRM/bKGD/tIME. Writing strictly IHDR + IDAT + IEND avoids VSH stalls.
"""
import struct
import sys
import zlib

PNG_SIG = b"\x89PNG\r\n\x1a\n"


def _paeth(a, b, c):
    p = a + b - c
    pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
    if pa <= pb and pa <= pc:
        return a
    return b if pb <= pc else c


def _read_rgba_png(path):
    raw = open(path, "rb").read()
    if raw[:8] != PNG_SIG:
        raise ValueError(path + " is not a PNG")
    pos, w, h, idat = 8, 0, 0, bytearray()
    while pos < len(raw):
        length, ctype = struct.unpack(">I4s", raw[pos:pos + 8])
        payload = raw[pos + 8:pos + 8 + length]
        pos += 12 + length
        if ctype == b"IHDR":
            w, h, bd, ct, comp, flt, inter = struct.unpack(">IIBBBBB", payload)
            if (bd, ct, comp, flt, inter) != (8, 6, 0, 0, 0):
                raise ValueError(f"Unsupported PNG format {(bd, ct, comp, flt, inter)}")
        elif ctype == b"IDAT":
            idat.extend(payload)
        elif ctype == b"IEND":
            break
    data = zlib.decompress(bytes(idat))
    stride = w * 4
    rows = []
    prev = bytearray(stride)
    idx = 0
    for _ in range(h):
        ftype = data[idx]
        idx += 1
        scan = bytearray(data[idx:idx + stride])
        idx += stride
        out = bytearray(stride)
        for x in range(stride):
            a = out[x - 4] if x >= 4 else 0
            b = prev[x]
            c = prev[x - 4] if x >= 4 else 0
            v = scan[x]
            if ftype == 1:
                v = (v + a) & 0xFF
            elif ftype == 2:
                v = (v + b) & 0xFF
            elif ftype == 3:
                v = (v + ((a + b) >> 1)) & 0xFF
            elif ftype == 4:
                v = (v + _paeth(a, b, c)) & 0xFF
            elif ftype != 0:
                raise ValueError(f"Unsupported scanline filter {ftype}")
            out[x] = v
        rows.append(bytes(out))
        prev = out
    return w, h, rows


def _chunk(ctype, payload):
    crc = zlib.crc32(ctype + payload) & 0xFFFFFFFF
    return struct.pack(">I", len(payload)) + ctype + payload + struct.pack(">I", crc)


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: make-xmb-icon.py SRC_PNG DST_PNG")
    src_path, dst_path = sys.argv[1], sys.argv[2]
    sw, sh, srows = _read_rgba_png(src_path)
    tw, th = 320, 176
    if sw > tw or sh > th:
        raise ValueError(f"Source icon {sw}x{sh} exceeds {tw}x{th}")
    x0 = ((tw - sw) // 2) * 4
    y0 = (th - sh) // 2
    blank = bytes(tw * 4)
    raw_scanlines = bytearray()
    for y in range(th):
        raw_scanlines.append(0)
        if y0 <= y < y0 + sh:
            row = bytearray(blank)
            row[x0:x0 + sw * 4] = srows[y - y0]
            raw_scanlines.extend(row)
        else:
            raw_scanlines.extend(blank)
    ihdr = struct.pack(">IIBBBBB", tw, th, 8, 6, 0, 0, 0)
    idat = zlib.compress(bytes(raw_scanlines), 9)
    out = PNG_SIG + _chunk(b"IHDR", ihdr) + _chunk(b"IDAT", idat) + _chunk(b"IEND", b"")
    open(dst_path, "wb").write(out)

    # Verify strict chunk layout before returning.
    pos, found = 8, []
    while pos < len(out):
        n, t = struct.unpack(">I4s", out[pos:pos + 8])
        found.append(t.decode("ascii"))
        pos += 12 + n
    assert found == ["IHDR", "IDAT", "IEND"], found


if __name__ == "__main__":
    main()
