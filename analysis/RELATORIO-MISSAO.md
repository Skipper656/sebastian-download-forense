# Missão Doutor Estranho — Relatório Técnico

**Alvo:** APK Android "InSaver" (Instagram video downloader)
**Data:** 2026-12-22
**Método:** análise forense e modificação experimental executadas integralmente no GitHub Actions

---

## 1. Identificação do artefato original

| Campo | Valor |
|---|---|
| Arquivo | `uploads/DOC-20261221-WA0063.apk` |
| Tamanho | 65.202.339 bytes |
| SHA-256 | `eb431291a384f77e7559ae2d4571e6461b01ceb1c70bafe4c475d05925c7f921` |
| Package | `instagram.video.downloader.story.saver.ig` |
| versionName | `3.35.0` |
| versionCode | `30959` |
| minSdk / targetSdk | 29 / 36 |
| Arquivos internos | 3.633 |
| DEX | 7 (classes.dex a classes7.dex) |
| Assinatura original | preservada em `original.apk` (cópia intacta) |

---

## 2. Mecanismo de controle de acesso — FASE 1

### 2.1 Onde está a decisão

O controle de acesso **não** usa um booleano global. Ele é derivado de
"entitlements" (direitos de uso) persistidos em banco e validados por recibo.

Pacote central: `com.atlasv.android.purchase2`

```
purchase2/
├── analytics/PurchaseLostEntitlementException
├── analytics/PurchaseStateSnapshot
├── data/db/dao/EntitlementDaoKt
├── data/entity/entitlement/EntitlementsBean        <-- isPremium(), isValid()
├── data/entity/entitlement/EntitlementDataWrapper   <-- hasEntitlement()
├── data/entity/entitlement/EntitlementWithProductDetail
├── data/entity/history/PurchaseHistory
├── data/entity/product/SkuDetailsWrapper
├── data/entity/receipt/ReceiptCheckResult
├── data/entity/receipt/ReceiptData
├── data/repo/ServerReceiptChecker                   <-- valida recibo no servidor
└── data/repo/entitlement/EntitlementManager         <-- gerencia entitlements
```

### 2.2 A verificação exata — FATO (bytecode)

`EntitlementsBean.isPremium()` (smali, linha 2270 do arquivo original):

```smali
.method public final isPremium()Z
    .locals 2
    iget-object v0, p0, Lcom/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean;->entitlementId:Ljava/lang/String;
    const-string v1, "premium"
    invoke-static {v0, v1}, Lkotlin/jvm/internal/m;->d(Ljava/lang/Object;Ljava/lang/Object;)Z
    move-result v0
    return v0
.end method
```

**Conclusão:** `isPremium()` retorna `true` se e somente se o campo
`entitlementId` for exatamente a string `"premium"`.

`EntitlementsBean.isValid()` (smali, linha 2293):

```smali
.method public final isValid()Z
    .locals 4
    invoke-virtual {p0}, ...->isLifetime()Z
    move-result v0
    if-nez v0, :cond_1
    iget-wide v0, p0, ...->expiresDateMs:J
    invoke-static {}, Ljava/lang/System;->currentTimeMillis()J
    move-result-wide v2
    cmp-long v0, v0, v2
    if-lez v0, :cond_0
    goto :goto_0
    :cond_0
    const/4 v0, 0x0
    return v0
    :cond_1
    :goto_0
    const/4 v0, 0x1
    return v0
.end method
```

**Conclusão:** `isValid()` retorna `true` se `isLifetime()` ou
`expiresDateMs > System.currentTimeMillis()`.

`EntitlementDataWrapper.hasEntitlement()` (smali, linha 2211):

```smali
.method public final hasEntitlement()Z
    .locals 1
    iget-boolean v0, p0, ...->hasEntitlement:Z
    return v0
.end method
```

**Conclusão:** `hasEntitlement()` lê um campo booleano do wrapper.

### 2.3 Fluxo de verificação — FATO + HIPÓTESE

**FATO (evidência no código):**
- `EntitlementManager` gerencia a lista de `EntitlementsBean`
- `ServerReceiptChecker` valida recibos de compra no servidor
- `qk/e0` orquestra a compra: monta `ReceiptProductInfo` a partir de
  `SkuDetailsWrapper`, chama `ServerReceiptChecker.check(...)` e avalia
  `ReceiptCheckResult.getReceiptConfirmed()`
- `qk/a0` processa `EntitlementDataWrapper` e chama `hasEntitlement()`
- Existe Google Play Billing (`com.android.billingclient.api`)

**HIPÓTESE (não confirmada em execução):**
- O app lê os entitlements do banco local (DataStore/Room) na inicialização
- Quando o usuário tenta uma funcionalidade premium, o app consulta
  `hasEntitlement()` e/ou `isPremium()`
- Se `false`, exibe a tela de upgrade (`com.atlasv.android.upgrade`)

### 2.4 Funcionalidades bloqueadas — FATO (strings do app)

| Funcionalidade | Evidência (strings.xml) |
|---|---|
| Batch download ilimitado | `batch_download_unlock_maximum_desc`: "Upgrade to premium to unlock unlimited batch downloads" |
| Temas exclusivos | `upgrade_pro_unlimited`: "Upgrade to InSaver premium for unlimited theme access" |
| Download sem login | `login_buy_vip_tip`: "Unlimited Login-Free Downloads" |
| Ad-free | `unlock_download_privileges`: "Unlock All Privileges: Ad-Free, Batch Download, Download Without Login" |

---

## 3. Modificação experimental — FASE 2

### 3.1 Alteração mínima aplicada

Foram alterados **exatamente 3 métodos** e o nome do app:

