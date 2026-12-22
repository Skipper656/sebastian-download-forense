#!/usr/bin/env python3
"""Editor de AndroidManifest.xml binario (AXML).

Remove atributos de split do elemento <manifest> e desativa o meta-data
com.android.vending.splits.required, tornando o base APK instalavel sozinho.
Nao toca em mais nada do manifesto.
"""
import struct
import sys

REMOVER = ("requiredSplitTypes", "splitTypes")
META_REQUIRED = "com.android.vending.splits.required"


def rd8(d, p):
    v = d[p]
    p += 1
    if v & 0x80:
        v = ((v & 0x7F) << 8) | d[p]
        p += 1
    return v, p


def rd16(d, p):
    v = struct.unpack_from('<H', d, p)[0]
    p += 2
    if v & 0x8000:
        v = ((v & 0x7FFF) << 16) | struct.unpack_from('<H', d, p)[0]
        p += 2
    return v, p


def ler_strings(d, off):
    typ, hs, cs = struct.unpack_from('<HHI', d, off)
    if typ != 0x0001:
        return [], off
    sc, stc, fl, ss, ts = struct.unpack_from('<IIIII', d, off + 8)
    utf8 = bool(fl & 0x100)
    base = off + ss
    res = []
    p = off + hs
    for _ in range(sc):
        o = struct.unpack_from('<I', d, p)[0]
        p += 4
        q = base + o
        if utf8:
            _, q = rd8(d, q)
            n, q = rd8(d, q)
            res.append(d[q:q + n].decode('utf-8', 'replace'))
        else:
            n, q = rd16(d, q)
            res.append(d[q:q + 2 * n].decode('utf-16-le', 'replace'))
    return res, off + cs


def patch(data):
    d = bytearray(data)
    typ, hs, size = struct.unpack_from('<HHI', d, 0)
    if typ != 0x0003:
        raise SystemExit('nao e AXML: type=0x%04x' % typ)

    off = hs
    strings = []
    if struct.unpack_from('<H', d, off)[0] == 0x0001:
        strings, off = ler_strings(d, off)
    if off + 8 <= len(d) and struct.unpack_from('<H', d, off)[0] == 0x0180:
        _, h2, s2 = struct.unpack_from('<HHI', d, off)
        off += s2

    pos = off
    out = bytearray(d[:off])
    relatos = []

    while pos + 8 <= len(d):
        ntyp, nhs, nsz = struct.unpack_from('<HHI', d, pos)
        if nsz < 8 or pos + nsz > len(d):
            break
        chunk = bytearray(d[pos:pos + nsz])

        if ntyp == 0x0102:  # START_ELEMENT
            name_i = struct.unpack_from('<I', chunk, 20)[0]
            nome = strings[name_i] if name_i < len(strings) else ''
            astart, asize = struct.unpack_from('<HH', chunk, 24)
            acount = struct.unpack_from('<H', chunk, 28)[0]
            apos = 16 + astart

            # 1) remover atributos de split do <manifest>
            if nome == 'manifest':
                keep = []
                removidos = []
                for i in range(acount):
                    a = apos + i * asize
                    an = struct.unpack_from('<I', chunk, a + 4)[0]
                    aname = strings[an] if an < len(strings) else ''
                    if aname in REMOVER:
                        removidos.append(aname)
                        continue
                    keep.append(bytes(chunk[a:a + asize]))
                if removidos:
                    novo = chunk[:apos] + b''.join(keep)
                    struct.pack_into('<I', novo, 4, len(novo))
                    struct.pack_into('<H', novo, 28, acount - len(removidos))
                    chunk = novo
                    relatos.append('removidos de <manifest>: ' + ', '.join(removidos))

            # 2) meta-data com.android.vending.splits.required -> valor false
            if nome == 'meta-data':
                chave = None
                idx_valor = None
                for i in range(acount):
                    a = apos + i * asize
                    an = struct.unpack_from('<I', chunk, a + 4)[0]
                    aname = strings[an] if an < len(strings) else ''
                    if aname == 'name':
                        rv = struct.unpack_from('<i', chunk, a + 8)[0]
                        if 0 <= rv < len(strings):
                            chave = strings[rv]
                    elif aname == 'value':
                        idx_valor = a
                if chave == META_REQUIRED and idx_valor is not None:
                    tv = idx_valor + 12
                    size_tv, res0, dtype = struct.unpack_from('<HBB', chunk, tv)
                    dado = struct.unpack_from('<i', chunk, tv + 4)[0]
                    if dtype == 0x12 and dado != 0:
                        struct.pack_into('<i', chunk, tv + 4, 0)
                        relatos.append('%s: true -> false' % META_REQUIRED)
                    elif dtype == 0x03:
                        struct.pack_into('<i', chunk, tv + 4, 0)
                        relatos.append('%s: valor string -> 0' % META_REQUIRED)

        out += chunk
        pos += nsz

    struct.pack_into('<I', out, 4, len(out))
    return bytes(out), relatos


def main():
    if len(sys.argv) < 3:
        raise SystemExit('uso: patch_axml.py <entrada.xml> <saida.xml>')
    src, dst = sys.argv[1], sys.argv[2]
    original = open(src, 'rb').read()
    novo, relatos = patch(original)
    open(dst, 'wb').write(novo)
    print('entrada: %d bytes' % len(original))
    print('saida:   %d bytes' % len(novo))
    for r in relatos:
        print('  - ' + r)
    if not relatos:
        print('  AVISO: nada foi alterado')


if __name__ == '__main__':
    main()
