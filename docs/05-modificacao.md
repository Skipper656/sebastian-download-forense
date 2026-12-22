# 05 - Modificacao experimental

## Alteracoes aplicadas
```
1. res/values/strings.xml: app_name -> Sebastian Download
2. EntitlementsBean.isPremium(): return entitlementId=="premium" -> return true
3. EntitlementsBean.isValid(): isLifetime||expires>now -> return true
4. EntitlementDataWrapper.hasEntitlement(): campo -> return true
```

## Diffs
```diff
--- work/dec/smali/com/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean.smali
2271c2271
<     .locals 2
---
>     .locals 1
2273,2289c2273,2276
<     .line 1
<     iget-object v0, p0, Lcom/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean;->entitlementId:Ljava/lang/String;
< 
<     .line 2
<     .line 3
<     const-string v1, "premium"
< 
<     .line 4
<     .line 5
<     invoke-static {v0, v1}, Lkotlin/jvm/internal/m;->d(Ljava/lang/Object;Ljava/lang/Object;)Z
< 
<     .line 6
<     .line 7
<     .line 8
<     move-result v0
< 
<     .line 9
---
>     # --- MODIFICACAO EXPERIMENTAL (pesquisa academica) ---
>     # Original: return entitlementId == "premium"
>     # Alterado: retorna sempre true
>     const/4 v0, 0x1
2294,2309c2281
<     .locals 4
< 
<     .line 1
<     invoke-virtual {p0}, Lcom/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean;->isLifetime()Z
< 
<     .line 2
<     .line 3
<     .line 4
<     move-result v0
< 
<     .line 5
<     if-nez v0, :cond_1
< 
<     .line 6
<     .line 7
<     iget-wide v0, p0, Lcom/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean;->expiresDateMs:J
---
>     .locals 1
2311,2340c2283,2285
<     .line 8
<     .line 9
<     invoke-static {}, Ljava/lang/System;->currentTimeMillis()J
< 
<     .line 10
<     .line 11
<     .line 12
<     move-result-wide v2
< 
<     .line 13
<     cmp-long v0, v0, v2
< 
<     .line 14
<     .line 15
<     if-lez v0, :cond_0
< 
<     .line 16
<     .line 17
<     goto :goto_0
< 
<     .line 18
<     :cond_0
<     const/4 v0, 0x0
< 
<     .line 19
<     return v0
< 
<     .line 20
<     :cond_1
<     :goto_0
---
>     # --- MODIFICACAO EXPERIMENTAL (pesquisa academica) ---
>     # Original: isLifetime() || expiresDateMs > now
>     # Alterado: retorna sempre true
2342,2343d2286
< 
<     .line 21
--- work/dec/smali/com/atlasv/android/purchase2/data/entity/entitlement/EntitlementDataWrapper.smali
2214,2218c2214,2217
<     .line 1
<     iget-boolean v0, p0, Lcom/atlasv/android/purchase2/data/entity/entitlement/EntitlementDataWrapper;->hasEntitlement:Z
< 
<     .line 2
<     .line 3
---
>     # --- MODIFICACAO EXPERIMENTAL (pesquisa academica) ---
>     # Original: return this.hasEntitlement (campo)
>     # Alterado: retorna sempre true
>     const/4 v0, 0x1
--- work/dec/smali/com/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean.smali
2281c2281
<     .locals 4
---
>     .locals 1
2283,2327c2283,2285
<     .line 1
<     invoke-virtual {p0}, Lcom/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean;->isLifetime()Z
< 
<     .line 2
<     .line 3
<     .line 4
<     move-result v0
< 
<     .line 5
<     if-nez v0, :cond_1
< 
<     .line 6
<     .line 7
<     iget-wide v0, p0, Lcom/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean;->expiresDateMs:J
< 
<     .line 8
<     .line 9
<     invoke-static {}, Ljava/lang/System;->currentTimeMillis()J
< 
<     .line 10
<     .line 11
<     .line 12
<     move-result-wide v2
< 
<     .line 13
<     cmp-long v0, v0, v2
< 
<     .line 14
<     .line 15
<     if-lez v0, :cond_0
< 
<     .line 16
<     .line 17
<     goto :goto_0
< 
<     .line 18
<     :cond_0
<     const/4 v0, 0x0
< 
<     .line 19
<     return v0
< 
<     .line 20
<     :cond_1
<     :goto_0
---
>     # --- MODIFICACAO EXPERIMENTAL (pesquisa academica) ---
>     # Original: isLifetime() || expiresDateMs > now
>     # Alterado: retorna sempre true
2329,2330d2286
< 
<     .line 21
--- work/dec/AndroidManifest.xml
```

## Hash do APK experimental
```
(nao gerado)
total 8
drwxr-xr-x 2 runner runner 4096 Dec 22 09:11 .
drwxr-xr-x 8 runner runner 4096 Dec 22 09:11 ..
```
