#!/usr/bin/env python3
"""Patch de strings no resources.arsc sem recompilar recursos.

Reescreve o string pool global (UTF-8 ou UTF-16) permitindo trocar
strings por outras de tamanho DIFERENTE, ajustando offsets e tamanhos.
Uso: patch_arsc.py <arsc_in> <arsc_out> "antigo=novo" ["antigo2=novo2" ...]
"""
import struct
import sys


def enc_len8(v):
    if v > 0x7F:
        return bytes([0x80 | ((v >> 8) & 0x7F), v & 0xFF])
    return bytes([v])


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


def patch(path_in, path_out, replacements):
    data = bytearray(open(path_in, 'rb').read())

    ttype, thsize, tsize, pkgcount = struct.unpack_from('<HHII', data, 0)
    if ttype != 0x0002:
        raise SystemExit('nao e um resources.arsc (type=0x%04x)' % ttype)
    print('tabela: header=%d size=%d packages=%d' % (thsize, tsize, pkgcount))

    off = thsize
    stype, shsize, ssize = struct.unpack_from('<HHI', data, off)
    if stype != 0x0001:
        raise SystemExit('string pool global nao encontrado em %d (type=0x%04x)' % (off, stype))

    strcount, stylecount, flags, strstart, stylestart = struct.unpack_from('<IIIII', data, off + 8)
    utf8 = bool(flags & 0x100)
    print('pool: strings=%d styles=%d utf8=%s size=%d' % (strcount, stylecount, utf8, ssize))

    offsets = list(struct.unpack_from('<%dI' % strcount, data, off + shsize))
    pool_start = off + strstart

    strings = []
    for o in offsets:
        p = pool_start + o
        if utf8:
            _u16, p = dec_len8(data, p)
            n, p = dec_len8(data, p)
            strings.append(bytes(data[p:p + n]))
        else:
            n, p = dec_len16(data, p)
            strings.append(bytes(data[p:p + n * 2]))

    total = 0
    for i, s in enumerate(strings):
        t = s.decode('utf-8', 'replace') if utf8 else s.decode('utf-16-le', 'replace')
        if t in replacements:
            novo = replacements[t]
            strings[i] = novo.encode('utf-8') if utf8 else novo.encode('utf-16-le')
            total += 1
            print('  [%d] %r -> %r' % (i, t, novo))
            continue
        # substituicao por substring (apenas se a string contiver o termo)
        novo = t
        for a, b in replacements.items():
            if len(a) >= 4 and a in novo:
                novo = novo.replace(a, b)
        if novo != t:
            strings[i] = novo.encode('utf-8') if utf8 else novo.encode('utf-16-le')
            total += 1
            print('  [%d] %r -> %r' % (i, t[:70], novo[:70]))

    if total == 0:
        print('NENHUMA string substituida')
        return 0

    # rebuild do pool
    newdata = bytearray()
    newoffsets = []
    for s in strings:
        newoffsets.append(len(newdata))
        if utf8:
            u16len = len(s.decode('utf-8', 'replace'))
            newdata += enc_len8(u16len)
            newdata += enc_len8(len(s))
            newdata += s
            newdata += b'\x00'
        else:
            newdata += struct.pack('<H', len(s) // 2)
            newdata += s
            newdata += b'\x00\x00'
    while len(newdata) % 4:
        newdata += b'\x00'

    new_shsize = 28
    new_strstart = new_shsize + 4 * strcount
    new_size = new_strstart + len(newdata)

    chunk = bytearray()
    chunk += struct.pack('<HHI', 0x0001, new_shsize, new_size)
    chunk += struct.pack('<IIIII', strcount, 0, flags, new_strstart, 0)
    for o in newoffsets:
        chunk += struct.pack('<I', o)
    chunk += newdata

    new_data = bytearray()
    new_data += data[:off]
    new_data += chunk
    new_data += data[off + ssize:]

    struct.pack_into('<I', new_data, 4, len(new_data))

    open(path_out, 'wb').write(new_data)
    print('OK: %d substituicoes, %d -> %d bytes' % (total, len(data), len(new_data)))
    return total


if __name__ == '__main__':
    if len(sys.argv) < 4:
        raise SystemExit(__doc__)
    reps = {}
    for arg in sys.argv[3:]:
        a, b = arg.split('=', 1)
        reps[a] = b
    patch(sys.argv[1], sys.argv[2], reps)
