#!/usr/bin/env python3
"""Patch de metodos booleanos em smali: forca retorno true.

Uso: patch_smali.py <arquivo.smali> <metodo> [<metodo2> ...]
Ex:  patch_smali.py EntitlementsBean.smali isPremium isValid
"""
import re
import sys


def patch_method(src, metodo):
    pat = re.compile(
        r'\.method public final ' + re.escape(metodo) + r'\(\)Z.*?\.end method',
        re.S,
    )
    novo = (
        '.method public final ' + metodo + '()Z\n'
        '    .locals 1\n\n'
        '    # --- MODIFICACAO EXPERIMENTAL (pesquisa academica) ---\n'
        '    # Original: implementacao removida, retorno forcado para true\n'
        '    const/4 v0, 0x1\n'
        '    return v0\n'
        '.end method'
    )
    out, n = pat.subn(lambda m: novo, src)
    if n != 1:
        print('ERRO: %s -> %d substituicoes (esperado 1)' % (metodo, n))
        sys.exit(1)
    print('%s(): patch aplicado' % metodo)
    return out


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    path = sys.argv[1]
    metodos = sys.argv[2:]

    src = open(path, encoding='utf-8').read()

    # guarda: contagem de .method deve continuar igual
    antes = src.count('.method ')
    for m in metodos:
        src = patch_method(src, m)
    depois = src.count('.method ')
    if antes != depois:
        print('ERRO: numero de metodos mudou (%d -> %d)' % (antes, depois))
        sys.exit(1)

    open(path, 'w', encoding='utf-8').write(src)
    print('OK: %s patchado (%d metodos, total %d)' % (path, len(metodos), depois))


if __name__ == '__main__':
    main()