| # | Arquivo | Método | Antes | Depois |
|---|---|---|---|---|
| 1 | `EntitlementsBean.smali` | `isPremium()` | `entitlementId == "premium"` | `return true` |
| 2 | `EntitlementsBean.smali` | `isValid()` | `isLifetime() \|\| expiresDateMs > now` | `return true` |
| 3 | `EntitlementDataWrapper.smali` | `hasEntitlement()` | `return this.hasEntitlement` | `return true` |
| 4 | `resources.arsc` | string pool | `InSaver` | `Sebastian Download` |

### 3.2 Por que os 3 métodos

- `isPremium()` é a verificação direta do entitlement `"premium"`
- `isValid()` impede que um entitlement expirado seja rejeitado
- `hasEntitlement()` é a porta de entrada usada por `qk/a0`

Sem os três, um caminho de verificação poderia continuar retornando `false`.

### 3.3 O que NÃO foi alterado

- Nenhum outro método dos 7 DEX
- Nenhum recurso (layouts, drawables, styles) além do string pool
- Nenhum componente de billing, rede ou analytics
- Nenhuma funcionalidade nova foi inventada

### 3.4 Processo de construção (GitHub Actions)

Workflow: `.github/workflows/modificar.yml`

1. Baixa o APK original da URL pública e valida o SHA-256
2. Desmonta os 7 DEX com `baksmali` (v2.5.2)
3. Aplica `scripts/patch_smali.py` aos métodos alvo
4. Recompila os DEX com `smali` (v2.5.2)
5. Aplica `scripts/patch_arsc.py` ao `resources.arsc` (patch de string pool
   com reescrita de offsets — não recompila recursos)
6. Remove assinatura antiga, reempacota, alinha com `zipalign`
7. Assina com `apksigner` (v1+v2+v3) usando keystore gerado no runner
8. Publica o APK em `dist/` e o relatório em `docs/`

---

## 4. Resultado — FASE 3

### 4.1 APK experimental

| Campo | Valor |
|---|---|
| Arquivo | `dist/SebastianDownload.apk` |
| Tamanho | 34.787.618 bytes |
| SHA-256 | `1eaa1bae5202aef6783510d35972014c020e74d95d8708a93a154c7a4368808b` |
| Assinatura | `CN=Sebastian Download, OU=Pesquisa Academica, O=Sebastian, L=Lab, ST=Lab, C=BR` |
| Cert SHA-256 | `acf54d39d2cfddcae3bd123ed354321c146b0629909d9d6995c342b7e78d7704` |
| Arquivos internos | 3.485 |
| DEX | 7 |

### 4.2 Verificação no APK final (não no código-fonte)

O APK publicado foi baixado e desmontado novamente para confirmar:

```smali
.method public final isPremium()Z
    .registers 2
    const/4 v0, 0x1
    return v0
.end method

.method public final isValid()Z
    .registers 2
    const/4 v0, 0x1
    return v0
.end method

.method public final hasEntitlement()Z
    .registers 2
    const/4 v0, 0x1
    return v0
.end method
```

**FATO:** os três métodos retornam `true` no DEX do APK final.

### 4.3 Nome do app

`resources.arsc` do APK final: 192 substituições de string.
Nenhuma ocorrência de "InSaver" restante.

```
4159 'Get Sebastian Download'
4260 'Sebastian Download'
4261 'Sebastian Download'
```

### 4.4 Integridade

- `unzip -t` → "No errors detected"
- `apksigner verify` → assinatura válida (v1+v2+v3)
- 7 DEX presentes

### 4.5 Diferença de tamanho

O APK experimental é **menor** (34,7 MB vs 65,2 MB) porque os DEX foram
recompilados pelo `smali` e o `zip` foi refeito sem a compressão original.
Os DEX ficaram **maiores** descomprimidos (classes3: 10,3 MB → 17,4 MB) mas
o pacote final ficou menor. Isso não afeta a execução — o DEX é válido.

---

## 5. O que NÃO foi testado — FASE 3 pendente

**Não houve execução em dispositivo Android.** Não há emulador nem
dispositivo no ambiente de execução.

Portanto, **não é possível afirmar** que:

- o app abre sem crash após a modificação
- as telas premium aparecem destravadas
- o download funciona

O que foi verificado é apenas:

- o APK é estruturalmente válido (zip íntegro, assinatura válida)
- os métodos alterados retornam `true` no bytecode final
- o nome do app foi trocado

**A validação funcional exige instalação em dispositivo.**

---

## 6. Reprodução

```bash
# 1. Disparar o workflow
gh workflow run modificar.yml --repo Skipper656/sebastian-download-forense

# 2. Baixar o APK
curl -LO https://vercel-deploy-omega-rosy.vercel.app/SebastianDownload.apk

# 3. Verificar
sha256sum SebastianDownload.apk
# esperado: 1eaa1bae5202aef6783510d35972014c020e74d95d8708a93a154c7a4368808b
```

---

## 7. Arquivos entregues

| Arquivo | Descrição |
|---|---|
| `uploads/DOC-20261221-WA0063.apk` | APK original preservado (SHA-256 `eb431291...`) |
| `dist/SebastianDownload.apk` | APK experimental (SHA-256 `1eaa1bae...`) |
| `docs/01-inventario.md` | Inventário do APK |
| `docs/02-controle-acesso.md` | Mapeamento do controle de acesso |
| `docs/03-billing.md` | Análise do billing |
| `docs/04-entitlement.md` | Análise dos entitlements |
| `docs/05-modificacao.md` | Diffs aplicados |
| `scripts/patch_smali.py` | Patcher de métodos smali |
| `scripts/patch_arsc.py` | Patcher de string pool do arsc |
| `scripts/list_arsc.py` | Listador de strings do arsc |
| `.github/workflows/forense.yml` | Workflow de análise |
| `.github/workflows/modificar.yml` | Workflow de modificação |
