# 05 - Modificacao experimental

## Alteracoes aplicadas

1. EntitlementsBean.isPremium() - retorna sempre true
2. EntitlementsBean.isValid() - retorna sempre true
3. EntitlementDataWrapper.hasEntitlement() - retorna sempre true
4. resources.arsc - InSaver renomeado para Sebastian Download

## Diffs
```diff
--- work/arsc.orig
--- work/sm_classes/com/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean.smali.orig
3723c3723
<     .registers 3
---
>     .locals 1
3725,3741c3725,3727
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
>     # Original: implementacao removida, retorno forcado para true
>     const/4 v0, 0x1
3743,3757d3728
<     .line 10
<     .line 11
<     .line 12
<     .line 13
<     .line 14
<     .line 15
<     .line 16
<     .line 17
<     .line 18
<     .line 19
<     .line 20
<     .line 21
<     .line 22
<     .line 23
<     .line 24
3761,3776c3732
<     .registers 5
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
<     if-nez v0, :cond_13
< 
<     .line 6
<     .line 7
<     iget-wide v0, p0, Lcom/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean;->expiresDateMs:J
---
>     .locals 1
3778,3807c3734,3735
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
<     if-lez v0, :cond_11
< 
<     .line 16
<     .line 17
<     goto :goto_13
< 
<     .line 18
<     :cond_11
<     const/4 v0, 0x0
< 
<     .line 19
<     return v0
< 
<     .line 20
<     :cond_13
<     :goto_13
---
>     # --- MODIFICACAO EXPERIMENTAL (pesquisa academica) ---
>     # Original: implementacao removida, retorno forcado para true
3809,3810d3736
< 
<     .line 21
3812,3814d3737
<     .line 22
<     .line 23
<     .line 24
--- work/sm_classes/com/atlasv/android/purchase2/data/entity/entitlement/EntitlementDataWrapper.smali.orig
3501c3501
<     .registers 2
---
>     .locals 1
3503,3507c3503,3505
<     .line 1
<     iget-boolean v0, p0, Lcom/atlasv/android/purchase2/data/entity/entitlement/EntitlementDataWrapper;->hasEntitlement:Z
< 
<     .line 2
<     .line 3
---
>     # --- MODIFICACAO EXPERIMENTAL (pesquisa academica) ---
>     # Original: implementacao removida, retorno forcado para true
>     const/4 v0, 0x1
3509,3529d3506
<     .line 4
<     .line 5
<     .line 6
<     .line 7
<     .line 8
<     .line 9
<     .line 10
<     .line 11
<     .line 12
<     .line 13
<     .line 14
<     .line 15
<     .line 16
<     .line 17
<     .line 18
<     .line 19
<     .line 20
<     .line 21
<     .line 22
<     .line 23
<     .line 24
```

## Hash do APK experimental
```
1eaa1bae5202aef6783510d35972014c020e74d95d8708a93a154c7a4368808b  dist/SebastianDownload.apk
```
