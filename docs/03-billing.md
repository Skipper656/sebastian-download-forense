# 03 - Classes de billing e entitlement (smali)

## Pacotes purchase2
```
decodificado/smali/com/atlasv/android/purchase2
decodificado/smali_classes3/com/atlasv/android/purchase2
```

## Arquivos em purchase2
```
decodificado/smali/com/atlasv/android/purchase2/data/db/PurchaseDatabase$Companion.smali
decodificado/smali/com/atlasv/android/purchase2/data/db/PurchaseDatabase.smali
decodificado/smali/com/atlasv/android/purchase2/data/db/PurchaseDatabase_AutoMigration_1_2_Impl.smali
decodificado/smali/com/atlasv/android/purchase2/data/db/PurchaseDatabase_AutoMigration_2_3_Impl.smali
decodificado/smali/com/atlasv/android/purchase2/data/db/PurchaseDatabase_AutoMigration_3_4_Impl.smali
decodificado/smali/com/atlasv/android/purchase2/data/db/PurchaseDatabase_Impl$createOpenDelegate$_openDelegate$1.smali
decodificado/smali/com/atlasv/android/purchase2/data/db/PurchaseDatabase_Impl.smali
decodificado/smali/com/atlasv/android/purchase2/data/db/dao/EntitlementDao.smali
decodificado/smali/com/atlasv/android/purchase2/data/db/dao/EntitlementDao_Impl$1.smali
decodificado/smali/com/atlasv/android/purchase2/data/db/dao/EntitlementDao_Impl$Companion.smali
decodificado/smali/com/atlasv/android/purchase2/data/db/dao/EntitlementDao_Impl.smali
decodificado/smali/com/atlasv/android/purchase2/data/entity/entitlement/EntitlementDataWrapper.smali
decodificado/smali/com/atlasv/android/purchase2/data/entity/entitlement/EntitlementState.smali
decodificado/smali/com/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean.smali
decodificado/smali/com/atlasv/android/purchase2/data/entity/entitlement/EntitlementsData.smali
decodificado/smali/com/atlasv/android/purchase2/data/entity/product/ProductsBean.smali
decodificado/smali/com/atlasv/android/purchase2/data/entity/product/ProductsData.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/CacheControlExtKt.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/HeaderModifierInterceptor.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/HttpManager.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/HttpManagerKt.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/ServerReceiptChecker.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/a.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$getEntitlementDataSync$1.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$loadFreshEntitlements$1.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$loadFreshEntitlements$2$gpEntitlementJobs$1$1.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$loadFreshEntitlements$2.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$notifyEntitlementChange$1.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$processExtraEntitlements$1.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$refreshEntitlements$1.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$refreshEntitlementsByUserId$1.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$refreshEntitlementsWithRetry$1.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementSource$Companion.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementSource$queryEntitlements$1.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementSource.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/ExtraEntitlementProcessor.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/IEntitlementSource.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/VIPChangeFrom.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/a.smali
decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/b.smali
decodificado/smali/com/atlasv/android/purchase2/data/store/PurchaseDataStoreKt$getHistoryUserAccounts$1.smali
decodificado/smali/com/atlasv/android/purchase2/data/store/PurchaseDataStoreKt$getPurchaseAccount$1.smali
decodificado/smali/com/atlasv/android/purchase2/data/store/PurchaseDataStoreKt.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/analytics/PurchaseLostEntitlementException.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/analytics/PurchaseStateSnapshot.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/data/db/dao/EntitlementDaoKt.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/data/entity/entitlement/EntitlementWithProductDetail.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/data/entity/history/PurchaseHistory.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/data/entity/history/PurchaseHistoryRecordEntity.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/data/entity/product/SkuDetailsWrapper.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/data/entity/receipt/ReceiptCheckResult.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/data/entity/receipt/ReceiptData.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/data/repo/ServerReceiptChecker$ReceiptProductInfo.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/data/repo/ServerReceiptChecker$check$1.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/data/repo/ServerReceiptChecker$createBuildInParams$1.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/data/repo/ServerReceiptChecker$createBuildInParams$utmInfoMap$1.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/data/repo/b.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$giveLocalEntitlement$1.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$processPurchaseList$1.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/data/store/PurchaseDataStoreKt$getHistoryUserAccounts$2$1.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/data/store/PurchaseDataStoreKt$savePurchaseAccount$3.smali
```

## Classes com isPremium/isVip/hasPremium
```
decodificado/smali/qk/a0.smali
decodificado/smali/com/android/now/aiservice/model/TemplateDetailData.smali
decodificado/smali/com/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean.smali
decodificado/smali/com/atlasv/android/purchase2/data/entity/entitlement/EntitlementDataWrapper.smali
decodificado/smali/l30/d.smali
decodificado/smali/instasaver/instagram/video/downloader/photo/aigc/data/dto/AigcDisplayTemplate.smali
decodificado/smali/instasaver/instagram/video/downloader/photo/themes/config/SkinConfig.smali
decodificado/smali_classes3/qk/o.smali
decodificado/smali_classes6/qz/j.smali
decodificado/smali_classes6/jz/q.smali
decodificado/smali_classes6/b10/f.smali
decodificado/smali_classes6/l40/e.smali
decodificado/smali_classes6/l40/g.smali
decodificado/smali_classes6/kz/v.smali
decodificado/smali_classes6/b20/m.smali
decodificado/smali_classes7/g90/t1.smali
```

## Metodos que retornam boolean e citam premium/vip/entitlement
```
decodificado/smali/com/android/now/aiservice/model/TemplateDetailData.smali:1275:.method public final isVip()Z
decodificado/smali/com/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean.smali:2270:.method public final isPremium()Z
decodificado/smali/com/atlasv/android/purchase2/data/entity/entitlement/EntitlementDataWrapper.smali:2211:.method public final hasEntitlement()Z
decodificado/smali/instasaver/instagram/video/downloader/photo/aigc/data/dto/AigcDisplayTemplate.smali:3302:.method public final isVip()Z
decodificado/smali_classes6/l40/g.smali:2560:.method public final isVipRight()Z
```

## Pacote upgrade
```
decodificado/smali_classes3/com/atlasv/android/upgrade/UpgradeConfigData.smali
```

## Billing client presente?
```
decodificado/smali/com/android/billingclient/BuildConfig.smali
decodificado/smali/com/android/billingclient/api/y0.smali
decodificado/smali/com/android/billingclient/api/v.smali
decodificado/smali/com/android/billingclient/api/d.smali
decodificado/smali/com/android/billingclient/api/s.smali
decodificado/smali/com/android/billingclient/api/x.smali
decodificado/smali/com/android/billingclient/api/r0.smali
decodificado/smali/com/android/billingclient/api/s0.smali
decodificado/smali/com/android/billingclient/api/z0.smali
decodificado/smali/com/android/billingclient/api/t.smali
decodificado/smali/com/android/billingclient/api/b0.smali
decodificado/smali/com/android/billingclient/api/i0.smali
decodificado/smali/com/android/billingclient/api/l.smali
decodificado/smali/com/android/billingclient/api/k0.smali
decodificado/smali/com/android/billingclient/api/z.smali
decodificado/smali/com/android/billingclient/api/d0.smali
decodificado/smali/com/android/billingclient/api/f.smali
decodificado/smali/com/android/billingclient/api/e.smali
decodificado/smali/com/android/billingclient/api/m0.smali
decodificado/smali/com/android/billingclient/api/u.smali
```
