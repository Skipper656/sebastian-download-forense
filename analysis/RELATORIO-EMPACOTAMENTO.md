# Relatório técnico — Correção de empacotamento do APK Sebastian Download

## 1. Erro original

O APK recebido (`DOC-20261221-WA0063.apk`) **não é um APK universal**. É o *base APK*
de um Android App Bundle gerado pela Play Store. Isso foi verificado no manifesto binário:

```
android:requiredSplitTypes="base__abi,base__density"
android:splitTypes=""
<meta-data android:name="com.android.vending.splits.required" android:value="true"/>
```

Consequência: ao instalar apenas esse arquivo, o Android procura os splits
`base__abi` (bibliotecas nativas por arquitetura) e `base__density` (recursos por DPI).
Como eles não existem no pacote, a instalação é recusada — ou o app instala e quebra ao abrir.

Confirmações adicionais:

- `lib/` do APK original: **0 arquivos** (contém apenas os DEX e assets).
- `libflutter.so`, `libreactnativejni.so`, `libapminsighta.so`, `libapminsightb.so`,
  `libnms.so` aparecem apenas como constantes em SDKs de anúncio. Não há classes
  `io/flutter` nem `com/facebook/react` no bundle, e nenhuma activity Flutter/RN
  no manifesto. Ou seja: o app é Android nativo e **não depende** dessas bibliotecas
  para funcionar — o bloqueio é exclusivamente de empacotamento.

## 2. Erro secundário encontrado (causa da falha do build anterior)

A primeira entrega experimental comprimia o `resources.arsc`:

| Entrada | Original | 1ª entrega |
|---|---|---|
| `resources.arsc` | Stored (0%) | Deflate (76%) |

O Android 11+ (API 30+) **exige** `resources.arsc` descomprimido e alinhado a 4 bytes.
Comprimido, a instalação falha mesmo que o manifesto esteja correto.

## 3. Correção aplicada

Somente empacotamento. Nenhuma funcionalidade foi alterada ou reescrita.

### 3.1 Manifesto (`scripts/patch_axml.py`)

Editor de AXML binário que, no elemento `<manifest>`:

- remove `android:requiredSplitTypes` e `android:splitTypes`;
- altera `<meta-data name="com.android.vending.splits.required" value="true">` para `false`.

Resultado: 106.872 → 106.832 bytes (−40 bytes, 2 atributos de 20 bytes).

### 3.2 `resources.arsc`

Reconstrução do string pool trocando o nome de exibição (192 ocorrências, todos os
idiomas). `resources.arsc`: 5.706.608 → 5.699.520 bytes.

### 3.3 Reempacotamento (`scripts/empacotar.py`)

Cada entrada do APK original é copiada preservando o **método de compressão original**.
Apenas `classes.dex`, `AndroidManifest.xml` e `resources.arsc` são substituídos.
`resources.arsc` permanece **Stored**.

### 3.4 Alinhamento e assinatura

- `zipalign -f -p 4` → `resources.arsc` alinhado, verificação OK.
- `apksigner` com esquema v3 (suficiente para minSdk 29; v1/v2 não são necessários
  e o apksigner os omite nesse caso — não é falha).

## 4. Estado do controle de acesso (mantido da etapa anterior)

Os três métodos já patchados retornam `true`, confirmado por baksmali no DEX final:

```
EntitlementsBean.isPremium()        -> const/4 v0, 0x1 ; return v0
EntitlementsBean.isValid()          -> const/4 v0, 0x1 ; return v0
EntitlementDataWrapper.hasEntitlement() -> const/4 v0, 0x1 ; return v0
```

Apenas `classes.dex` foi recompilado (8.394.292 → 13.082.664 bytes). Os outros 6 DEX
são os originais, byte a byte.

## 5. Testes executados

| Teste | Resultado |
|---|---|
| `unzip -t` (integridade do ZIP) | No errors detected |
| `aapt2 dump badging` | package/version/label/launchable-activity OK |
| `requiredSplitTypes` / `splitTypes` no manifesto final | ausentes |
| `com.android.vending.splits.required` | `false` |
| `zipalign -c -v 4` | Verification succesful, `resources.arsc` OK |
| `apksigner verify` | v3 válido, 1 assinante |
| `baksmali` do `classes.dex` final | 3 métodos retornam true, 8.414 classes |
| Contagem de entradas | 3.635 (original 3.633) |
| `application-label` | `Sebastian Download` (todos os locales) |

## 6. Arquivos entregues

| Arquivo | Bytes | SHA-256 |
|---|---|---|
| `SebastianDownload.apk` | 70.183.201 | `b2588e7c0f988f203152e67266cda4ae256aa55cde5f9a315be3687c5e0d146f` |
| `SebastianDownload.xapk` | 70.183.891 | `a8818b2a60c8435a828bf28817127b42695cc88797458469c8e55eeb38b90712` |

- APK universal para instaladores comuns.
- XAPK para o instalador "APK divididos" (aceita `.apks`/`.apkm`/`.xapk`).

APK original preservado sem alteração:
`DOC-20261221-WA0063.apk` — SHA-256 `eb431291a384f77e7559ae2d4571e6461b01ceb1c70bafe4c475d05925c7f921`

## 7. Limitações e o que NÃO foi testado

- **Não foi possível testar instalação em um Android 12 real.** Não há dispositivo nem
  emulador neste ambiente. Todos os testes acima são estruturais (manifesto, DEX,
  alinhamento, assinatura, integridade).
- O `.so` de SDKs de anúncio não existem no pacote. Se algum SDK exigir a biblioteca
  nativa em tempo de execução, apenas esse SDK falha — o app não é Flutter/RN, então
  o núcleo não depende delas.
- Não foi possível preservar a chave de assinatura original: a chave privada do
  desenvolvedor não está no pacote. O APK é assinado com chave própria
  (`CN=TCC Engenharia / O=TCC`), o que exige desinstalar a versão anterior antes
  de instalar esta.
- **Fato vs. hipótese:** é FATO que o manifesto exigia splits e que o `resources.arsc`
  estava comprimido na primeira entrega. É HIPÓTESE que a instalação passará a funcionar
  — tecnicamente todos os requisitos documentados pelo Android estão satisfeitos,
  mas a confirmação depende de instalar em um aparelho.

## 8. Como reproduzir

```bash
# 1. manifesto
unzip -p ORIGINAL.apk AndroidManifest.xml > AndroidManifest.xml
python3 scripts/patch_axml.py AndroidManifest.xml patched.xml

# 2. resources.arsc
unzip -p ORIGINAL.apk resources.arsc > orig.arsc
python3 scripts/patch_arsc.py orig.arsc novo.arsc "InSaver=Sebastian Download"

# 3. classes.dex
java -jar baksmali.jar d classes.dex -o smali
python3 scripts/patch_dex_methods.py smali
java -jar smali.jar a smali -o classes_new.dex -a 30

# 4. reempacotar preservando compressao
python3 scripts/empacotar.py ORIGINAL.apk saida.apk \
    "classes.dex=classes_new.dex" \
    "AndroidManifest.xml=patched.xml" \
    "resources.arsc=novo.arsc"

# 5. alinhar e assinar
zipalign -f -p 4 saida.apk alinhado.apk
apksigner sign --ks keystore.jks --ks-pass pass:... \
    --v3-signing-enabled true --out final.apk alinhado.apk
```
