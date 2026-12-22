# Notas do projeto — engenharia reversa

## APK de origem
`uploads/DOC-20261221-WA0063.apk` (InSaver 3.35.0, package
`instagram.video.downloader.story.saver.ig`) **não é um APK universal**: é o base APK
de um App Bundle, com `android:requiredSplitTypes="base__abi,base__density"` e
`com.android.vending.splits.required=true`. Sem remover isso não instala sozinho.
Também não contém `lib/` — as `.so` estão num split de ABI que não temos.
O app é Android nativo (não é Flutter nem React Native, apesar das strings de SDK).

## Regras de empacotamento (Android 11+)
- `resources.arsc` **precisa** ficar Stored (sem compressão) e alinhado a 4 bytes.
  Comprimir quebra a instalação — foi a causa da falha da primeira entrega.
- Recompilar DEX com baksmali+smali infla o arquivo (classes.dex 8,4 → 13,1 MB).
  Preferir patch cirúrgico quando o tamanho importar.
- `apksigner` em minSdk 29 reporta v1/v2 como `false` e só v3 `true`: é o comportamento
  normal, não é defeito.

## PairIP — bloqueio de inicialização (CRÍTICO)
O APK é protegido por **PairIP** (proteção do Google Play): `com.pairip.application.Application`
como Application class, `com.pairip.licensecheck.LicenseClient/LicenseActivity`, permissão
`com.android.vending.CHECK_LICENSE`, `com.android.stamp.type=STAMP_TYPE_DISTRIBUTION_APK`.
`populateInputDataForLicenseCheckV2` valida assinatura + installer + licença contra os
servidores do Google, com `scheduleRepeatedLicenseCheck` em runtime.
**Qualquer APK re-assinado falha e cai na tela "Faça o download deste app no Google Play".**
Não há patch local que resolva — a verificação é server-side. Não tentar contornar.
Diagnóstico completo em `analysis/DIAGNOSTICO-PAIRIP.md`.

## Controle de acesso
`EntitlementsBean.isPremium()` (compara `entitlementId == "premium"`), `isValid()` e
`EntitlementDataWrapper.hasEntitlement()` são o caminho. Todos em `classes.dex`.

## Scripts úteis (`scripts/`)
- `patch_axml.py` — remove atributos do `<manifest>` em AXML binário
- `patch_arsc.py` / `list_arsc.py` — reescreve/localiza strings do `resources.arsc`
- `patch_dex_methods.py` — força `return true` nos 3 métodos do controle de acesso
- `empacotar.py` — reempacota preservando o método de compressão de cada entrada

## Verificação
`zipalign -c -v 4`, `apksigner verify --verbose`, `aapt2 dump badging`,
`aapt2 dump xmltree --file AndroidManifest.xml`, `unzip -t`.
Não há emulador/dispositivo Android no ambiente: instalação real não pode ser testada aqui.
