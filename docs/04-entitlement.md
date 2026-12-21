# 04 - EntitlementManager e fluxo de verificacao

## Arquivos EntitlementManager
```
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
decodificado/smali_classes3/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$giveLocalEntitlement$1.smali
decodificado/smali_classes3/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$processPurchaseList$1.smali
```

## Metodos publicos de EntitlementManager
```
--- decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager.smali
144:.method public constructor <init>(Ltk/h;Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementSource;Lcom/atlasv/android/purchase2/data/repo/ServerReceiptChecker;Lok/a;Lcom/atlasv/android/purchase2/data/repo/entitlement/IEntitlementSource;Lwk/f;Luk/h;Lcom/atlasv/android/purchase2/data/repo/entitlement/ExtraEntitlementProcessor;Lb60/p;)V
263:.method public static synthetic a()Ljava/lang/String;
278:.method public static final synthetic access$getDefaultUserId(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
293:.method public static final synthetic access$notifyEntitlementChange(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;Lcom/atlasv/android/purchase2/data/repo/entitlement/VIPChangeFrom;Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
308:.method public static final synthetic access$refreshEntitlements(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;Ljava/util/List;Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
323:.method public static final synthetic access$refreshEntitlementsByUserId(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;Ljava/lang/String;Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
338:.method public static synthetic b(Ljava/lang/String;)Ljava/lang/String;
353:.method public static synthetic c(Lkotlin/jvm/internal/w;ILkotlin/jvm/internal/y;)Ljava/lang/String;
368:.method private final confirmLocalEntitlementExpiration()V
404:.method public static synthetic d(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;)Lqk/e0;
419:.method public static synthetic e(Ljava/util/List;)Ljava/lang/String;
434:.method public static synthetic f()Ljava/lang/String;
449:.method public static synthetic g()Ljava/lang/String;
464:.method private final getDefaultUserId(Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
493:.method private final getEntitlementSync()Ljava/util/List;
704:.method private final getLogger()Lze/a;
727:.method private final getPurchaseProcessor()Lqk/e0;
750:.method public static synthetic giveLocalEntitlement-gwCluXo$default(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;JZLkotlin/coroutines/Continuation;ILjava/lang/Object;)Ljava/lang/Object;
825:.method private final notifyEntitlementChange(Lcom/atlasv/android/purchase2/data/repo/entitlement/VIPChangeFrom;Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
1079:.method private static final purchaseProcessor_delegate$lambda$0(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;)Lqk/e0;
1123:.method private final refreshEntitlements(Ljava/util/List;Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
1700:.method private static final refreshEntitlements$lambda$0()Ljava/lang/String;
1711:.method private static final refreshEntitlements$lambda$1()Ljava/lang/String;
1722:.method private static final refreshEntitlements$lambda$2(Ljava/util/List;)Ljava/lang/String;
1753:.method private static final refreshEntitlements$lambda$4()Ljava/lang/String;
1764:.method private final refreshEntitlementsByUserId(Ljava/lang/String;Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
2011:.method private static final refreshEntitlementsByUserId$lambda$0(Ljava/lang/String;)Ljava/lang/String;
2050:.method public static synthetic refreshEntitlementsWithRetry$default(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;ILkotlin/coroutines/Continuation;ILjava/lang/Object;)Ljava/lang/Object;
2079:.method private static final refreshEntitlementsWithRetry$lambda$0(Lkotlin/jvm/internal/w;ILkotlin/jvm/internal/y;)Ljava/lang/String;
2141:.method public final getEntitlementDataSync(Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
2533:.method public final giveLocalEntitlement-gwCluXo(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;JZLkotlin/coroutines/Continuation;)Ljava/lang/Object;
3645:.method public final loadFreshEntitlements(Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
3946:.method public final processExtraEntitlements(Ljava/util/List;Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
4385:.method public final processPurchase(Lcom/android/billingclient/api/u;Ljava/util/List;Ljava/lang/String;Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
4424:.method public final processPurchaseList(Ljava/util/List;Ljava/util/List;Ljava/lang/String;Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
4865:.method public final queryAllAdFreeEntitlements()Ljava/util/List;
4971:.method public final refreshEntitlementsWithRetry(ILkotlin/coroutines/Continuation;)Ljava/lang/Object;
--- decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$loadFreshEntitlements$2$gpEntitlementJobs$1$1.smali
64:.method public constructor <init>(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;Ljava/lang/String;Lkotlin/coroutines/Continuation;)V
100:.method public final create(Ljava/lang/Object;Lkotlin/coroutines/Continuation;)Lkotlin/coroutines/Continuation;
135:.method public bridge synthetic invoke(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
150:.method public final invoke(Lu80/d0;Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
192:.method public final invokeSuspend(Ljava/lang/Object;)Ljava/lang/Object;
--- decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$refreshEntitlementsByUserId$1.smali
50:.method public constructor <init>(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;Lkotlin/coroutines/Continuation;)V
78:.method public final invokeSuspend(Ljava/lang/Object;)Ljava/lang/Object;
--- decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$refreshEntitlementsWithRetry$1.smali
58:.method public constructor <init>(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;Lkotlin/coroutines/Continuation;)V
86:.method public final invokeSuspend(Ljava/lang/Object;)Ljava/lang/Object;
--- decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$getEntitlementDataSync$1.smali
51:.method public constructor <init>(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;Lkotlin/coroutines/Continuation;)V
79:.method public final invokeSuspend(Ljava/lang/Object;)Ljava/lang/Object;
--- decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$loadFreshEntitlements$1.smali
49:.method public constructor <init>(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;Lkotlin/coroutines/Continuation;)V
77:.method public final invokeSuspend(Ljava/lang/Object;)Ljava/lang/Object;
--- decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$refreshEntitlements$1.smali
50:.method public constructor <init>(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;Lkotlin/coroutines/Continuation;)V
78:.method public final invokeSuspend(Ljava/lang/Object;)Ljava/lang/Object;
--- decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$processExtraEntitlements$1.smali
53:.method public constructor <init>(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;Lkotlin/coroutines/Continuation;)V
81:.method public final invokeSuspend(Ljava/lang/Object;)Ljava/lang/Object;
--- decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$notifyEntitlementChange$1.smali
51:.method public constructor <init>(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;Lkotlin/coroutines/Continuation;)V
79:.method public final invokeSuspend(Ljava/lang/Object;)Ljava/lang/Object;
--- decodificado/smali/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$loadFreshEntitlements$2.smali
77:.method public constructor <init>(Ljava/util/List;Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;Lkotlin/coroutines/Continuation;)V
115:.method public final create(Ljava/lang/Object;Lkotlin/coroutines/Continuation;)Lkotlin/coroutines/Continuation;
154:.method public bridge synthetic invoke(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
169:.method public final invoke(Lu80/d0;Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
212:.method public final invokeSuspend(Ljava/lang/Object;)Ljava/lang/Object;
--- decodificado/smali_classes3/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$processPurchaseList$1.smali
55:.method public constructor <init>(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;Lkotlin/coroutines/Continuation;)V
83:.method public final invokeSuspend(Ljava/lang/Object;)Ljava/lang/Object;
--- decodificado/smali_classes3/com/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager$giveLocalEntitlement$1.smali
78:.method public constructor <init>(Lcom/atlasv/android/purchase2/data/repo/entitlement/EntitlementManager;Lkotlin/coroutines/Continuation;)V
106:.method public final invokeSuspend(Ljava/lang/Object;)Ljava/lang/Object;
```

