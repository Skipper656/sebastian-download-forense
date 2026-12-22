#!/usr/bin/env python3
"""Reempacota o APK preservando a estrutura e a compressao originais.

Uso: empacotar.py <apk_original> <saida.apk> <arquivo=novo_arquivo> [...]

Para cada entrada do APK original:
  - se houver substituto, grava o novo conteudo com o MESMO metodo de compressao
  - caso contrario, copia os bytes originais sem recompressao
Assim resources.arsc continua Stored (exigencia do Android 11+) e o resto
do pacote fica byte a byte igual ao original.
"""
import sys
import zipfile


def main():
    if len(sys.argv) < 3:
        raise SystemExit('uso: empacotar.py <apk_original> <saida.apk> [nome=arquivo ...]')
    origem = sys.argv[1]
    destino = sys.argv[2]
    subs = {}
    for arg in sys.argv[3:]:
        nome, caminho = arg.split('=', 1)
        subs[nome] = caminho

    usados = set()
    with zipfile.ZipFile(origem, 'r') as zin, zipfile.ZipFile(destino, 'w') as zout:
        for info in zin.infolist():
            dados = zin.read(info.filename)
            metodo = info.compress_type
            if info.filename in subs:
                with open(subs[info.filename], 'rb') as f:
                    dados = f.read()
                usados.add(info.filename)
                print('  substituido: %-28s %9d -> %9d bytes (metodo %d)'
                      % (info.filename, info.file_size, len(dados), metodo))
            novo = zipfile.ZipInfo(info.filename, date_time=info.date_time)
            novo.compress_type = metodo
            novo.external_attr = info.external_attr
            novo.internal_attr = info.internal_attr
            novo.create_system = info.create_system
            zout.writestr(novo, dados)

        for nome in subs:
            if nome not in usados:
                raise SystemExit('ERRO: %s nao existe no APK original' % nome)

    print('OK: %s' % destino)


if __name__ == '__main__':
    main()
