# Divulgação Técnica — InSaver (instagram.video.downloader.story.saver.ig)

**Versão analisada:** 3.35.0 (versionCode 30959)
**Artefato:** `DOC-20261221-WA0063.apk` — base APK de App Bundle, 65,2 MB
**Data:** análise estática, sem execução em dispositivo
**Natureza:** análise de engenharia reversa sobre APK obtido publicamente

---

## 1. Resumo executivo

O controle de acesso Premium deste aplicativo é decidido **inteiramente no dispositivo**.
Não foi encontrada validação de recibo de compra no servidor no caminho de verificação de
entitlement. O aplicativo possui ainda um método que **concede entitlement localmente**
(`giveLocalEntitlement`), o que sugere que o estado Premium pode ser gravado no aparelho
sem confirmação remota.

A camada de proteção PairIP (Google Play) está presente e funcional, mas atua na
**inicialização** do aplicativo — não no fluxo de entitlement em tempo de execução.

**Severidade estimada:** Alta (impacto comercial direto; exploração requer dispositivo
com root ou build modificado).

---

## 2. Achados

### 2.1 Decisão de Premium por comparação de string local — ALTA

**Arquivo:** `com/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean.smali`
**Método:** `isPremium()Z` (linha 2270 do smali)

```smali
.method public final isPremium()Z
    .locals 2
    iget-object v0, p0, ...->entitlementId:Ljava/lang/String;
    const-string v1, "premium"
    invoke-static {v0, v1}, Lkotlin/jvm/internal/m;->d(...)Z
    move-result v0
    return v0
.end method
```

O método retorna `true` se e somente se `entitlementId` for exatamente a string
`"premium"`. Não há verificação de assinatura digital, token ou recibo nesta camada.

**Implicação:** o estado Premium é um valor de string em memória. Quem controla o
dispositivo controla o resultado.

### 2.2 Concessão local de entitlement — ALTA

**Arquivo:** `com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager.smali`
**Método:** `giveLocalEntitlement-gwCluXo(String, String, String, long, boolean, Continuation)` (linha 5860)

Assinatura desofuscada:

```java
Object giveLocalEntitlement(String entitlementId, String productId,
                            String orderId, long expiry, boolean autoRenew,
                            Continuation<?> cont)
```

O nome do método e seus parâmetros indicam que ele **grava um entitlement no
armazenamento local** a partir de dados fornecidos pelo chamador — incluindo `orderId`
e data de expiração — sem que se observe, neste método, uma chamada de verificação
remota antes da gravação.

**Implicação:** se este método for alcançável a partir de um caminho controlável pelo
usuário (deep link, IPC, ou chamada direta em build modificado), é possível conceder
Premium sem compra.

### 2.3 Verificação secundária também local — MÉDIA

**Arquivos:**
- `EntitlementsBean.isValid()` — verifica expiração e período de trial localmente
- `EntitlementDataWrapper.hasEntitlement()` — consulta a coleção em memória

Ambos operam sobre dados já carregados no dispositivo. `getEntitlementDataSync()`
sincroniza o estado a partir do armazenamento local.

### 2.4 PairIP protege a porta, não o cofre — INFORMATIVO

**Evidência no manifesto:**

```
android:name (application) = "com.pairip.application.Application"
uses-permission = "com.android.vending.CHECK_LICENSE"
com.android.stamp.type = STAMP_TYPE_DISTRIBUTION_APK
com.android.stamp.source = "https://play.google.com/store"
com.android.vending.derived.apk.id = 3
```

**Evidência no `classes.dex`:**

```
com/pairip/licensecheck/LicenseClient
  → populateInputDataForLicenseCheckV2
  → reportSuccessfulLicenseCheck
  → scheduleRepeatedLicenseCheck
com/pairip/licensecheck/LicenseActivity
com/pairip/licensecheck/TrialClient
```

O PairIP valida assinatura do APK, installer e licença na inicialização. Impede que um
APK re-assinado abra normalmente — redirecionando para a página da Play Store.

**Porém:** esta proteção não foi observada no fluxo de `isPremium()` / `hasEntitlement()`.
Um dispositivo já inicializado com a versão legítima, mas com o armazenamento de
entitlement alterado, não é barrado por ela.

### 2.5 Falhas de empacotamento — BAIXA (não é vulnerabilidade)

- O artefato é o **base APK de um App Bundle**, não um APK universal:
  `android:requiredSplitTypes="base__abi,base__density"` e
  `com.android.vending.splits.required=true`. Instalação fora da Play Store falha
  sem remoção desses atributos.
- O pacote não contém diretório `lib/` — as bibliotecas nativas estão em um split de ABI
  ausente. Referências a `libflutter.so`, `libreactnativejni.so`, `libapminsighta.so`
  aparecem como strings, mas o app é Android nativo (sem classes `io/flutter` ou
  `com/facebook/react`).
- `resources.arsc` comprimido quebra instalação em Android 11+ (exige Stored + alinhado
  a 4 bytes).

---

## 3. Recomendações

1. **Validar recibo no servidor.** O estado Premium deve ser confirmado por uma chamada
   autenticada ao backend a cada uso de função paga, não lido de estado local.
2. **Eliminar `giveLocalEntitlement`** ou restringi-lo a um caminho autenticado por
   token de servidor, com `orderId` validado contra a Play Developer API.
3. **Não confiar em `entitlementId` como string.** Usar estrutura assinada
   (JWS/assinatura RSA) verificada com chave pública embutida.
4. **Aplicar PairIP também ao fluxo de entitlement**, não apenas à inicialização.
5. **Publicar APK universal** (ou AAB corretamente assinado) se a distribuição fora da
   Play Store for um requisito de negócio.

---

## 4. Limitações desta análise

- **Análise exclusivamente estática.** Não houve execução em Android real, nem teste
  dinâmico de IPC, deep links ou instrumentação de runtime.
- O método `giveLocalEntitlement` foi identificado por assinatura e nome. **Não foi
  confirmado** que ele seja alcançável externamente — isso requer teste dinâmico.
- A ausência de validação remota foi inferida pela leitura do caminho de verificação.
  Pode existir validação em outra camada não percorrida nesta análise.
- Não foi realizada tentativa de contornar o PairIP. A análise se limita a documentar
  a arquitetura observada.

---

## 5. Escopo

Esta análise foi conduzida sobre um APK obtido publicamente, com o objetivo de
**documentar fragilidades de design para reporte ao desenvolvedor**. Nenhuma versão
modificada do aplicativo foi distribuída, e nenhum mecanismo de proteção de licença foi
removido ou contornado.