## EntitlementsBean
```
decodificado/smali/com/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean.smali
--- decodificado/smali/com/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean.smali
108:.field private final autoRenew:Z
114:.field private final entitlementId:Ljava/lang/String;
120:.field private final environment:Ljava/lang/String;
122:.field private final expiredFromServe:Z
124:.field private final expiresDateMs:J
130:.field private final isInTrialPeriod:Z
136:.field private final originalTransactionId:Ljava/lang/String;
142:.field private final paymentState:I
148:.field private final productIdentifier:Ljava/lang/String;
154:.field private final purchaseDateMs:J
160:.field private final transactionId:Ljava/lang/String;
166:.field private final userId:Ljava/lang/String;
174:.method public constructor <init>(Ljava/lang/String;JJLjava/lang/String;ZLjava/lang/String;IZLjava/lang/String;Ljava/lang/String;Ljava/lang/String;Z)V
222:.method public synthetic constructor <init>(Ljava/lang/String;JJLjava/lang/String;ZLjava/lang/String;IZLjava/lang/String;Ljava/lang/String;Ljava/lang/String;ZILkotlin/jvm/internal/g;)V
424:.method public static synthetic copy$default(Lcom/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean;Ljava/lang/String;JJLjava/lang/String;ZLjava/lang/String;IZLjava/lang/String;Ljava/lang/String;Ljava/lang/String;ZILjava/lang/Object;)Lcom/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean;
751:.method public final adjustExpiredTime()Lcom/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean;
870:.method public final component1()Ljava/lang/String;
881:.method public final component10()Ljava/lang/String;
892:.method public final component11()Ljava/lang/String;
903:.method public final component12()Z
914:.method public final component2()J
925:.method public final component3()J
936:.method public final component4()Ljava/lang/String;
947:.method public final component5()Z
958:.method public final component6()Ljava/lang/String;
969:.method public final component7()I
980:.method public final component8()Z
991:.method public final component9()Ljava/lang/String;
1002:.method public final copy(Ljava/lang/String;JJLjava/lang/String;ZLjava/lang/String;IZLjava/lang/String;Ljava/lang/String;Ljava/lang/String;Z)Lcom/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean;
1091:.method public final ensureServeExpired()Lcom/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean;
1161:.method public equals(Ljava/lang/Object;)Z
1446:.method public final extendDuration-LRDsOJo(J)Lcom/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean;
1539:.method public final extendExpireTimeIfExpired-LRDsOJo(J)Lcom/atlasv/android/purchase2/data/entity/entitlement/EntitlementsBean;
1636:.method public final getAutoRenew()Z
1647:.method public final getEntitlementId()Ljava/lang/String;
1658:.method public final getEnvironment()Ljava/lang/String;
1669:.method public final getExpiredFromServe()Z
1680:.method public final getExpiresDateMs()J
1691:.method public final getOriginalTransactionId()Ljava/lang/String;
1702:.method public final getPaymentState()I
```

