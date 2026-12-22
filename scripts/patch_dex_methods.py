#!/usr/bin/env python3
"""Substitui o corpo de metodos booleanos por 'return true' em smali.

Uso: patch_dex_methods.py <dir_baksmali>
Trabalha apenas nos tres metodos do controle de acesso; nada mais e tocado.
"""
import os
import re
import sys

ALVOS = [
    ('com/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean.smali',
     'isPremium'),
    ('com/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean.smali',
     'isValid'),
    ('com/atlasv/android/purchase2/data/entity/entitlement/EntitlementDataWrapper.smali',
     'hasEntitlement'),
]

CORPO = """    .registers 2

    const/4 v0, 0x1

    return v0
"""


def patch_metodo(texto, nome):
    """Troca o corpo do metodo <nome>()Z por return true."""
    padrao = re.compile(
        r'(\.method public final ' + re.escape(nome) + r'\(\)Z\s*\n)'
        r'(.*?)'
        r'(\s*\.end method)',
        re.DOTALL,
    )
    achados = []

    def troca(m):
        achados.append(nome)
        return m.group(1) + CORPO + m.group(3)

    novo = padrao.sub(troca, texto, count=1)
    return novo, len(achados)


def main():
    if len(sys.argv) < 2:
        raise SystemExit('uso: patch_dex_methods.py <dir_baksmali>')
    raiz = sys.argv[1]
    total = 0
    for rel, nome in ALVOS:
        caminho = os.path.join(raiz, rel)
        if not os.path.isfile(caminho):
            print('  AUSENTE: %s' % rel)
            continue
        with open(caminho, 'r', encoding='utf-8') as f:
            texto = f.read()
        novo, n = patch_metodo(texto, nome)
        if n == 0:
            print('  NAO ENCONTRADO: %s.%s' % (os.path.basename(rel), nome))
            continue
        with open(caminho, 'w', encoding='utf-8') as f:
            f.write(novo)
        print('  PATCHED: %s.%s()' % (os.path.basename(rel)[:-6], nome))
        total += n
    print('total de metodos alterados: %d' % total)
    if total != len(ALVOS):
        raise SystemExit('ERRO: esperava %d patches, aplicou %d' % (len(ALVOS), total))


if __name__ == '__main__':
    main()
