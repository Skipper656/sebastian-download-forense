#!/usr/bin/env python3
"""Lista strings do pool global do resources.arsc que casam com um filtro."""
import struct
import sys


def dec_len8(data, p):
    v = data[p]
    p += 1
    if v & 0x80:
        v = ((v & 0x7F) << 8) | data[p]
        p += 1
    return v, p


def dec_len16(data, p):
    v = struct.unpack_from('<H', data, p)[0]
    p += 2
    if v & 0x8000:
        v = ((v & 0x7FFF) << 16) | struct.unpack_from('<H', data, p)[0]
        p += 2
    return v, p


def main(path, needles):
    data = bytearray(open(path, 'rb').read())
    _t, thsize, _s, _p = struct.unpack_from('<HHII', data, 0)
    off = thsize
    _st, shsize, _ss = struct.unpack_from('<HHI', data, off)
    strcount, _sc, flags, strstart, _sl = struct.unpack_from('<IIIII', data, off + 8)
    utf8 = bool(flags & 0x100)
    offsets = struct.unpack_from('<%dI' % strcount, data, off + shsize)
    ps = off + strstart

    for i, o in enumerate(offsets):
        p = ps + o
        if utf8:
            _u, p = dec_len8(data, p)
            n, p = dec_len8(data, p)
            s = data[p:p + n].decode('utf-8', 'replace')
        else:
            n, p = dec_len16(data, p)
            s = data[p:p + n * 2].decode('utf-16-le', 'replace')
        low = s.lower()
        if any(nd.lower() in low for nd in needles):
            print(i, repr(s))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