## ServerReceiptChecker
```
--- decodificado/smali/com/atlasv/android/purchase2/data/repo/ServerReceiptChecker.smali
72:.method public constructor <init>(Lwk/a;Lcom/google/gson/d;Lok/a;)V
238:.method public synthetic constructor <init>(Lwk/a;Lcom/google/gson/d;Lok/a;ILkotlin/jvm/internal/g;)V
254:.method public static synthetic a()Ljava/lang/String;
269:.method public static final synthetic access$createBuildInParams(Lcom/atlasv/android/purchase2/data/repo/ServerReceiptChecker;Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
284:.method public static synthetic b()Ljava/lang/String;
299:.method public static synthetic c(Lorg/json/JSONObject;)Ljava/lang/String;
314:.method private static final check$lambda$2(Lorg/json/JSONObject;)Ljava/lang/String;
347:.method private static final check$lambda$4$0()Ljava/lang/String;
358:.method private static final check$lambda$5(Lokhttp3/Response;)Ljava/lang/String;
393:.method private static final check$lambda$6()Ljava/lang/String;
404:.method private final createBuildInParams(Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
879:.method private static final createBuildInParams$lambda$0()Ljava/lang/String;
890:.method private static final createBuildInParams$lambda$1(Ljava/util/Map;)Ljava/lang/String;
923:.method public static synthetic d(Ljava/util/Map;)Ljava/lang/String;
938:.method public static synthetic e()Ljava/lang/String;
953:.method public static synthetic f(Lokhttp3/Response;)Ljava/lang/String;
970:.method public final check(Ljava/lang/String;Ljava/lang/String;Lcom/atlasv/android/purchase2/data/repo/ServerReceiptChecker$ReceiptProductInfo;ZLjava/lang/String;Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
--- decodificado/smali_classes3/com/atlasv/android/purchase2/data/repo/ServerReceiptChecker$ReceiptProductInfo.smali
71:.method public constructor <init>(Ljava/lang/String;JLjava/lang/String;Ljava/lang/String;)V
104:.method public static synthetic copy$default(Lcom/atlasv/android/purchase2/data/repo/ServerReceiptChecker$ReceiptProductInfo;Ljava/lang/String;JLjava/lang/String;Ljava/lang/String;ILjava/lang/Object;)Lcom/atlasv/android/purchase2/data/repo/ServerReceiptChecker$ReceiptProductInfo;
188:.method public final component1()Ljava/lang/String;
199:.method public final component2()J
210:.method public final component3()Ljava/lang/String;
221:.method public final component4()Ljava/lang/String;
232:.method public final copy(Ljava/lang/String;JLjava/lang/String;Ljava/lang/String;)Lcom/atlasv/android/purchase2/data/repo/ServerReceiptChecker$ReceiptProductInfo;
275:.method public equals(Ljava/lang/Object;)Z
404:.method public final getPriceAmountMicros()J
415:.method public final getPriceCurrencyCode()Ljava/lang/String;
426:.method public final getProductId()Ljava/lang/String;
437:.method public final getProductType()Ljava/lang/String;
448:.method public hashCode()I
513:.method public toString()Ljava/lang/String;
--- decodificado/smali_classes3/com/atlasv/android/purchase2/data/repo/ServerReceiptChecker$check$1.smali
58:.method public constructor <init>(Lcom/atlasv/android/purchase2/data/repo/ServerReceiptChecker;Lkotlin/coroutines/Continuation;)V
86:.method public final invokeSuspend(Ljava/lang/Object;)Ljava/lang/Object;
--- decodificado/smali_classes3/com/atlasv/android/purchase2/data/repo/ServerReceiptChecker$createBuildInParams$1.smali
46:.method public constructor <init>(Lcom/atlasv/android/purchase2/data/repo/ServerReceiptChecker;Lkotlin/coroutines/Continuation;)V
74:.method public final invokeSuspend(Ljava/lang/Object;)Ljava/lang/Object;
--- decodificado/smali_classes3/com/atlasv/android/purchase2/data/repo/ServerReceiptChecker$createBuildInParams$utmInfoMap$1.smali
61:.method public constructor <init>(Lkotlin/coroutines/Continuation;)V
87:.method public final create(Ljava/lang/Object;Lkotlin/coroutines/Continuation;)Lkotlin/coroutines/Continuation;
114:.method public bridge synthetic invoke(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
129:.method public final invoke(Lu80/d0;Lkotlin/coroutines/Continuation;)Ljava/lang/Object;
173:.method public final invokeSuspend(Ljava/lang/Object;)Ljava/lang/Object;
```
