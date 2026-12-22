# Diagnóstico estático do fluxo de download

APK analisado: dist/SebastianDownload.apk
Método: JADX 1.5.2; análise estática, sem executar o app.
JADX exit code: 1 (erros parciais não impedem o rastreamento).
Arquivos Java descompilados: 45540
Arquivos com símbolos relevantes: 433

## work/decompiled/sources/d20/C12549d.java

Símbolos: parse_link_cache, downloadUrl, parseLink, parseUrl

```java
2: 
3: import androidx.room.AbstractC1375r0;
4: import androidx.room.AbstractC1390w0;
5: import androidx.room.C1387v0;
6: import com.mbridge.msdk.playercommon.exoplayer2.util.MimeTypes;
7: import com.secmtp.sdk.core.common.p321wn.C9728nv;
8: import com.secmtp.sdk.core.p341vw.C9951nm;
9: import instasaver.instagram.video.downloader.photo.p647js.BrowserBatchDatabase_Impl;
10: import instasaver.instagram.video.downloader.photo.parse.cache.ParseLinkCacheDatabase_Impl;
11: import instasaver.instagram.video.downloader.photo.search.data.HistorySearchDatabase_Impl;
12: import instasaver.instagram.video.downloader.photo.timeline.data.database.InsTimelineDatabase_Impl;
13: import java.util.LinkedHashMap;
14: import java.util.LinkedHashSet;
15: import p1002w7.AbstractC24407v;
16: import p1094z9.C26711f;
17: import p1094z9.C26714i;
18: import p1097zd.AbstractC26726a;
19: import p512da.InterfaceC12735a;
20: import p999w4.AbstractC24351x0;
21: 
22: /* compiled from: r8-map-id-861751c5f80e8ec6d9dbb734131bd5b0e4376fce1934f3571fef7c4ec00f9b61 */
23: /* renamed from: d20.d */
24: /* loaded from: classes6.dex */
25: public final class C12549d extends AbstractC1390w0 {
26: 
27:     /* renamed from: a */
37:     }
38: 
39:     @Override // androidx.room.AbstractC1390w0
40:     public final void createAllTables(InterfaceC12735a interfaceC12735a) {
41:         int i8 = this.f48912a;
42:         interfaceC12735a.getClass();
43:         switch (i8) {
44:             case 0:
45:                 AbstractC26726a.m65500Z("CREATE TABLE IF NOT EXISTS `parse_link_cache` (`parseUrl` TEXT NOT NULL, `downloadUrl` TEXT NOT NULL, `validDuration` INTEGER NOT NULL, `createTime` INTEGER NOT NULL, PRIMARY KEY(`parseUrl`))", interfaceC12735a);
46:                 AbstractC26726a.m65500Z("CREATE TABLE IF NOT EXISTS room_master_table (id INTEGER PRIMARY KEY,identity_hash TEXT)", interfaceC12735a);
47:                 AbstractC26726a.m65500Z("INSERT OR REPLACE INTO room_master_table (id,identity_hash) VALUES(42, '58682ea3efa65b67e4678939c39e29af')", interfaceC12735a);
48:                 break;
49:             case 1:
50:                 AbstractC26726a.m65500Z("CREATE TABLE IF NOT EXISTS `history_search` (`text` TEXT NOT NULL, `updateTime` INTEGER NOT NULL, PRIMARY KEY(`text`))", interfaceC12735a);
51:                 AbstractC26726a.m65500Z("CREATE TABLE IF NOT EXISTS room_master_table (id INTEGER PRIMARY KEY,identity_hash TEXT)", interfaceC12735a);
52:                 AbstractC26726a.m65500Z("INSERT OR REPLACE INTO room_master_table (id,identity_hash) VALUES(42, '7429265256bc910816d24644e0219235')", interfaceC12735a);
53:                 break;
54:             case 2:
55:                 AbstractC26726a.m65500Z("CREATE TABLE IF NOT EXISTS `browser_batch` (`sourceUrl` TEXT NOT NULL, `thumbnail` TEXT NOT NULL, `likeCount` TEXT NOT NULL, `code` TEXT NOT NULL, `mediaType` INTEGER NOT NULL, `downloadExtra` TEXT NOT NULL, PRIMARY KEY(`sourceUrl`))", interfaceC12735a);
56:                 AbstractC26726a.m65500Z("CREATE TABLE IF NOT EXISTS room_master_table (id INTEGER PRIMARY KEY,identity_hash TEXT)", interfaceC12735a);
57:                 AbstractC26726a.m65500Z("INSERT OR REPLACE INTO room_master_table (id,identity_hash) VALUES(42, '7c8496d5a925fd5b929f1b2386d1104e')", interfaceC12735a);
58:                 break;
59:             default:
60:                 AbstractC26726a.m65500Z("CREATE TABLE IF NOT EXISTS `ins_timeline` (`timelineId` TEXT NOT NULL, `userUnique` TEXT NOT NULL, `type` INTEGER NOT NULL, `endCursor` TEXT, PRIMARY KEY(`timelineId`))", interfaceC12735a);
61:                 AbstractC26726a.m65500Z("CREATE TABLE IF NOT EXISTS `ins_timeline_data` (`sourceUrl` TEXT NOT NULL, `timelineId` TEXT NOT NULL, `displayUrl` TEXT NOT NULL, `likes` INTEGER NOT NULL, `caption` TEXT, `modifyTime` INTEGER NOT NULL, `upUsername` TEXT, `mediaType` INTEGER NOT NULL, `insId` TEXT, `takenAtTimestamp` INTEGER NOT NULL, `thumbnailUrl` TEXT, PRIMARY KEY(`sourceUrl`))", interfaceC12735a);
62:                 AbstractC26726a.m65500Z("CREATE TABLE IF NOT EXISTS `ins_timeline_node` (`url` TEXT NOT NULL, `dataSourceUrl` TEXT NOT NULL, `mediaType` INTEGER NOT NULL, `insId` TEXT, `displayUrl` TEXT, `thumbnailUrl` TEXT, PRIMARY KEY(`url`))", interfaceC12735a);
69:     }
70: 
71:     @Override // androidx.room.AbstractC1390w0
72:     public final void dropAllTables(InterfaceC12735a interfaceC12735a) {
73:         int i8 = this.f48912a;
74:         interfaceC12735a.getClass();
75:         switch (i8) {
76:             case 0:
77:                 AbstractC26726a.m65500Z("DROP TABLE IF EXISTS `parse_link_cache`", interfaceC12735a);
78:                 break;
79:             case 1:
80:                 AbstractC26726a.m65500Z("DROP TABLE IF EXISTS `history_search`", interfaceC12735a);
81:                 break;
82:             case 2:
83:                 AbstractC26726a.m65500Z("DROP TABLE IF EXISTS `browser_batch`", interfaceC12735a);
84:                 break;
85:             default:
86:                 AbstractC26726a.m65500Z("DROP TABLE IF EXISTS `ins_timeline`", interfaceC12735a);
87:                 AbstractC26726a.m65500Z("DROP TABLE IF EXISTS `ins_timeline_data`", interfaceC12735a);
88:                 AbstractC26726a.m65500Z("DROP TABLE IF EXISTS `ins_timeline_node`", interfaceC12735a);
89:                 AbstractC26726a.m65500Z("DROP TABLE IF EXISTS `ins_up_user`", interfaceC12735a);
90:                 AbstractC26726a.m65500Z("DROP TABLE IF EXISTS `ins_timeline_highlight`", interfaceC12735a);
91:                 break;
92:         }
93:     }
94: 
100: 
101:     @Override // androidx.room.AbstractC1390w0
102:     public final void onOpen(InterfaceC12735a interfaceC12735a) {
103:         int i8 = this.f48912a;
104:         AbstractC1375r0 abstractC1375r0 = this.f48913b;
105:         interfaceC12735a.getClass();
106:         switch (i8) {
107:             case 0:
108:                 ((ParseLinkCacheDatabase_Impl) abstractC1375r0).internalInitInvalidationTracker(interfaceC12735a);
109:                 break;
110:             case 1:
111:                 ((HistorySearchDatabase_Impl) abstractC1375r0).internalInitInvalidationTracker(interfaceC12735a);
112:                 break;
113:             case 2:
114:                 int i11 = BrowserBatchDatabase_Impl.f58423e;
115:                 ((BrowserBatchDatabase_Impl) abstractC1375r0).internalInitInvalidationTracker(interfaceC12735a);
116:                 break;
117:             default:
118:                 int i12 = InsTimelineDatabase_Impl.f58712o;
119:                 ((InsTimelineDatabase_Impl) abstractC1375r0).internalInitInvalidationTracker(interfaceC12735a);
120:                 break;
121:         }
122:     }
123: 
124:     @Override // androidx.room.AbstractC1390w0
125:     public final void onPostMigrate(InterfaceC12735a interfaceC12735a) {
149: 
150:     @Override // androidx.room.AbstractC1390w0
151:     public final C1387v0 onValidateSchema(InterfaceC12735a interfaceC12735a) {
152:         int i8 = this.f48912a;
153:         interfaceC12735a.getClass();
154:         switch (i8) {
155:             case 0:
156:                 LinkedHashMap linkedHashMap = new LinkedHashMap();
157:                 linkedHashMap.put("parseUrl", new C26711f(1, "parseUrl", "TEXT", null, true, 1));
158:                 linkedHashMap.put("downloadUrl", new C26711f(0, "downloadUrl", "TEXT", null, true, 1));
159:                 linkedHashMap.put("validDuration", new C26711f(0, "validDuration", "INTEGER", null, true, 1));
160:                 linkedHashMap.put("createTime", new C26711f(0, "createTime", "INTEGER", null, true, 1));
161:                 C26714i c26714i = new C26714i("parse_link_cache", linkedHashMap, new LinkedHashSet(), new LinkedHashSet());
162:                 C26714i c26714iM57615d = AbstractC24407v.m57615d("parse_link_cache", interfaceC12735a);
163:                 if (!c26714i.equals(c26714iM57615d)) {
164:                     break;
165:                 } else {
166:                     break;
167:                 }
168:             case 1:
169:                 LinkedHashMap linkedHashMap2 = new LinkedHashMap();
170:                 linkedHashMap2.put(MimeTypes.BASE_TYPE_TEXT, new C26711f(1, MimeTypes.BASE_TYPE_TEXT, "TEXT", null, true, 1));
171:                 linkedHashMap2.put(C9951nm.ww.nvn, new C26711f(0, C9951nm.ww.nvn, "INTEGER", null, true, 1));
172:                 C26714i c26714i2 = new C26714i("history_search", linkedHashMap2, new LinkedHashSet(), new LinkedHashSet());
173:                 C26714i c26714iM57615d2 = AbstractC24407v.m57615d("history_search", interfaceC12735a);
174:                 if (!c26714i2.equals(c26714iM57615d2)) {
175:                     break;
176:                 } else {
177:                     break;
178:                 }
179:             case 2:
259:                         }
260:                     }
261:                 }
262:         }
263:         return new C1387v0(true, null);
264:     }
265: 
266:     /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
267:     public C12549d(ParseLinkCacheDatabase_Impl parseLinkCacheDatabase_Impl) {
268:         super(2, "58682ea3efa65b67e4678939c39e29af", "d403730b9e5acdf4d33195c04482aecf");
269:         this.f48913b = parseLinkCacheDatabase_Impl;
270:     }
271: 
272:     /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
273:     public C12549d(HistorySearchDatabase_Impl historySearchDatabase_Impl) {
274:         super(1, "7429265256bc910816d24644e0219235", "d03306a7daab6e1f17a9c985f7000e5b");
275:         this.f48913b = historySearchDatabase_Impl;
276:     }
277: 
278:     /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
279:     public C12549d(InsTimelineDatabase_Impl insTimelineDatabase_Impl) {
280:         super(7, "42f0c252a4a7a991781f37db072f2666", "d6ea8380e73f565a6d3f4926b7dfb608");
281:         this.f48913b = insTimelineDatabase_Impl;
282:     }
283: }
```

## work/decompiled/sources/d20/C12546a.java

Símbolos: downloadUrl, parseLink, parseUrl

```java
42:         return AbstractC18360m.m50122d(this.f48905a, c12546a.f48905a) && AbstractC18360m.m50122d(this.f48906b, c12546a.f48906b) && this.f48907c == c12546a.f48907c && this.f48908d == c12546a.f48908d;
43:     }
44: 
45:     public final int hashCode() {
46:         return Long.hashCode(this.f48908d) + AbstractC22014a.m54564e(AbstractC23310a.m56022b(this.f48905a.hashCode() * 31, 31, this.f48906b), 31, this.f48907c);
47:     }
48: 
49:     public final String toString() {
50:         StringBuilder sbM56042v = AbstractC23310a.m56042v("ParseLinkCache(parseUrl=", this.f48905a, ", downloadUrl=", this.f48906b, ", validDuration=");
51:         sbM56042v.append(this.f48907c);
52:         return AbstractC15284v.m45422i(this.f48908d, ", createTime=", ")", sbM56042v);
53:     }
54: }
```

## work/decompiled/sources/d20/C12547b.java

Símbolos: parse_link_cache, downloadUrl, parseUrl

```java
167:                 }
168:         }
169:     }
170: 
171:     @Override // androidx.room.AbstractC1332d
172:     public final String createQuery() {
173:         switch (this.f48909a) {
174:             case 0:
175:                 return "INSERT OR REPLACE INTO `parse_link_cache` (`parseUrl`,`downloadUrl`,`validDuration`,`createTime`) VALUES (?,?,?,?)";
176:             case 1:
177:                 return "INSERT OR REPLACE INTO `browser_batch` (`sourceUrl`,`thumbnail`,`likeCount`,`code`,`mediaType`,`downloadExtra`) VALUES (?,?,?,?,?,?)";
178:             case 2:
179:                 return "INSERT OR IGNORE INTO `extra_entitlement_send_record` (`orderId`,`productId`,`userId`,`createdAtMills`,`content`) VALUES (?,?,?,?,?)";
180:             case 3:
181:                 return "INSERT OR REPLACE INTO `ins_timeline` (`timelineId`,`userUnique`,`type`,`endCursor`) VALUES (?,?,?,?)";
182:             case 4:
183:                 return "INSERT OR REPLACE INTO `ins_timeline_data` (`sourceUrl`,`timelineId`,`displayUrl`,`likes`,`caption`,`modifyTime`,`upUsername`,`mediaType`,`insId`,`takenAtTimestamp`,`thumbnailUrl`) VALUES (?,?,?,?,?,?,?,?,?,?,?)";
184:             case 5:
185:                 return "INSERT OR REPLACE INTO `ins_timeline_node` (`url`,`dataSourceUrl`,`mediaType`,`insId`,`displayUrl`,`thumbnailUrl`) VALUES (?,?,?,?,?,?)";
186:             default:
187:                 return "INSERT OR REPLACE INTO `ins_up_user` (`userName`,`userId`,`fullName`,`profilePicUrl`,`fansCount`) VALUES (?,?,?,?,?)";
188:         }
189:     }
190: 
191:     public /* synthetic */ C12547b(int i8) {
192:         this.f48909a = i8;
```

## work/decompiled/sources/p017an/C0463a.java

Símbolos: parse_link_cache, downloadUrl, parseUrl

```java
1103:                 c24830t3.getClass();
1104:                 c24820j4.m58189e(c24830t3, c24815e2);
1105:                 AbstractC24829s.m58213f(c24820j4, str19);
1106:                 break;
1107:             case 8:
1108:                 String str20 = this.f1693c;
1109:                 InterfaceC12735a interfaceC12735a = (InterfaceC12735a) obj;
1110:                 interfaceC12735a.getClass();
1111:                 InterfaceC12737c interfaceC12737cMo41785q0 = interfaceC12735a.mo41785q0("SELECT * FROM parse_link_cache WHERE parseUrl = ? LIMIT 1");
1112:                 try {
1113:                     interfaceC12737cMo41785q0.mo41788B(1, str20);
1114:                     return interfaceC12737cMo41785q0.mo41793o0() ? new C12546a(interfaceC12737cMo41785q0.mo41791d0(AbstractC26726a.m65504d0(interfaceC12737cMo41785q0, "parseUrl")), interfaceC12737cMo41785q0.mo41791d0(AbstractC26726a.m65504d0(interfaceC12737cMo41785q0, "downloadUrl")), interfaceC12737cMo41785q0.getLong(AbstractC26726a.m65504d0(interfaceC12737cMo41785q0, "validDuration")), interfaceC12737cMo41785q0.getLong(AbstractC26726a.m65504d0(interfaceC12737cMo41785q0, "createTime"))) : null;
1115:                 } finally {
1116:                     interfaceC12737cMo41785q0.close();
1117:                 }
1118:             case 9:
1119:                 C24820j c24820j5 = (C24820j) obj;
1120:                 AbstractC24829s.m58212e(c24820j5, this.f1693c);
1121:                 AbstractC24829s.m58214g(c24820j5, 5);
1122:                 break;
1123:             case 10:
1124:                 return m1090h(obj);
1125:             case 11:
1126:                 return m1089b(obj);
1127:             case 12:
1128:                 return m1091i(obj);
1129:             case 13:
1130:                 return m1092j(obj);
1131:             case 14:
```

## work/decompiled/sources/a10/C0110c.java

Símbolos: InsParserManager, scheduleInsParse

```java
194:                     interfaceC2025l.invoke(c22442d);
195:                 }
196:                 return C18598a0.f67992a;
197:             case 9:
198:                 return AbstractC15284v.m45417d(((Number) ((InterfaceC0767d1) this.f395d).getValue()).intValue(), ((C26558j) this.f394c).f106645b, "animationScale ---------->count:", ",preCount:");
199:             case 10:
200:                 return "firebaseConfig getLinkTypePattern: type=" + ((EnumC13364a) this.f394c) + ", pattern=" + ((String) this.f395d);
201:             case 11:
202:                 return "InsParserManager:: scheduleInsParse: sourceUrl=" + ((String) this.f394c) + ", from=" + ((EnumC20334c) this.f395d);
203:             case 12:
204:                 return "launchApp: " + ((String) this.f394c) + " error! " + ((Exception) this.f395d);
205:             case 13:
206:                 C2178a c2178a = (C2178a) this.f394c;
207:                 InterfaceC0392c interfaceC0392c = (InterfaceC0392c) this.f395d;
208:                 C18609k c18609k = new C18609k(CommonUrlParts.APP_PLATFORM, "Android");
209:                 C18609k c18609k2 = new C18609k("Atlasv-Origin", c2178a.f8035a);
210:                 ((C14014q) interfaceC0392c).getClass();
211:                 String country = Locale.getDefault().getCountry();
212:                 if (country.length() == 0) {
213:                     country = "us";
214:                 }
215:                 return AbstractC19057d0.m50804S(c18609k, c18609k2, new C18609k("Origin-Info-Country", country), new C18609k("Atlasv-Id", AbstractC14510c.m44119C(AbstractC1381t0.m3877k0())));
216:             case 14:
217:                 ((AccessibilityManagerAccessibilityStateChangeListenerC2522o0) this.f394c).m4952e((AccessibilityManager) this.f395d);
218:                 return C18598a0.f67992a;
219:             case 15:
```

## work/decompiled/sources/af/C0394a.java

Símbolos: ins_parser_config_chain, ins_parse

```java
166:                 return AbstractC1977t0.m4470b("upload_parse_error_types", "");
167:             case 19:
168:                 return Boolean.valueOf(C18432d.m50211e().m50215c("enable_fcm_for_big_query"));
169:             case 20:
170:                 return Long.valueOf(C18432d.m50211e().m50217f("ad_preload_delay_seconds"));
171:             case 21:
172:                 return AbstractC1977t0.m4470b("server_secret_key", "DHjIKY5ehldg3nFpV62lKOxSbkehcl3fipHg3YN9Nq9gNjBhRot5Jo1CJnmLq5_zBUlBaInK");
173:             case 22:
174:                 return AbstractC1977t0.m4470b("ins_parser_config_chain", "");
175:             case 23:
176:                 return Boolean.valueOf(C18432d.m50211e().m50215c("is_use_ai_enhance"));
177:             case 24:
178:                 return AbstractC1977t0.m4470b("startup_page_config", "");
179:             case 25:
180:                 try {
181:                     c18610l = (List) AbstractC3519d.m10848b(AbstractC1977t0.m4470b("admob_test_devices", ""), new C1955i0().getType());
182:                 } catch (Throwable th3) {
183:                     c18610l = new C18610l(th3);
184:                 }
185:                 List list2 = c18610l instanceof C18610l ? null : c18610l;
186:                 return list2 == null ? C19085x.f69331b : list2;
187:             case 26:
188:                 return Boolean.valueOf(C18432d.m50211e().m50215c("enable_file_not_found_report"));
189:             case 27:
190:                 try {
191:                     c18610l2 = (List) AbstractC3519d.m10848b(new JSONObject(AbstractC1977t0.m4470b("store_album_devices", "")).optString("device_list"), new C1965n0().getType());
```

## work/decompiled/sources/androidx/compose/runtime/C0805n.java

Símbolos: InsParserManager, downloadUrl

```java
168:                 InterfaceC0767d1 interfaceC0767d1 = (InterfaceC0767d1) this.f3140e;
169:                 interfaceC2025l.invoke(c22037g);
170:                 interfaceC0767d1.setValue(c22037g);
171:                 return C18598a0.f67992a;
172:             case 3:
173:                 String str = (String) this.f3138c;
174:                 String str2 = (String) this.f3139d;
175:                 Object data = ((ParseResponse) this.f3140e).getData();
176:                 StringBuilder sbM56042v = AbstractC23310a.m56042v("InsParserManager:: doOnSuccess: sourceUrl=", str, ", from=", str2, ", postData=");
177:                 sbM56042v.append(data);
178:                 return sbM56042v.toString();
179:             case 4:
180:                 C1645k9 c1645k9 = (C1645k9) this.f3138c;
181:                 InterfaceC23430d0 interfaceC23430d02 = (InterfaceC23430d0) this.f3139d;
182:                 InterfaceC0767d1 interfaceC0767d12 = (InterfaceC0767d1) this.f3140e;
183:                 if (c1645k9.m4154b()) {
184:                     AbstractC23442g0.m56208A(interfaceC23430d02, null, null, new C0417d(c1645k9, continuation, i8), 3);
185:                     interfaceC0767d12.setValue(Boolean.FALSE);
186:                 }
187:                 return C18598a0.f67992a;
188:             case 5:
189:                 C12753m c12753m = (C12753m) this.f3138c;
190:                 UUID uuid = (UUID) this.f3139d;
191:                 C22994i c22994i = (C22994i) this.f3140e;
192:                 c12753m.getClass();
193:                 String string = uuid.toString();
391:                 }
392:                 StringBuilder sbM498r2 = AbstractC0186e.m498r(size3, "[Create] picked from recommend [", str18, "]: ", ", module=");
393:                 sbM498r2.append((Object) uniqueId);
394:                 return sbM498r2.toString();
395:             case 28:
396:                 String str19 = (String) this.f3138c;
397:                 C19322u c19322u = (C19322u) this.f3139d;
398:                 String str20 = (String) this.f3140e;
399:                 StringBuilder sbM56042v6 = AbstractC23310a.m56042v("onDownloadStart:: taskId=", str19, ", taskVO=", c19322u.f70456a.f72526a.f73739b, ", downloadUrl=");
400:                 sbM56042v6.append(str20);
401:                 return sbM56042v6.toString();
402:             default:
403:                 C19551f c19551f = (C19551f) this.f3138c;
404:                 Context context4 = (Context) this.f3139d;
405:                 AbstractC15010b abstractC15010b2 = ((C19553h) ((InterfaceC0767d1) this.f3140e).getValue()).f71134b;
406:                 abstractC15010b2.getClass();
407:                 context4.getClass();
408:                 boolean zM51407j = C19551f.m51407j(context4);
409:                 String str21 = zM51407j ? "request" : "go_settings";
410:                 if (C19551f.m51406f().mo51787e(5)) {
411:                     String strM10880q = null;
412:                     for (AbstractC23015c abstractC23015c : AbstractC23016d.f81303c) {
413:                         if (strM10880q == null && abstractC23015c.mo51787e(5)) {
414:                             strM10880q = AbstractC3534s.m10880q("用户点击确认: canShowRationale=", zM51407j);
415:                         }
416:                         abstractC23015c.m55748g(5, strM10880q, null);
```

## work/decompiled/sources/b20/C1863f.java

Símbolos: InsParserManager, downloadUrl

```java
31:     @Override // b60.InterfaceC2014a
32:     public final Object invoke() {
33:         switch (this.f7135b) {
34:             case 0:
35:                 StringBuilder sbM56042v = AbstractC23310a.m56042v("reportErrorInfo: key: ", this.f7136c, ", url: ", this.f7137d, ", content: ");
36:                 sbM56042v.append(this.f7138e);
37:                 return sbM56042v.toString();
38:             case 1:
39:                 StringBuilder sbM56042v2 = AbstractC23310a.m56042v("InsParserManager:: doOnFailed: sourceUrl=", this.f7136c, ", from=", this.f7137d, ", errorMsg=");
40:                 sbM56042v2.append(this.f7138e);
41:                 return sbM56042v2.toString();
42:             case 2:
43:                 StringBuilder sbM498r = AbstractC0186e.m498r(this.f7137d.length(), "BatchJSHolder::storeCollectList url=", this.f7136c, " len=", " keys=");
44:                 sbM498r.append(this.f7138e);
45:                 return sbM498r.toString();
46:             case 3:
47:                 StringBuilder sbM56042v3 = AbstractC23310a.m56042v("toDownload: fileName=", this.f7136c, ", taskId=", this.f7137d, ", downloadUrl=");
48:                 sbM56042v3.append(this.f7138e);
49:                 return sbM56042v3.toString();
50:             case 4:
51:                 StringBuilder sbM56042v4 = AbstractC23310a.m56042v("toDownload: fileName=", this.f7136c, ", taskId=", this.f7137d, ", downloadUrl=");
52:                 sbM56042v4.append(this.f7138e);
53:                 return sbM56042v4.toString();
54:             default:
55:                 StringBuilder sbM56042v5 = AbstractC23310a.m56042v("parseMultiQualityVideo >> codecs = ", this.f7136c, " [", this.f7137d, "],");
56:                 sbM56042v5.append(this.f7138e);
57:                 return sbM56042v5.toString();
58:         }
59:     }
60: }
```

## work/decompiled/sources/bm/C2231b.java

Símbolos: parse_link_cache, parseLink

```java
14: import com.android.now.appcontext.AppContextHolder;
15: import com.atlasv.android.purchase2.data.repo.ServerReceiptChecker;
16: import com.atlasv.android.ump.js_runner.p084js.QuickJsEngine;
17: import com.google.gson.C5570d;
18: import cz.C12427d;
19: import d20.C12551f;
20: import dk.AbstractC12843h1;
21: import g30.C14055a;
22: import instasaver.instagram.video.downloader.photo.parse.cache.ParseLinkCacheDatabase;
23: import java.text.SimpleDateFormat;
24: import java.util.Locale;
25: import ke.C18283a;
26: import kotlin.jvm.internal.AbstractC18360m;
27: import l50.C18598a0;
28: import l50.C18609k;
29: import m50.AbstractC19057d0;
30: import nf.C20323c;
31: import p1049xu.C25294d;
32: import p517dg.AbstractC12794d;
33: import p517dg.AbstractC12795e;
34: import p517dg.C12791a;
35: import p521dn.EnumC12908a;
36: import p670j$.util.DesugarTimeZone;
37: import p687jh.C17785a;
38: import p687jh.EnumC17792h;
39: import p722kv.C18432d;
125:                 return new C12427d("ad_three_day_value", 3, C14055a.m43346r() * 3);
126:             case 21:
127:                 return new C12427d("ad_week_day_value", 7, C14055a.m43346r() * 7);
128:             case 22:
129:                 return new C12427d("ad_month_day_value", 30, C14055a.m43346r() * 30);
130:             case 23:
131:                 return new C12427d("ad_total_revenue_value", -1, ((Number) C12427d.f48075h.getValue()).floatValue());
132:             case 24:
133:                 C14055a c14055a = ParseLinkCacheDatabase.f58527a;
134:                 AppContextHolder.Companion.getClass();
135:                 Context contextM49995c = C18283a.m49995c();
136:                 ParseLinkCacheDatabase parseLinkCacheDatabase = ParseLinkCacheDatabase.f58528b;
137:                 if (parseLinkCacheDatabase == null) {
138:                     synchronized (c14055a) {
139:                         parseLinkCacheDatabase = ParseLinkCacheDatabase.f58528b;
140:                         if (parseLinkCacheDatabase == null) {
141:                             Context applicationContext = contextM49995c.getApplicationContext();
142:                             applicationContext.getClass();
143:                             C1345h0 c1345h0M3869a0 = AbstractC1381t0.m3869a0(applicationContext, ParseLinkCacheDatabase.class, "parse_link_cache_db");
144:                             c1345h0M3869a0.f4919i = true;
145:                             ParseLinkCacheDatabase parseLinkCacheDatabase2 = (ParseLinkCacheDatabase) c1345h0M3869a0.m3828b();
146:                             ParseLinkCacheDatabase.f58528b = parseLinkCacheDatabase2;
147:                             parseLinkCacheDatabase = parseLinkCacheDatabase2;
148:                         }
149:                     }
150:                 }
151:                 return parseLinkCacheDatabase;
152:             case 25:
153:                 return ((ParseLinkCacheDatabase) C12551f.f48919b.getValue()).mo45713b();
154:             case 26:
155:                 return new C5570d();
156:             case 27:
157:                 Context context = AbstractC12794d.f50004a;
158:                 if (context != null) {
159:                     return new C2689j(context, new C2231b(28));
160:                 }
161:                 AbstractC18360m.m50128j("appContext");
162:                 throw null;
163:             case 28:
164:                 return ((C12791a) AbstractC12795e.f50006a.get(0)).f49998a;
165:             default:
166:                 int[] iArr = AbstractC12843h1.f50237a;
167:                 return C18598a0.f67992a;
168:         }
169:     }
170: }
```

## work/decompiled/sources/gg/C14245e.java

Símbolos: downloadUrl, parseUrl

```java
134:                 builderM52469b.f74013k = new Cache(file, 52428800L);
135:                 builderM52469b.f74006d.add(new C17321a());
136:                 return new OkHttpClient(builderM52469b);
137:             case 9:
138:                 C18613o c18613o = AbstractC17528a.f64124a;
139:                 return "{\n    \"choose\": {\n        \"story\": 5,\n        \"reelpost\": 5\n    },\n    \"candidates\": [\n        {\n            \"name\": \"fsave.io\",\n            \"weight\": 4,\n            \"timeout\": 25,\n            \"supportType\": \"all\"\n        },\n        {\n            \"name\": \"snapx.info\",\n            \"weight\": 4,\n            \"timeout\": 25,\n            \"supportType\": \"all\"\n        },\n        {\n            \"name\": \"snap_Ins\",\n            \"weight\": 4,\n            \"timeout\": 20,\n            \"supportType\": \"all\",\n            \"minVersionCode\": 30857\n        },\n        {\n            \"name\": \"publer.io2\",\n            \"weight\": 1,\n            \"timeout\": 25,\n            \"supportType\": \"all\"\n        },\n        {\n            \"name\": \"mystorysaver.com\",\n            \"weight\": 1,\n            \"timeout\": 25,\n            \"supportType\": \"story\"\n        },\n        {\n            \"name\": \"snapsave.app\",\n            \"weight\": 1,\n            \"timeout\": 25,\n            \"supportType\": \"all\"\n        },\n        {\n            \"name\": \"fastvideosave.net\",\n            \"weight\": 3,\n            \"timeout\": 25,\n            \"supportType\": \"all\"\n        },\n        {\n            \"name\": \"clipssaver\",\n            \"weight\": 3,\n            \"timeout\": 30,\n            \"supportType\": \"all\"\n        },\n        {\n            \"name\": \"oInsReelParser2\",\n            \"weight\": 3,\n            \"timeout\": 25,\n            \"supportType\": \"reelpost\"\n        },\n        {\n            \"name\": \"ummy_spider\",\n            \"weight\": 4,\n            \"timeout\": 25,\n            \"supportType\": \"all\"\n        },\n        {\n            \"name\": \"inflact_downloader\",\n            \"weight\": 4,\n            \"timeout\": 30,\n            \"supportType\": \"all\"\n        },\n        {\n            \"name\": \"iqsaved_downloader\",\n            \"weight\": 4,\n            \"timeout\": 30,\n            \"supportType\": \"all\"\n        },\n        {\n            \"name\": \"igexport\",\n            \"weight\": 4,\n            \"timeout\": 30,\n            \"supportType\": \"story\"\n        }\n    ]\n}";
140:             case 10:
141:                 StringBuilder sb2 = new StringBuilder(136223);
142:                 sb2.append("[\n  {\n    \"name\": \"snapx.info\",\n    \"js\": \"var isAndroid=\\\"undefined\\\"!=typeof inAndroid;function send(e,r,n){if(isAndroid)return fetch(e,n);return require(\\\"sync-request\\\")(r,e,n).getBody().toString()}function base64url(e){let r=require(\\\"crypto-js\\\").enc.Base64.stringify(e);return r=r.replace(/=+$/,\\\"\\\"),r=r.replace(/\\\\+/g,\\\"-\\\"),r=r.replace(/\\\\//g,\\\"_\\\"),r}function buildJwt(e,r,n,t){const i=JSON.stringify(e),o=JSON.stringify(r);if(isAndroid)return generateJwt(i,o,n,t);{const e=require(\\\"crypto-js\\\");let r;\\\"HS256\\\"===n&&(r=\\\"HmacSHA256\\\");const s=base64url(e.enc.Utf8.parse(i))+\\\".\\\"+base64url(e.enc.Utf8.parse(o));return s+\\\".\\\"+base64url(e[r](s,t))}}function logDebug(e,...r){isAndroid?logD(e,r):console.log(e,r)}function logError(e,...r){isAndroid?logE(e,r):console.log(e,r)}function getUrl(){return\\\"undefined\\\"!=typeof inAndroid?\\\"_atlasv_url_\\\":\\\"https://www.instagram.com/reel/DBJbbNqo4VK/?utm_source=ig_web_copy_link\\\"}function escape2Html(e){let r={lt:\\\"<\\\",gt:\\\">\\\",nbsp:\\\" \\\",amp:\\\"&\\\",quot:'\\\"'};return e.replace(/&(lt|gt|nbsp|amp|quot);/gi,(function(e,n){return r[n]}))}function getSnapxInfoParse(){try{const e=getUrl(),r=\\\"https://api.snapx.info/v1/instagram?url=\\\"+encodeURIComponent(e);let n=(new Date).getTime()+6e5;let t,i=send(r,\\\"GET\\\",{method:\\\"GET\\\",headers:{\\\"X-App-Id\\\":\\\"22120300515132\\\",\\\"X-App-Token\\\":buildJwt({alg:\\\"HS256\\\"},{exp:n},\\\"HS256\\\",\\\"S7O1qf3ZRyNLYA\\\")}});if(\\\"\\\"===i)return null;try{t=JSON.parse(i)}catch(e){return JSON.stringify({error:\\\"Snapx.info parse response failed: \\\"+i})}if(0!==t.status_code)return JSON.stringify({error:\\\"Snapx.info error: \\\"+t.message});let o=t.data,s=o.__type;if(\\\"GraphVideo\\\"==s||\\\"GraphImage\\\"==s){let e=o.display_url,r=o.video_url||\\\"\\\",n={parseClient:\\\"spider(snapx.info)\\\",nodes:[{isVideo:\\\"\\\"!==r,mediaUrl:\\\"\\\"!==r?r:e,displayUrl:\\\"\\\"!==e?e:r,itemId:o.id}]},i=o.owner;\\\"undefined\\\"!==i&&null!==i&&(n.userProfile={userName:i.username||\\\"\\\",ownerId:i.id||\\\"\\\",profilePicUrl:i.avatar_url||\\\"\\\"});let s=o.stats;return\\\"undefined\\\"!==s&&null!==s&&(n.basicInfo={starCount:s.like_count||0,commentCount:s.comment_count||0,caption:t.title||\\\"\\\",displayUrl:e}),JSON.stringify(n)}if(\\\"GraphSidecar\\\"==s){let e=o.items,r={parseClient:\\\"spider(snapx.info)\\\",nodes:[]};for(let n=0;n<e.length;n++){let t=e[n],i=t.__type,o=t.id,s=t.display_url||\\\"\\\",l=null;if(\\\"GraphVideo\\\"==i){let e=t.video_url||\\\"\\\";l={isVideo:\\\"\\\"!==e,mediaUrl:\\\"\\\"!==e?e:s,displayUrl:\\\"\\\"!==s?s:e,itemId:o}}else\\\"GraphImage\\\"==i&&(l={isVideo:!1,mediaUrl:s,displayUrl:s,itemId:o});r.nodes.push(l)}return JSON.stringify(r)}return null}catch(e){return logError(\\\"Request Failed\\\",e.stack),e.message+\\\"||\\\"+e.stack}}getSnapxInfoParse();\"\n  },\n  {\n    \"name\": \"fsave.io\",\n    \"js\": \"var isAndroid=\\\"undefined\\\"!=typeof inAndroid;function send(e,t,n){return isAndroid?fetch(e,n):require(\\\"sync-request\\\")(t,e,n).getBody().toString()}function logDebug(e,...t){isAndroid?logD(e,t):console.log(e,t)}function logError(e,...t){isAndroid?logE(e,t):console.log(e,t)}function getUrl(){return\\\"undefined\\\"!=typeof inAndroid&&\\\"undefined\\\"!=typeof atlasJsInput?atlasJsInput:\\\"_atlasv_url_\\\"}function escape2Html(e){let n={lt:\\\"<\\\",gt:\\\">\\\",nbsp:\\\" \\\",amp:\\\"&\\\",quot:'\\\"'};return e.replace(/&(lt|gt|nbsp|amp|quot);/gi,function(e,t){return n[t]})}function makeid(e){let t=\\\"\\\";let n=0;for(;n<e;)t+=\\\"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789\\\".charAt(Math.floor(62*Math.random())),n+=1;return t}function generateBoundary(){return\\\"----WebKitFormBoundary\\\"+makeid(16)}function buildRequestBody(e,t){var n=String.fromCharCode(13)+String.fromCharCode(10),r=\\\"\\\";return r+(\\\"--\\\"+e+n)+('Content-Disposition: form-data; name=\\\"url\\\"'+n+n)+(t+n)+(\\\"--\\\"+e+\\\"--\\\")}function getParamFromUrl(e,t){try{var n=new RegExp(t+\\\"=([^&]+)\\\"),r=e.match(n);if(r&&1<r.length)return r[1]}catch(e){return logError(\\\"Get Param Failed\\\",e.stack),null}}function base64UrlDecodeText(t){try{let e=t;var n=e=(e=e.replace(/-/g,\\\"+\\\")).replace(/_/g,\\\"/\\\");return(isAndroid?base64Decode:atob)(n)}catch(e){return t}}function replaceAllText(e,t,n){return e=String(e||\\\"\\\"),(t=String(t||\\\"\\\"))?e.split(t).join(n):e}function unescapeEvalHtml(e){var t=String.fromCharCode(92),e=replaceAllText(String(e||\\\"\\\"),t+'\\\"','\\\"');return e=replaceAllText(e,t+\\\"/\\\",\\\"/\\\"),e=replaceAllText(e,t+\\\"n\\\",\\\"\\\\n\\\"),replaceAllText(e,t+\\\"t\\\",\\\"\\\\t\\\")}function decodeCacheKey(e){let t=e.split(\\\"=\\\")[0];return t.length%4!=0&&(t+=\\\"==\\\"),base64UrlDecodeText(t)}function isVideoMediaUrl(e){if(!e)return!1;if(e.includes(\\\".jpg\\\")||e.includes(\\\".jpeg\\\")||e.includes(\\\".png\\\")||e.includes(\\\".webp\\\"))return!1;if(e.includes(\\\".mp4\\\"))return!0;var t=getParamFromUrl(e,\\\"token\\\");if(t)try{return base64UrlDecodeText(t.split(\\\".\\\")[1]).includes(\\\".mp4\\\")}catch(t){}return e.includes(\\\".mp4\\\")}function isVideoItem(e,t){return!!e.includes(\\\"icon-dlvideo\\\")||!e.includes(\\\"icon-dlimage\\\")&&isVideoMediaUrl(t)}function parseInsData(e){let r=(e=unescapeEvalHtml(e)).match(/class=\\\"download-items\\\">[\\\\s\\\\S]*?(?=class=\\\"download-items\\\"|$)/g);var a=[];if((r=r&&0!==r.length?r:e.match(/><div\\\\s+class=\\\"download-items\\\">([\\\\s\\\\S]+?)<\\\\/div><\\\\/div>/g))&&0<r.length){var o=/img src=\\\"(.+?)\\\"/,i=/download-items__btn[\\\\s\\\\S]*?href=\\\"(.+?)\\\"/,l=/<a\\\\s+onclick.+?href=\\\"(.+?)\\\"/,s=/href=\\\"(https?:\\\\/\\\\/(?:d\\\\.)?rapidcdn\\\\.app[^\\\"]+)\\\"/;for(let n=0;n<r.length;n++){var c=r[n],d=c.match(o);let e=\\\"\\\";d&&0<d.length&&(e=d[1]);var u,m,d=c.match(i)||c.match(l)||c.match(s);let t=\\\"\\\";d&&0<d.length&&(t=d[1]),(e||t)&&(d=(d=getParamFromUrl(e,\\\"photo\\\")||e)?decodeURIComponent(d):\\\"\\\",u=t||d,m=getParamFromUrl(d,\\\"ig_cache_key\\\")||getParamFromUrl(u,\\\"ig_cache_key\\\"),c=isVideoItem(c,u),a.push({itemId:null!=m?decodeCacheKey(decodeURIComponent(m)):m,displayUrl:d||t,mediaUrl:u,isVideo:c}))}}return a}function getFsaveIoParse(){try{const atlasvUrl=getUrl(),boundary=generateBoundary(),contentType=\\\"multipart/form-data; boundary=\\\"+boundary,formData=buildRequestBody(boundary,atlasvUrl);let response=send(\\\"https://fsave.io/action.php?lang=en\\\",\\\"POST\\\",{method:\\\"POST\\\",headers:{accept:\\\"*/*\\\",\\\"accept-language\\\":\\\"en-US,en;q=0.9\\\",\\\"cache-control\\\":\\\"no-cache\\\",\\\"content-type\\\":contentType,pragma:\\\"no-cache\\\",priority:\\\"u=1, i\\\",\\\"sec-ch-ua\\\":'\\\"Chromium\\\";v=\\\"130\\\", \\\"Google Chrome\\\";v=\\\"130\\\", \\\"Not?A_Brand\\\";v=\\\"99\\\"',\\\"sec-ch-ua-mobile\\\":\\\"?0\\\",\\\"sec-ch-ua-platform\\\":'\\\"macOS\\\"',\\\"sec-fetch-dest\\\":\\\"empty\\\",\\\"sec-fetch-mode\\\":\\\"cors\\\",\\\"sec-fetch-site\\\":\\\"same-origin\\\",Referer:\\\"https://fsave.io/instagram-video-download\\\",\\\"Referrer-Policy\\\":\\\"strict-origin-when-cross-origin\\\"},body:formData});var htmlEvalContent=\\\"\\\";const newResponse=response.replace(/eval/g,\\\"htmlEvalContent=\\\");if(eval(newResponse),\\\"\\\"===htmlEvalContent)return null;const insItems=parseInsData(htmlEvalContent);if(0===insItems.length)return null;let insData={parseClient:\\\"spider(fsave.io)\\\",nodes:insItems};return JSON.stringify(insData)}catch(e){return logError(\\\"Request Failed\\\",e.stack),e.message+\\\"||\\\"+e.stack}}getFsaveIoParse();\"\n  },\n  {\n    \"name\": \"oInsReelParser2\",\n    \"js\": \"function runInstagramShortcodeGraphqlParse(){\\\"use strict\\\";var a=\\\"https://www.instagram.com/graphql/query\\\",u=\\\"https://www.instagram.com/\\\",c=[\\\"10015901848480474\\\",\\\"8845758582119845\\\",\\\"26130443479876713\\\"],i=\\\"936619743392459\\\",d=\\\"567067343352427\\\",l=\\\"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36\\\",f=\\\"Instagram 323.0.0.35.65 Android (33/13; 420dpi; 1080x2400; Google; Pixel 7; panther; google; en_US; 588138747)\\\";function p(){\\\"undefined\\\"!=typeof logE&&logE.apply(null,arguments)}function m(e){return String(e||\\\"\\\").replace(/^\\\\s+|\\\\s+$/g,\\\"\\\")}function g(e){try{return JSON.parse(String(e||\\\"\\\"))}catch(e){return null}}function h(e,t,r,n){var a,i,n={method:e,headers:n||{}};r&&(n.body=r);try{return\\\"undefined\\\"!=typeof fetch2?(a=fetch2(e,t,n),{url:(i=JSON.parse(a)).url||t,statusCode:Number(i.statusCode||0),headers:function(e){if(!e)return{};if(\\\"object\\\"==typeof e)return e;try{return JSON.parse(String(e))||{}}catch(e){return{}}}(i.headers),body:i.body||\\\"\\\"}):{url:t,statusCode:0,headers:{},body:fetch(t,n)}}catch(e){return p(\\\"instagram shortcode request failed:\\\",e&&e.message,e&&e.stack),null}}function _(e){for(var t=function(e){if(!e)return[];if(\\\"number\\\"==typeof e.length&&\\\"string\\\"!=typeof e)return e;for(var t,r,n=String(e||\\\"\\\"),a=[],i=0,o=0;o<n.length;o++)\\\",\\\"===n.charAt(o)&&(t=(r=n.slice(o+1)).indexOf(\\\"=\\\"),r=r.indexOf(\\\";\\\"),0<t)&&(r<0||t<r)&&(a.push(n.slice(i,o)),i=o+1);return a.push(n.slice(i)),a}(function(e,t){if(e){var r,n=String(t||\\\"\\\").toLowerCase();for(r in e)if(Object.prototype.hasOwnProperty.call(e,r)&&String(r).toLowerCase()===n)return e[r]}return\\\"\\\"}(e,\\\"set-cookie\\\")),r=[],n=0;n<t.length;n++){var a=String(t[n]||\\\"\\\").split(\\\";\\\")[0];0<a.indexOf(\\\"=\\\")&&r.push(m(a))}return r.join(\\\"; \\\")}function v(e,t){for(var r=String(e||\\\"\\\").split(\\\";\\\"),n=0;n<r.length;n++){var a=m(r[n]);if(0===a.indexOf(t+\\\"=\\\"))return a.slice(t.length+1)}return\\\"\\\"}function e(e){e=m(e);t=e;for(var t,r,n,a,i,o=((i=0<=(i=(t=String(t||\\\"\\\")).indexOf(\\\"://\\\"))?t.indexOf(\\\"/\\\",i+3):t.indexOf(\\\"/\\\"))<0?\\\"/\\\"+t:(r=t.length,n=t.indexOf(\\\"?\\\",i),a=t.indexOf(\\\"#\\\",i),0<=n&&n<r&&(r=n),t.slice(i,r=0<=a&&a<r?a:r))).split(\\\"/\\\"),s=0;s<o.length-1;s++){var u=o[s].toLowerCase();if(\\\"p\\\"===u||\\\"tv\\\"===u||\\\"reel\\\"===u||\\\"reels\\\"===u)return o[s+1]||\\\"\\\"}return e.replace(/^\\\\/+|\\\\/+$/g,\\\"\\\")}function y(e){for(var t=String(e||\\\"\\\");t.length<12;)t=\\\"A\\\"+t;for(var r=function(e){for(var t,r=String(e||\\\"\\\"),n=[],a=0,i=0,o=0;o<r.length;o++){t=r.charAt(o),s=void 0;var s=65<=(s=t.charCodeAt(0))&&s<=90?s-65:97<=s&&s<=122?s-97+26:48<=s&&s<=57?s-48+52:\\\"-\\\"===t?62:\\\"_\\\"===t?63:-1;if(!(s<0))for(a=a<<6|s,i+=6;8<=i;)n.push(a>>(i-=8)&255)}return n}(t),n=\\\"0\\\",a=0;a<r.length;a++)n=function(e,t,r){for(var n=r,a=\\\"\\\",i=e.length-1;0<=i;i--)var o=Number(e.charAt(i))*t+n,a=String(o%10)+a,n=Math.floor(o/10);for(;0<n;)a=String(n%10)+a,n=Math.floor(n/10);return(a=a.replace(/^0+/,\\\"\\\"))||\\\"0\\\"}(n,256,r[a]);return n}function w(e,t,r){var n={accept:\\\"*/*\\\",\\\"accept-language\\\":\\\"en-GB,en;q=0.9\\\",\\\"cache-control\\\":\\\"no-cache\\\",\\\"content-type\\\":\\\"application/x-www-form-urlencoded\\\",origin:\\\"https://www.instagram.com\\\",referer:\\\"https://www.instagram.com/reel/\\\"+e+\\\"/\\\",\\\"sec-fetch-mode\\\":\\\"cors\\\",\\\"sec-fetch-site\\\":\\\"same-origin\\\",\\\"user-agent\\\":l,\\\"x-asbd-id\\\":\\\"198387\\\",\\\"x-ig-app-id\\\":i,\\\"x-ig-www-claim\\\":\\\"0\\\",\\\"x-requested-with\\\":\\\"XMLHttpRequest\\\"},e=(r&&(r=v(n.cookie=r,\\\"csrftoken\\\"))&&(n[\\\"x-csrftoken\\\"]=r),function(e){var t,r=[];for(t in e)Object.prototype.hasOwnProperty.call(e,t)&&r.push(encodeURIComponent(t)+\\\"=\\\"+encodeURIComponent(String(e[t])));return r.join(\\\"&\\\")}({doc_id:t,variables:(r=e,\\\"8845758582119845\\\"===t?JSON.stringify({shortcode:r,child_comment_count:3,fetch_comment_count:40,parent_comment_count:24,has_threaded_comments:!0}):JSON.stringify({shortcode:r}))})),r=h(\\\"POST\\\",a,e,n);return{docId:t,status:r?r.statusCode:0,json:r?g(r.body):null,text:r?r.body:\\\"\\\"}}function x(e){return e&&\\\"number\\\"==typeof e.length&&0<e.length?e[0]:null}function S(e){var t=e&&e.data,r=t&&t.xdt_api__v1__media__shortcode__web_info,r=r&&x(r.items);return r?{source:\\\"xdt_api__v1__media__shortcode__web_info.items[0]\\\",media:r}:(r=t&&t.xdt_shortcode_media)?{source:\\\"xdt_shortcode_media\\\",media:r}:(t=e&&x(e.items))?{source:\\\"items[0]\\\",media:t}:{source:\\\"\\\",media:null}}function b(e){var t=e&&e.image_versions2,t=t&&x(t.candidates);return t&&t.url||e&&e.display_url||e&&e.display_uri||e&&e.thumbnail_src||\\\"\\\"}function k(e,t){var r,n,a;return e&&(r=b(e),(a=(n=!!(a=(a=(n=e)&&x(n.video_versions))&&a.url||n&&n.video_url||n&&n.url||\\\"\\\")||2===Number(e.media_type||0)||!0===e.is_video)?a:r)||r)?{isVideo:n,mediaUrl:a||\\\"\\\",displayUrl:r||\\\"\\\",thumbnailUrl:r||\\\"\\\",itemId:String(e.id||e.pk||e.code||e.shortcode||t),duration:Number(e.video_duration||0),isSilent:!1===e.has_audio?1:0}:null}function O(e,t){for(var r,n,a=function(e){if(!e)return[];if(e.carousel_media&&e.carousel_media.length)return e.carousel_media;var t=e.edge_sidecar_to_children,r=t&&t.edges;if(r&&r.length){for(var n=[],a=0;a<r.length;a++)r[a]&&r[a].node&&n.push(r[a].node);return n}return[e]}(e),i=[],o=0;o<a.length;o++){var s=k(a[o],o);s&&i.push(s)}return i.length?(r=e.user||e.owner||{},n=b(e)||i[0].displayUrl,{parseClient:\\\"quickjs(instagram-shortcode-graphql)\\\",source:t||\\\"\\\",basicInfo:{id:String(e.id||e.pk||\\\"\\\"),displayUrl:n||\\\"\\\",takenAtTimestampInSeconds:Number(e.taken_at||e.taken_at_timestamp||0),caption:(t=e)?(n=t.caption)&&n.text?n.text:(t=x((n=t.edge_media_to_caption)&&n.edges))&&t.node&&t.node.text?t.node.text:\\\"\\\":\\\"\\\",commentCount:Number(e.comment_count||e.edge_media_to_comment&&e.edge_media_to_comment.count||-1),starCount:Number(e.like_count||e.edge_liked_by&&e.edge_liked_by.count||e.edge_media_preview_like&&e.edge_media_preview_like.count||-1)},userProfile:{profilePicUrl:(n=(n=r)||{}).profile_pic_url||\\\"\\\",userName:n.username||\\\"\\\",fullName:n.full_name||\\\"\\\",ownerId:String(n.pk||n.id||\\\"\\\"),isPrivate:!!n.is_private},nodes:i}):null}function t(e){for(var t=\\\"undefined\\\"!=typeof atlasInstagramCookie&&atlasInstagramCookie?String(atlasInstagramCookie):(i=h(\\\"GET\\\",u,\\\"\\\",{accept:\\\"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8\\\",\\\"accept-language\\\":\\\"en-GB,en;q=0.9\\\",\\\"user-agent\\\":l}))?_(i.headers):\\\"\\\",r=0;r<c.length;r++){var n=w(e,c[r],t),a=S(n.json);if(200<=n.status&&n.status<300&&a.media){a=O(a.media,a.source);if(a)return JSON.stringify(a)}!function(){\\\"undefined\\\"!=typeof logD&&logD.apply(null,arguments)}(\\\"instagram graphql doc failed:\\\",c[r],n.status)}i=t,s=y(o=e),o={accept:\\\"*/*\\\",\\\"accept-language\\\":\\\"en-US\\\",\\\"content-type\\\":\\\"application/x-www-form-urlencoded; charset=UTF-8\\\",origin:\\\"https://www.instagram.com\\\",referer:\\\"https://www.instagram.com/reel/\\\"+o+\\\"/\\\",\\\"user-agent\\\":f,\\\"x-ig-app-id\\\":d},i&&(i=v(o.cookie=i,\\\"csrftoken\\\"))&&(o[\\\"x-csrftoken\\\"]=i),i=h(\\\"GET\\\",\\\"https://i.instagram.com/api/v1/media/\\\"+s+\\\"/info/\\\",\\\"\\\",o);var i,o={docId:\\\"media-info:\\\"+s,status:i?i.statusCode:0,json:i?g(i.body):null,text:i?i.body:\\\"\\\"},s=S(o.json);if(200<=o.status&&o.status<300&&s.media){s=O(s.media,s.source);if(s)return JSON.stringify(s)}return p(\\\"instagram shortcode graphql produced no data:\\\",e,o.status),\\\"\\\"}var r=\\\"undefined\\\"!=typeof inAndroid&&\\\"undefined\\\"!=typeof atlasJsInput?atlasJsInput:\\\"_atlasv_url_\\\";try{var n=e(r);return n&&\\\"_atlasv_url_\\\"!==n?t(n):\\\"\\\"}catch(e){return p(\\\"instagram shortcode graphql parse failed:\\\",e&&e.message,e&&e.stack),\\\"\\\"}}runInstagramShortcodeGraphqlParse();\"\n  },\n  {\n    \"name\": \"publer.io2\",\n    \"js\": \"function escape2Html(e){var t={lt:\\\"<\\\",gt:\\\">\\\",nbsp:\\\" \\\",amp:\\\"&\\\",quot:'\\\"'};return e.replace(/&(lt|gt|nbsp|amp|quot);/gi,(function(e,r){return t[r]}))}function trimInvalidUrlChar(e){return escape2Html(e).replace(/\\\\\\\\/g,\\\"\\\").replace(/\\\\\\\\\\\\//g,\\\"/\\\").replace(/\\\\//g,\\\"/\\\")}function sendRequest(e,t,r=null,s={}){const n={accept:\\\"application/json, text/plain, */*\\\",\\\"user-agent\\\":\\\"PublerApp\\\"};try{const l={method:e,headers:{...n,...s},...\\\"POST\\\"===e&&r&&{body:r}};let u=\\\"\\\";if(\\\"undefined\\\"!=typeof fetch2){u=fetch2(e,t,l);const r=JSON.parse(u);return{url:r.url,statusCode:r.statusCode,headers:JSON.parse(r.headers)||{},body:r.body}}return u=fetch(t,l),{url:t,statusCode:0,headers:{},body:u}}catch(e){return logE(\\\"mockBrowserRequest failed:\\\",e?.message,e?.stack),null}}function getUrl(){return\\\"undefined\\\"!=typeof inAndroid?\\\"_atlasv_url_\\\":\\\"https://www.instagram.com/stories/kayan.c/3551063564347842566/\\\"}function getUserName(e){const t=e.indexOf(\\\"/stories/\\\");if(-1!==t){let r=e.indexOf(\\\"/?\\\");if(-1===r&&(r=e.indexOf(\\\"?\\\")),-1!==r){const s=e.substring(t+9,r).split(\\\"/\\\");if(s.length>1)return s[0]}else{const r=e.substring(t+9).split(\\\"/\\\");if(r.length>1)return r[0]}}return null}function requestPublerIoParseTask(e){let t=JSON.stringify({macOS:!1,url:e}),r=sendRequest(\\\"POST\\\",\\\"https://app.publer.com/tools/media\\\",t,{\\\"content-type\\\":\\\"application/json\\\",\\\"content-length\\\":t.length});return logD(\\\"requestPublerIoParseTask response:\\\",JSON.stringify(r)),r&&r.body?JSON.parse(r.body).job_id:null}function queryPublerIoTaskResult(e,t){let r=sendRequest(\\\"GET\\\",\\\"https://app.publer.com/api/v1/job_status/\\\"+e,null,t?{\\\"if-none-match\\\":t}:{});return logD(\\\"queryPublerIoTaskResult response:\\\",JSON.stringify(r)),r&&r.body?{eTag:\\\"\\\",result:JSON.parse(r.body)}:{eTag:\\\"\\\",result:null}}function gotoSleep(e){const t=(new Date).getTime();for(;(new Date).getTime()-t<e;);}function getPublerIoParseResult(){try{const e=getUrl();let t=requestPublerIoParseTask(e);if(!t)return null;let r=null,s=\\\"\\\";for(let e=0;e<8&&(({eTag:s,result:r}=queryPublerIoTaskResult(t,s)),\\\"working\\\"===r?.status?.toLowerCase());e++)gotoSleep(2800);let n=r.payload;if(!n||0===n?.length)return null;let l=n.length,u={parseClient:\\\"Publer.io2\\\",nodes:[]};for(let e=0;e<l;e++){let t=n[e],r=t.path,s=t.thumbnail,l=t.type,o=trimInvalidUrlChar(r),a={isVideo:\\\"video\\\"==l,mediaUrl:o,displayUrl:s||o};u.nodes.push(a)}return 0===u.nodes.length?null:(u.basicInfo={displayUrl:u.nodes[0]?.displayUrl},u.userProfile={username:getUserName(e)},JSON.stringify(u))}catch(e){return logE(\\\"Request Failed\\\",e.message),\\\"\\\"}}getPublerIoParseResult();\"\n  },\n  {\n    \"name\": \"clipssaver\",\n    \"js\": \"function runClipssaverDownloaderParse(){\\\"use strict\\\";var e,a=\\\"https://clipssaver.com\\\",t=a+\\\"/api/instagram\\\",l=t+\\\"/instagramDownloader/download-post\\\",o=t+\\\"/instagramDownloader/stories\\\",d=\\\"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36\\\";function s(){\\\"undefined\\\"!=typeof logE&&logE.apply(null,arguments)}function c(){\\\"undefined\\\"!=typeof logE&&logE.apply(null,arguments)}function i(e){e=String(e||\\\"\\\").charCodeAt(0);return 32===e||9===e||10===e||12===e||13===e}function n(e){for(var t=String(null==e?\\\"\\\":e),r=0,n=t.length;r<n&&i(t.charAt(r));)r++;for(;r<n&&i(t.charAt(n-1));)n--;return t.slice(r,n)}function r(e,t){var r,n,t=JSON.stringify(t||{}),t=(c(\\\"clipssaver request start:\\\",e,t.slice(0,200)),{method:\\\"POST\\\",headers:function(e){var t,r={accept:\\\"application/json\\\",\\\"accept-language\\\":\\\"en-US,en;q=0.9\\\",\\\"cache-control\\\":\\\"no-cache\\\",\\\"content-type\\\":\\\"application/json\\\",origin:a,pragma:\\\"no-cache\\\",referer:a+\\\"/\\\",\\\"user-agent\\\":d};for(t in e)Object.prototype.hasOwnProperty.call(e,t)&&(r[t]=e[t]);return r}({}),body:t});try{return\\\"undefined\\\"!=typeof fetch2?(c(\\\"clipssaver fetch2 raw length:\\\",(r=fetch2(\\\"POST\\\",e,t))?String(r).length:0),c(\\\"clipssaver response meta:\\\",(n=JSON.parse(r)).url||e,n.statusCode,n.body?String(n.body).length:0,n.body?String(n.body).slice(0,200):\\\"\\\"),{url:n.url||e,statusCode:n.statusCode,headers:function(e){if(!e)return{};if(\\\"object\\\"==typeof e)return e;try{return JSON.parse(String(e))||{}}catch(e){return{}}}(n.headers),body:n.body}):{url:e,statusCode:0,headers:{},body:fetch(e,t)}}catch(e){return s(\\\"clipssaver request failed:\\\",e&&e.message,e&&e.stack),null}}function u(e){return n((e=String(e||\\\"\\\"),t=\\\"&amp;\\\",r=\\\"&\\\",e=String(e||\\\"\\\"),(t=String(t||\\\"\\\"))?e.split(t).join(r):e));var t,r}function p(e){var t,r,e=n(e);return 0!==e.indexOf(\\\"http://\\\")&&0!==e.indexOf(\\\"https://\\\")?\\\"@\\\"===e.charAt(0)?e.slice(1):e:(r=\\\"instagram.com/stories/\\\",(t=String(e||\\\"\\\").toLowerCase().indexOf(r))<0?\\\"\\\":0<=(e=(r=0<=(r=e.indexOf(\\\"/\\\",t=t+r.length))?e.slice(t,r):e.slice(t)).indexOf(\\\"?\\\"))?r.slice(0,e):r)}function f(e){for(var t=String(e||\\\"\\\").split(\\\"-\\\").join(\\\"+\\\").split(\\\"_\\\").join(\\\"/\\\"),r=[],n=0,s=0,i=0;i<t.length;i++){var a=t.charAt(i);if(\\\"=\\\"===a)break;a=a,o=void 0;var o=65<=(o=String(a||\\\"\\\").charCodeAt(0))&&o<=90?o-65:97<=o&&o<=122?o-71:48<=o&&o<=57?o+4:\\\"+\\\"===a?62:\\\"/\\\"===a?63:-1;o<0||(n=n<<6|o,8<=(s+=6)&&r.push(n>>(s-=8)&255))}for(var l=r,d=\\\"\\\",c=0;c<l.length;){var u=l[c++];u<128?d+=String.fromCharCode(u):u<224&&c<l.length?d+=String.fromCharCode((31&u)<<6|63&l[c++]):c+1<l.length&&(d+=String.fromCharCode((15&u)<<12|(63&l[c++])<<6|63&l[c++]))}return d}function g(e){var e=u(e),t=function(e,t){var e=String(e||\\\"\\\"),t=t+\\\"=\\\",r=e.indexOf(t);if(r<0)return\\\"\\\";t=0<=(t=e.indexOf(\\\"&\\\",r+=t.length))?e.slice(r,t):e.slice(r);try{return decodeURIComponent(t)}catch(e){return t}}(e,\\\"src\\\");return t&&f(t)||e}function m(e){return e&&\\\"object\\\"==typeof e?u(e.display_url||e.displayUrl||e.thumbnail_src||e.thumbnailUrl||e.thumbnail_url||e.image||e.url||\\\"\\\"):\\\"\\\"}function y(e,t,r){var n=!(!(n=e)||\\\"object\\\"!=typeof n)&&(!0===n.is_video||!0===n.isVideo||2===n.mediaType||2===n.media_type||/video/i.test(String(n.__typename||n.type||\\\"\\\"))),s=(s=e)&&\\\"object\\\"==typeof s?u(s.video_url||s.videoUrl||s.downloadUrl||s.download_url||s.url||\\\"\\\"):\\\"\\\",i=m(e),s=n?s||i:i||s;return s?(c(\\\"clipssaver create node:\\\",r,t,n?\\\"video\\\":\\\"image\\\",String(s).slice(0,160),i?String(i).slice(0,120):\\\"\\\"),{isVideo:n,itemId:String(e.id||e.pk||e.shortcode||t),mediaUrl:s,displayUrl:i,downloadUrl:s,originalUrl:g(s),originalDisplayUrl:g(i),label:n?\\\"Download Video\\\":\\\"Download Photo\\\",downloadHeader:JSON.stringify({Referer:a+\\\"/\\\",\\\"User-Agent\\\":d})}):(c(\\\"clipssaver skip empty media node:\\\",r,t,e&&\\\"object\\\"==typeof e?String(e.id||e.pk||e.shortcode||\\\"\\\"):\\\"\\\"),null)}function h(e){return{parseClient:\\\"clipssaver.com\\\",source:e||\\\"\\\",basicInfo:{displayUrl:\\\"\\\",caption:\\\"\\\",takenAtTimestampInSeconds:0,commentCount:-1,starCount:-1},userProfile:{userName:\\\"\\\",fullName:\\\"\\\",profilePicUrl:\\\"\\\",ownerId:\\\"\\\"},nodes:[]}}function v(e,t,r){var e=e&&e.data?e.data:{},n=e.post||e.reel||e.media||e,s=function(e){var t=[],r=e&&e.edge_sidecar_to_children&&e.edge_sidecar_to_children.edges;if(r instanceof Array&&r.length)for(var n=0;n<r.length;n++)r[n]&&r[n].node&&t.push(r[n].node);else e&&t.push(e);return t}(n),i=(c(\\\"clipssaver normalize post:\\\",r,\\\"dataKeys=\\\"+(e?Object.keys(e).join(\\\",\\\"):\\\"\\\"),\\\"postKeys=\\\"+(n?Object.keys(n).slice(0,20).join(\\\",\\\"):\\\"\\\"),\\\"rawItems=\\\"+s.length),h(l));i.basicInfo.displayUrl=m(n),i.basicInfo.caption=function e(t){if(t){if(\\\"string\\\"==typeof t)return t;if(t instanceof Array)return e(t[0]);if(\\\"object\\\"==typeof t){if(\\\"string\\\"==typeof t.text)return t.text;if(t.edges instanceof Array&&t.edges[0])return e(t.edges[0].node||t.edges[0])}}return\\\"\\\"}(n&&n.edge_media_to_caption),i.basicInfo.takenAtTimestampInSeconds=n&&n.taken_at_timestamp?n.taken_at_timestamp:0,i.basicInfo.commentCount=n&&n.edge_media_to_comment&&null!=n.edge_media_to_comment.count?n.edge_media_to_comment.count:-1,i.basicInfo.starCount=n&&n.edge_media_preview_like&&null!=n.edge_media_preview_like.count?n.edge_media_preview_like.count:-1,i.userProfile.userName=n&&n.owner&&n.owner.username?n.owner.username:\\\"\\\",i.userProfile.fullName=n&&n.owner&&n.owner.full_name?n.owner.full_name:\\\"\\\",i.userProfile.profilePicUrl=n&&n.owner&&n.owner.profile_pic_url?n.owner.profile_pic_url:\\\"\\\",i.userProfile.ownerId=n&&n.owner&&n.owner.id?n.owner.id:\\\"\\\";for(var a=0;a<s.length;a++){var o=y(s[a],i.nodes.length,r);o&&(!i.basicInfo.displayUrl&&o.displayUrl&&(i.basicInfo.displayUrl=o.displayUrl),i.nodes.push(o))}return c(\\\"clipssaver normalize post result:\\\",r,\\\"nodes=\\\"+i.nodes.length,\\\"display=\\\"+String(i.basicInfo.displayUrl).slice(0,160)),i}t=\\\"undefined\\\"!=typeof inAndroid&&\\\"undefined\\\"!=typeof atlasJsInput?atlasJsInput:\\\"_atlasv_url_\\\";try{if(c(\\\"clipssaver parse input:\\\",t=n(t)),!t)return c(\\\"clipssaver return empty: missing target\\\"),\\\"\\\";e=t,e=String(e||\\\"\\\");var _,b,S,w,k=/instagram\\\\.com\\\\/stories\\\\//i.test(e)||0!==e.indexOf(\\\"http://\\\")&&0!==e.indexOf(\\\"https://\\\")&&\\\"\\\"!==n(e).charAt(0)?\\\"story\\\":/instagram\\\\.com\\\\/reel\\\\//i.test(e)?\\\"reel\\\":\\\"post\\\";if(c(\\\"clipssaver detected type:\\\",k),\\\"story\\\"==k){var C=p(t);if(c(\\\"clipssaver story username:\\\",C),!C)return c(\\\"clipssaver return empty: missing story username\\\"),\\\"\\\";_=r(o,{username:C})}else _=r(l,{url:t});return _&&_.body?(c(\\\"clipssaver response body before parse:\\\",\\\"status=\\\"+_.statusCode,String(_.body).slice(0,300)),400<=_.statusCode?(s(\\\"clipssaver request failed:\\\",_.statusCode,String(_.body).slice(0,200)),\\\"\\\"):(c(\\\"clipssaver json parsed:\\\",(b=function(e){try{return JSON.parse(String(e||\\\"\\\"))}catch(e){return null}}(_.body))?Object.keys(b).join(\\\",\\\"):\\\"null\\\",b&&b.status?\\\"status=\\\"+b.status:\\\"\\\"),b&&\\\"success\\\"===b.status?(S=\\\"story\\\"==k?function(e,t){var r=e&&e.data&&e.data.stories instanceof Array?e.data.stories:[],n=(c(\\\"clipssaver normalize story:\\\",\\\"username=\\\"+p(t),\\\"storyCount=\\\"+r.length,\\\"dataKeys=\\\"+(e&&e.data?Object.keys(e.data).join(\\\",\\\"):\\\"\\\")),h(o));n.userProfile.userName=p(t);for(var s=0;s<r.length;s++){var i=y(r[s],n.nodes.length,\\\"story\\\");i&&(!n.basicInfo.displayUrl&&i.displayUrl&&(n.basicInfo.displayUrl=i.displayUrl),!n.basicInfo.takenAtTimestampInSeconds&&(r[s].takenAt||r[s].taken_at_timestamp||r[s].taken_at)&&(n.basicInfo.takenAtTimestampInSeconds=r[s].takenAt||r[s].taken_at_timestamp||r[s].taken_at),n.nodes.push(i))}return c(\\\"clipssaver normalize story result:\\\",\\\"nodes=\\\"+n.nodes.length,n.nodes[0]?String(n.nodes[0].downloadUrl).slice(0,160):\\\"\\\"),n}(b,t):v(b,0,k)).nodes&&0!==S.nodes.length?(w=JSON.stringify(S),c(\\\"clipssaver return success:\\\",\\\"type=\\\"+k,\\\"nodes=\\\"+S.nodes.length,\\\"first=\\\"+(S.nodes[0]?String(S.nodes[0].downloadUrl).slice(0,160):\\\"\\\"),\\\"outputLength=\\\"+w.length),w):(c(\\\"clipssaver return empty: normalized nodes empty\\\",k),\\\"\\\"):(s(\\\"clipssaver response failed:\\\",String(_.body).slice(0,200)),\\\"\\\"))):(c(\\\"clipssaver return empty: missing response body\\\",_?_.statusCode:\\\"no-response\\\"),\\\"\\\")}catch(e){return s(\\\"clipssaver parse failed:\\\",e&&e.message,e&&e.stack),\\\"\\\"}}runClipssaverDownloaderParse();\"\n  },\n  {\n    \"name\": \"mystorysaver.com\",\n    \"js\": \"function sendRequest(e,t,r=null,s={}){const n={\\\"user-agent\\\":\\\"okhttp/4.11.0\\\"};try{const o={method:e,headers:{...n,...s},...\\\"POST\\\"===e&&r&&{body:r}};let a=\\\"\\\";if(\\\"undefined\\\"!=typeof fetch2){a=fetch2(e,t,o);const r=JSON.parse(a);return{url:r.url,statusCode:r.statusCode,headers:JSON.parse(r.headers)||{},body:r.body}}return a=fetch(t,o),{url:t,statusCode:0,headers:{},body:a}}catch(e){return logE(\\\"mockBrowserRequest failed:\\\",e?.message,e?.stack),null}}function getUrl(){return\\\"function\\\"==typeof getInputUrl?getInputUrl():\\\"_atlasv_url_\\\"}function getParamFromUrl(e,t){try{const r=new RegExp(t+\\\"=([^&]+)\\\"),s=e.match(r);if(s&&s.length>1)return s[1]}catch(e){return logError(\\\"Get Param Failed\\\",e.stack),null}}function decodeCacheKey(e){let t=e.split(\\\"=\\\")[0];return t.length%4!=0&&(t+=\\\"==\\\"),base64Decode(t)}function getMediaIdFromUrl(e){if(!e)return null;let t=getParamFromUrl(e,\\\"ig_cache_key\\\");return t?decodeCacheKey(decodeURIComponent(t)):null}function getRedirectUrl(e,t=4){if(!e?.includes(\\\"/share/\\\")||t<=0)return e;try{const r=sendRequest(\\\"HEAD\\\",e),s=r?.headers?.location;return s?getRedirectUrl(s,t-1):e}catch(t){return logE(\\\"getRedirectUrl failed:\\\",t?.message),e}}function getMystorysaverComParseData(e){const t=sendRequest(\\\"GET\\\",\\\"https://mystorysaver.com/api/get-medias?input=\\\"+encodeURIComponent(e));if(200!==t?.statusCode)return null;const r=JSON.parse(t.body);let s=[];for(const e of r){let t=e.type,r=e.image,n=e.download_url,o=base64Decode(r.split(\\\"?\\\")[1]),a={isVideo:\\\"video\\\"===t,mediaUrl:base64Decode(getParamFromUrl(n,\\\"url\\\")),displayUrl:o,itemId:getMediaIdFromUrl(o)};s.push(a)}return{parseClient:\\\"mystorysaver.com\\\",nodes:s,basicInfo:{displayUrl:s[0]?.displayUrl||\\\"\\\"}}}function getMystorysaverComParseResult(e){try{if(e.includes(\\\"/stories/\\\")&&!e.includes(\\\"/highlights/\\\")){const t=getMystorysaverComParseData(getRedirectUrl(e));return t?JSON.stringify(t):\\\"\\\"}return\\\"\\\"}catch(e){return logE(\\\"get mystorysaver com parse failed:\\\",e?.message,e?.stack),\\\"\\\"}}function main(e=getUrl()){return getMystorysaverComParseResult(e)}main();\"\n  },\n  {\n    \"name\": \"snapsave.app\",\n    \"js\": \"function runSnapsaveAppParse(){\\\"use strict\\\";var ORIGIN=\\\"https://snapsave.app\\\",HOME_URL=ORIGIN+\\\"/\\\",ACTION_URL=ORIGIN+\\\"/action.php?lang=en\\\",USER_AGENT=\\\"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36\\\";function logError(){\\\"undefined\\\"!=typeof logE&&logE.apply(null,arguments)}function logDebug(){\\\"undefined\\\"!=typeof logD&&logD.apply(null,arguments)}function getUrl(){return\\\"undefined\\\"!=typeof inAndroid&&\\\"undefined\\\"!=typeof atlasJsInput?atlasJsInput:\\\"_atlasv_url_\\\"}function isSpace(e){e=String(e||\\\"\\\").charCodeAt(0);return 32===e||9===e||10===e||12===e||13===e}function trim(e){for(var t=String(null==e?\\\"\\\":e),n=0,r=t.length;n<r&&isSpace(t.charAt(n));)n++;for(;n<r&&isSpace(t.charAt(r-1));)r--;return t.slice(n,r)}function replaceAllText(e,t,n){e=String(e||\\\"\\\"),t=String(t||\\\"\\\");return t?e.split(t).join(n):e}function lower(e){return String(e||\\\"\\\").toLowerCase()}function mergeHeaders(e,t){var n,r={};for(n in e)Object.prototype.hasOwnProperty.call(e,n)&&(r[n]=e[n]);for(n in t)Object.prototype.hasOwnProperty.call(t,n)&&(r[n]=t[n]);return r}function parseHeaders(e){if(!e)return{};if(\\\"object\\\"==typeof e)return e;try{return JSON.parse(String(e))||{}}catch(e){return{}}}function sendRequest(e,t,n,r){var a,i,r={method:e,headers:mergeHeaders({accept:\\\"*/*\\\",\\\"accept-language\\\":\\\"en-US,en;q=0.9\\\",\\\"cache-control\\\":\\\"no-cache\\\",origin:ORIGIN,pragma:\\\"no-cache\\\",referer:HOME_URL,\\\"user-agent\\\":USER_AGENT},r||{}),redirect:\\\"follow\\\",followRedirects:!0};n&&(r.body=n);try{return\\\"undefined\\\"!=typeof fetch2?(a=fetch2(e,t,r),{url:(i=JSON.parse(a)).url||t,statusCode:i.statusCode,headers:parseHeaders(i.headers),body:i.body}):{url:t,statusCode:0,headers:{},body:fetch(t,r)}}catch(e){return logError(\\\"snapsave.app request failed:\\\",e&&e.message,e&&e.stack),null}}function buildMultipartBody(e,t,n){return\\\"--\\\"+n+'\\\\r\\\\nContent-Disposition: form-data; name=\\\"'+e+'\\\"\\\\r\\\\n\\\\r\\\\n'+String(t||\\\"\\\")+\\\"\\\\r\\\\n--\\\"+n+\\\"--\\\\r\\\\n\\\"}function decodeHtml(e){for(var t=String(e||\\\"\\\"),e=String.fromCharCode(92),n=String.fromCharCode(34),r=[[e+\\\"u0026\\\",\\\"&\\\"],[e+\\\"/\\\",\\\"/\\\"],[e+n,n],[\\\"&amp;\\\",\\\"&\\\"],[\\\"&quot;\\\",'\\\"'],[\\\"&#039;\\\",\\\"'\\\"],[\\\"&#39;\\\",\\\"'\\\"],[\\\"&lt;\\\",\\\"<\\\"],[\\\"&gt;\\\",\\\">\\\"]],a=0;a<r.length;a++)t=replaceAllText(t,r[a][0],r[a][1]);return t}function stripTags(e){for(var t=String(e||\\\"\\\"),n=\\\"\\\",r=!1,a=!1,i=0;i<t.length;i++){var o=t.charAt(i);\\\"<\\\"===o?(a||(n+=\\\" \\\"),a=r=!0):\\\">\\\"===o?(a||(n+=\\\" \\\"),a=!(r=!1)):r||(a=isSpace(o)?(a||(n+=\\\" \\\"),!0):(n+=o,!1))}return trim(decodeHtml(n))}function getAttr(e,t){for(var n=String(e||\\\"\\\"),r=lower(n),a=lower(t),i=r.indexOf(a);0<=i;){var o=0<i?r.charAt(i-1):\\\" \\\",s=r.charAt(i+a.length);if((\\\"<\\\"===o||\\\"/\\\"===o||isSpace(o))&&(\\\"=\\\"===s||isSpace(s))){for(var l=i+a.length;l<n.length&&isSpace(n.charAt(l));)l++;if(\\\"=\\\"!==n.charAt(l))return\\\"\\\";for(l++;l<n.length&&isSpace(n.charAt(l));)l++;var c,u,o=n.charAt(l);if('\\\"'===o||\\\"'\\\"===o)return decodeHtml(0<=(u=n.indexOf(o,c=l+1))?n.slice(c,u):n.slice(c));for(u=c=l;u<n.length&&!isSpace(n.charAt(u))&&\\\">\\\"!==n.charAt(u);)u++;return decodeHtml(n.slice(c,u))}i=r.indexOf(a,i+a.length)}return\\\"\\\"}function absoluteUrl(e){e=trim(decodeHtml(e));return e&&\\\"#\\\"!==e&&0!==lower(e).indexOf(\\\"javascript:\\\")?0===e.indexOf(\\\"//\\\")?\\\"https:\\\"+e:0===e.indexOf(\\\"http://\\\")||0===e.indexOf(\\\"https://\\\")?e:\\\"/\\\"===e.charAt(0)?ORIGIN+e:ORIGIN+\\\"/\\\"+e:\\\"\\\"}function findTags(e,t){for(var n=String(e||\\\"\\\"),r=lower(n),a=\\\"<\\\"+lower(t),i=[],o=r.indexOf(a);0<=o;){var s=r.charAt(o+a.length);if(\\\">\\\"===s||\\\"/\\\"===s||isSpace(s)){s=n.indexOf(\\\">\\\",o+a.length);if(s<0)break;i.push({start:o,end:s+1,tag:n.slice(o,s+1)}),o=r.indexOf(a,s+1)}else o=r.indexOf(a,o+a.length)}return i}function hasClass(e,t){for(var n=String(e||\\\"\\\").split(\\\" \\\"),r=0;r<n.length;r++)if(trim(n[r])===t)return 1}function findCloseTag(e,t,n){return lower(e).indexOf(\\\"</\\\"+lower(t)+\\\">\\\",n)}function extractDownloadItemBlocks(e){for(var t=String(e||\\\"\\\"),n=findTags(t,\\\"div\\\"),r=[],a=0;a<n.length;a++)hasClass(getAttr(n[a].tag,\\\"class\\\"),\\\"download-items\\\")&&r.push(n[a].start);var i=[];for(a=0;a<r.length;a++)i.push(t.slice(r[a],a+1<r.length?r[a+1]:t.length));return i.length?i:[t]}function firstTag(e,t,n){for(var r=findTags(e,t),a=lower(n||\\\"\\\"),i=0;i<r.length;i++)if(!a||0<=lower(r[i].tag).indexOf(a))return r[i].tag;return\\\"\\\"}function anchorText(e,t){var n;return!t||(n=findCloseTag(e,\\\"a\\\",t.end))<0?\\\"\\\":stripTags(e.slice(t.end,n))}function firstDownloadAnchor(e){for(var t=findTags(e,\\\"a\\\"),n=0;n<t.length;n++)if(isMediaLikeUrl(absoluteUrl(getAttr(t[n].tag,\\\"href\\\"))))return t[n];return null}function isMediaLikeUrl(e){e=lower(e);return e&&!(0<=e.indexOf(\\\"snapsave.app/\\\")&&(0<=e.indexOf(\\\"/download-video-instagram\\\")||\\\"https://snapsave.app/\\\"===e||0<=e.indexOf(\\\"/media/\\\")))&&(0<=e.indexOf(\\\"rapidcdn.app/\\\")||0<=e.indexOf(\\\"snapcdn.app/\\\")||0<=e.indexOf(\\\"cdninstagram.com\\\")||0<=e.indexOf(\\\"fbcdn.net\\\")||0<=e.indexOf(\\\".mp4\\\")||0<=e.indexOf(\\\".jpg\\\")||0<=e.indexOf(\\\".jpeg\\\")||0<=e.indexOf(\\\".webp\\\"))}function isVideoNode(e,t,n){e=lower(e+\\\" \\\"+t+\\\" \\\"+n);return 0<=e.indexOf(\\\"icon-dlvideo\\\")||0<=e.indexOf(\\\"download video\\\")||0<=e.indexOf(\\\".mp4\\\")}function createDomElement(t,n){var r={_innerHTML:\\\"\\\",remove:function(){},setAttribute:function(){},appendChild:function(){},classList:{add:function(){},remove:function(){}},style:{}};try{Object.defineProperty(r,\\\"innerHTML\\\",{get:function(){return this._innerHTML||\\\"\\\"},set:function(e){this._innerHTML=String(e||\\\"\\\"),\\\"download-section\\\"===t&&(n.html=this._innerHTML)}})}catch(e){r.innerHTML=\\\"\\\"}return r}function executeSnapsaveScript(script){var capture={html:\\\"\\\"},elements={};function getElement(e){return elements[e]||(elements[e]=createDomElement(e,capture)),elements[e]}var document={getElementById:function(e){return getElement(e)},querySelector:function(){return createDomElement(\\\"query\\\",capture)},querySelectorAll:function(){return[createDomElement(\\\"queryAll\\\",capture)]},createElement:function(){return createDomElement(\\\"create\\\",capture)},scrollingElement:{},documentElement:{},body:createDomElement(\\\"body\\\",capture)},window={location:{hostname:\\\"snapsave.app\\\"},document:document};function gtag(){}function showAd(){}function getPosition(){}function animate(){}window.window=window;try{eval(String(script||\\\"\\\"))}catch(e){logDebug(\\\"snapsave eval finished with:\\\",e&&e.message)}return capture.html||(elements[\\\"download-section\\\"]?elements[\\\"download-section\\\"].innerHTML:\\\"\\\")}function requestSnapsaveResultScript(e){var t=\\\"----WebKitFormBoundaryAtlasvSnapsave\\\"+String(Math.floor(1e6*Math.random())),e=buildMultipartBody(\\\"url\\\",e,t),e=sendRequest(\\\"POST\\\",ACTION_URL,e,{\\\"content-type\\\":\\\"multipart/form-data; boundary=\\\"+t,\\\"sec-fetch-mode\\\":\\\"cors\\\",\\\"sec-fetch-site\\\":\\\"same-origin\\\",\\\"x-requested-with\\\":\\\"XMLHttpRequest\\\"});return e&&e.body?e.body:\\\"\\\"}function parseResultHtml(e){for(var t=[],n={},r=extractDownloadItemBlocks(e),a=0;a<r.length;a++){var i,o,s=r[a],l=firstDownloadAnchor(s);l&&(i=absoluteUrl(getAttr(l.tag,\\\"href\\\")))&&!n[i]&&(n[i]=!0,l=anchorText(s,l)||getAttr(l.tag,\\\"title\\\")||\\\"Download\\\",o=absoluteUrl(getAttr(o=firstTag(s,\\\"img\\\",\\\"\\\"),\\\"data-src\\\")||getAttr(o,\\\"src\\\")||getAttr(o,\\\"poster\\\")),t.push({isVideo:isVideoNode(s,l,i),url:i,displayUrl:o,label:l}))}return t}function createParseResult(e){for(var t={parseClient:\\\"snapsave_app\\\",source:HOME_URL,basicInfo:{displayUrl:\\\"\\\",caption:\\\"\\\",takenAtTimestampInSeconds:0,commentCount:-1,starCount:-1},userProfile:{profilePicUrl:\\\"\\\",userName:\\\"\\\",fullName:\\\"\\\",ownerId:\\\"\\\"},nodes:[]},n=JSON.stringify({Referer:HOME_URL,\\\"User-Agent\\\":USER_AGENT}),r=0;r<e.length;r++){var a=e[r];!t.basicInfo.displayUrl&&a.displayUrl&&(t.basicInfo.displayUrl=a.displayUrl),t.nodes.push({isVideo:a.isVideo,itemId:String(r),mediaUrl:a.isVideo?a.url:\\\"\\\",displayUrl:a.displayUrl||\\\"\\\",downloadUrl:a.url,label:a.label,downloadHeader:n})}return t}function parseSnapsave(e){try{var t,n,r,a=trim(e);return a?(t=requestSnapsaveResultScript(a))?(n=executeSnapsaveScript(t))?(r=parseResultHtml(n)).length?JSON.stringify(createParseResult(r)):(logDebug(\\\"snapsave links missing\\\"),\\\"\\\"):(logDebug(\\\"snapsave html missing\\\"),\\\"\\\"):\\\"\\\":\\\"\\\"}catch(e){return logError(\\\"snapsave parse failed:\\\",e&&e.message,e&&e.stack),\\\"\\\"}}return parseSnapsave(getUrl())}runSnapsaveAppParse();\"\n  },\n  {\n    \"name\": \"fastvideosave.net\",\n    \"js\": \"function F0(t){return t&&t.__esModule&&Object.prototype.hasOwnProperty.call(t,\\\"default\\\")?t.default:t}var t0={exports:{}};!function(t,e){!function(e){function r(t){return parseInt(t)===t}function i(t){if(!r(t.length))return!1;for(var e=0;e<t.length;e++)if(!r(t[e])||t[e]<0||t[e]>255)return!1;return!0}function n(t,e){if(t.buffer&&\\\"Uint8Array\\\"===t.name)return e&&(t=t.slice?t.slice():Array.prototype.slice.call(t)),t;if(Array.isArray(t)){if(!i(t))throw new Error(\\\"Array contains invalid value: \\\"+t);return new Uint8Array(t)}if(r(t.length)&&i(t))return new Uint8Array(t);throw new Error(\\\"unsupported array-like object\\\")}function s(t){return new Uint8Array(t)}function o(t,e,r,i,n){(null!=i||null!=n)&&(t=t.slice?t.slice(i,n):Array.prototype.slice.call(t,i,n)),e.set(t,r)}var a,h={toBytes:function(t){var e=[],r=0;for(t=encodeURI(t);r<t.length;){var i=t.charCodeAt(r++);37===i?(e.push(parseInt(t.substr(r,2),16)),r+=2):e.push(i)}return n(e)},fromBytes:function(t){for(var e=[],r=0;r<t.length;){var i=t[r];i<128?(e.push(String.fromCharCode(i)),r++):i>191&&i<224?(e.push(String.fromCharCode((31&i)<<6|63&t[r+1])),r+=2):(e.push(String.fromCharCode((15&i)<<12|(63&t[r+1])<<6|63&t[r+2])),r+=3)}return e.join(\\\"\\\")}},l=(a=\\\"0123456789abcdef\\\",{toBytes:function(t){for(var e=[],r=0;r<t.length;r+=2)e.push(parseInt(t.substr(r,2),16));return e},fromBytes:function(t){for(var e=[],r=0;r<t.length;r++){var i=t[r];e.push(a[(240&i)>>4]+a[15&i])}return e.join(\\\"\\\")}}),u={16:10,24:12,32:14},c=[1,2,4,8,16,32,64,128,27,54,108,216,171,77,154,47,94,188,99,198,151,53,106,212,179,125,250,239,197,145],f=[99,124,119,123,242,107,111,197,48,1,103,43,254,215,171,118,202,130,201,125,250,89,71,240,173,212,162,175,156,164,114,192,183,253,147,38,54,63,247,204,52,165,229,241,113,216,49,21,4,199,35,195,24,150,5,154,7,18,128,226,235,39,178,117,9,131,44,26,27,110,90,160,82,59,214,179,41,227,47,132,83,209,0,237,32,252,177,91,106,203,190,57,74,76,88,207,208,239,170,251,67,77,51,133,69,249,2,127,80,60,159,168,81,163,64,143,146,157,56,245,188,182,218,33,16,255,243,210,205,12,19,236,95,151,68,23,196,167,126,61,100,93,25,115,96,129,79,220,34,42,144,136,70,238,184,20,222,94,11,219,224,50,58,10,73,6,36,92,194,211,172,98,145,149,228,121,231,200,55,109,141,213,78,169,108,86,244,234,101,122,174,8,186,120,37,46,28,166,180,198,232,221,116,31,75,189,139,138,112,62,181,102,72,3,246,14,97,53,87,185,134,193,29,158,225,248,152,17,105,217,142,148,155,30,135,233,206,85,40,223,140,161,137,13,191,230,66,104,65,153,45,15,176,84,187,22],p=[82,9,106,213,48,54,165,56,191,64,163,158,129,243,215,251,124,227,57,130,155,47,255,135,52,142,67,68,196,222,233,203,84,123,148,50,166,194,35,61,238,76,149,11,66,250,195,78,8,46,161,102,40,217,36,178,118,91,162,73,109,139,209,37,114,248,246,100,134,104,152,22,212,164,92,204,93,101,182,146,108,112,72,80,253,237,185,218,94,21,70,87,167,141,157,132,144,216,171,0,140,188,211,10,247,228,88,5,184,179,69,6,208,44,30,143,202,63,15,2,193,175,189,3,1,19,138,107,58,145,17,65,79,103,220,234,151,242,207,206,240,180,230,115,150,172,116,34,231,173,53,133,226,249,55,232,28,117,223,110,71,241,26,113,29,41,197,137,111,183,98,14,170,24,190,27,252,86,62,75,198,210,121,32,154,219,192,254,120,205,90,244,31,221,168,51,136,7,199,49,177,18,16,89,39,128,236,95,96,81,127,169,25,181,74,13,45,229,122,159,147,201,156,239,160,224,59,77,174,42,245,176,200,235,187,60,131,83,153,97,23,43,4,126,186,119,214,38,225,105,20,99,85,33,12,125],d=[3328402341,4168907908,4000806809,4135287693,4294111757,3597364157,3731845041,2445657428,1613770832,33620227,3462883241,1445669757,3892248089,3050821474,1303096294,3967186586,2412431941,528646813,2311702848,4202528135,4026202645,2992200171,2387036105,4226871307,1101901292,3017069671,1604494077,1169141738,597466303,1403299063,3832705686,2613100635,1974974402,3791519004,1033081774,1277568618,1815492186,2118074177,4126668546,2211236943,1748251740,1369810420,3521504564,4193382664,3799085459,2883115123,1647391059,706024767,134480908,2512897874,1176707941,2646852446,806885416,932615841,168101135,798661301,235341577,605164086,461406363,3756188221,3454790438,1311188841,2142417613,3933566367,302582043,495158174,1479289972,874125870,907746093,3698224818,3025820398,1537253627,2756858614,1983593293,3084310113,2108928974,1378429307,3722699582,1580150641,327451799,2790478837,3117535592,0,3253595436,1075847264,3825007647,2041688520,3059440621,3563743934,2378943302,1740553945,1916352843,2487896798,2555137236,2958579944,2244988746,3151024235,3320835882,1336584933,3992714006,2252555205,2588757463,1714631509,293963156,2319795663,3925473552,67240454,4269768577,2689618160,2017213508,631218106,1269344483,2723238387,1571005438,2151694528,93294474,1066570413,563977660,1882732616,4059428100,1673313503,2008463041,2950355573,1109467491,537923632,3858759450,4260623118,3218264685,2177748300,403442708,638784309,3287084079,3193921505,899127202,2286175436,773265209,2479146071,1437050866,4236148354,2050833735,3362022572,3126681063,840505643,3866325909,3227541664,427917720,2655997905,2749160575,1143087718,1412049534,999329963,193497219,2353415882,3354324521,1807268051,672404540,2816401017,3160301282,369822493,2916866934,3688947771,1681011286,1949973070,336202270,2454276571,201721354,1210328172,3093060836,2680341085,3184776046,1135389935,3294782118,965841320,831886756,3554993207,4068047243,3588745010,2345191491,1849112409,3664604599,26054028,2983581028,2622377682,1235855840,3630984372,2891339514,4092916743,3488279077,3395642799,4101667470,1202630377,268961816,1874508501,4034427016,1243948399,1546530418,941366308,1470539505,1941222599,2546386513,3421038627,2715671932,3899946140,1042226977,2521517021,1639824860,227249030,260737669,3765465232,2084453954,1907733956,3429263018,2420656344,100860677,4160157185,470683154,3261161891,1781871967,2924959737,1773779408,394692241,2579611992,974986535,664706745,3655459128,3958962195,731420851,571543859,3530123707,2849626480,126783113,865375399,765172662,1008606754,361203602,3387549984,2278477385,2857719295,1344809080,2782912378,59542671,1503764984,160008576,437062935,1707065306,3622233649,2218934982,3496503480,2185314755,697932208,1512910199,504303377,2075177163,2824099068,1841019862,739644986],g=[2781242211,2230877308,2582542199,2381740923,234877682,3184946027,2984144751,1418839493,1348481072,50462977,2848876391,2102799147,434634494,1656084439,3863849899,2599188086,1167051466,2636087938,1082771913,2281340285,368048890,3954334041,3381544775,201060592,3963727277,1739838676,4250903202,3930435503,3206782108,4149453988,2531553906,1536934080,3262494647,484572669,2923271059,1783375398,1517041206,1098792767,49674231,1334037708,1550332980,4098991525,886171109,150598129,2481090929,1940642008,1398944049,1059722517,201851908,1385547719,1699095331,1587397571,674240536,2704774806,252314885,3039795866,151914247,908333586,2602270848,1038082786,651029483,1766729511,3447698098,2682942837,454166793,2652734339,1951935532,775166490,758520603,3000790638,4004797018,4217086112,4137964114,1299594043,1639438038,3464344499,2068982057,1054729187,1901997871,2534638724,4121318227,1757008337,0,750906861,1614815264,535035132,3363418545,3988151131,3201591914,1183697867,3647454910,1265776953,3734260298,3566750796,3903871064,1250283471,1807470800,717615087,3847203498,384695291,3313910595,3617213773,1432761139,2484176261,3481945413,283769337,100925954,2180939647,4037038160,1148730428,3123027871,3813386408,4087501137,4267549603,3229630528,2315620239,2906624658,3156319645,1215313976,82966005,3747855548,3245848246,1974459098,1665278241,807407632,451280895,251524083,1841287890,1283575245,337120268,891687699,801369324,3787349855,2721421207,3431482436,959321879,1469301956,4065699751,2197585534,1199193405,2898814052,3887750493,724703513,2514908019,2696962144,2551808385,3516813135,2141445340,1715741218,2119445034,2872807568,2198571144,3398190662,700968686,3547052216,1009259540,2041044702,3803995742,487983883,1991105499,1004265696,1449407026,1316239930,504629770,3683797321,168560134,1816667172,3837287516,1570751170,1857934291,4014189740,2797888098,2822345105,2754712981,936633572,2347923833,852879335,1133234376,1500395319,3084545389,2348912013,1689376213,3533459022,3762923945,3034082412,4205598294,133428468,634383082,2949277029,2398386810,3913789102,403703816,3580869306,2297460856,1867130149,1918643758,607656988,4049053350,3346248884,1368901318,600565992,2090982877,2632479860,557719327,3717614411,3697393085,2249034635,2232388234,2430627952,1115438654,3295786421,2865522278,3633334344,84280067,33027830,303828494,2747425121,1600795957,4188952407,3496589753,2434238086,1486471617,658119965,3106381470,953803233,334231800,3005978776,857870609,3151128937,1890179545,2298973838,2805175444,3056442267,574365214,2450884487,550103529,1233637070,4289353045,2018519080,2057691103,2399374476,4166623649,2148108681,387583245,3664101311,836232934,3330556482,3100665960,3280093505,2955516313,2002398509,287182607,3413881008,4238890068,3597515707,975967766],y=[1671808611,2089089148,2006576759,2072901243,4061003762,1807603307,1873927791,3310653893,810573872,16974337,1739181671,729634347,4263110654,3613570519,2883997099,1989864566,3393556426,2191335298,3376449993,2106063485,4195741690,1508618841,1204391495,4027317232,2917941677,3563566036,2734514082,2951366063,2629772188,2767672228,1922491506,3227229120,3082974647,4246528509,2477669779,644500518,911895606,1061256767,4144166391,3427763148,878471220,2784252325,3845444069,4043897329,1905517169,3631459288,827548209,356461077,67897348,3344078279,593839651,3277757891,405286936,2527147926,84871685,2595565466,118033927,305538066,2157648768,3795705826,3945188843,661212711,2999812018,1973414517,152769033,2208177539,745822252,439235610,455947803,1857215598,1525593178,2700827552,1391895634,994932283,3596728278,3016654259,695947817,3812548067,795958831,2224493444,1408607827,3513301457,0,3979133421,543178784,4229948412,2982705585,1542305371,1790891114,3410398667,3201918910,961245753,1256100938,1289001036,1491644504,3477767631,3496721360,4012557807,2867154858,4212583931,1137018435,1305975373,861234739,2241073541,1171229253,4178635257,33948674,2139225727,1357946960,1011120188,2679776671,2833468328,1374921297,2751356323,1086357568,2408187279,2460827538,2646352285,944271416,4110742005,3168756668,3066132406,3665145818,560153121,271589392,4279952895,4077846003,3530407890,3444343245,202643468,322250259,3962553324,1608629855,2543990167,1154254916,389623319,3294073796,2817676711,2122513534,1028094525,1689045092,1575467613,422261273,1939203699,1621147744,2174228865,1339137615,3699352540,577127458,712922154,2427141008,2290289544,1187679302,3995715566,3100863416,339486740,3732514782,1591917662,186455563,3681988059,3762019296,844522546,978220090,169743370,1239126601,101321734,611076132,1558493276,3260915650,3547250131,2901361580,1655096418,2443721105,2510565781,3828863972,2039214713,3878868455,3359869896,928607799,1840765549,2374762893,3580146133,1322425422,2850048425,1823791212,1459268694,4094161908,3928346602,1706019429,2056189050,2934523822,135794696,3134549946,2022240376,628050469,779246638,472135708,2800834470,3032970164,3327236038,3894660072,3715932637,1956440180,522272287,1272813131,3185336765,2340818315,2323976074,1888542832,1044544574,3049550261,1722469478,1222152264,50660867,4127324150,236067854,1638122081,895445557,1475980887,3117443513,2257655686,3243809217,489110045,2662934430,3778599393,4162055160,2561878936,288563729,1773916777,3648039385,2391345038,2493985684,2612407707,505560094,2274497927,3911240169,3460925390,1442818645,678973480,3749357023,2358182796,2717407649,2306869641,219617805,3218761151,3862026214,1120306242,1756942440,1103331905,2578459033,762796589,252780047,2966125488,1425844308,3151392187,372911126],m=[1667474886,2088535288,2004326894,2071694838,4075949567,1802223062,1869591006,3318043793,808472672,16843522,1734846926,724270422,4278065639,3621216949,2880169549,1987484396,3402253711,2189597983,3385409673,2105378810,4210693615,1499065266,1195886990,4042263547,2913856577,3570689971,2728590687,2947541573,2627518243,2762274643,1920112356,3233831835,3082273397,4261223649,2475929149,640051788,909531756,1061110142,4160160501,3435941763,875846760,2779116625,3857003729,4059105529,1903268834,3638064043,825316194,353713962,67374088,3351728789,589522246,3284360861,404236336,2526454071,84217610,2593830191,117901582,303183396,2155911963,3806477791,3958056653,656894286,2998062463,1970642922,151591698,2206440989,741110872,437923380,454765878,1852748508,1515908788,2694904667,1381168804,993742198,3604373943,3014905469,690584402,3823320797,791638366,2223281939,1398011302,3520161977,0,3991743681,538992704,4244381667,2981218425,1532751286,1785380564,3419096717,3200178535,960056178,1246420628,1280103576,1482221744,3486468741,3503319995,4025428677,2863326543,4227536621,1128514950,1296947098,859002214,2240123921,1162203018,4193849577,33687044,2139062782,1347481760,1010582648,2678045221,2829640523,1364325282,2745433693,1077985408,2408548869,2459086143,2644360225,943212656,4126475505,3166494563,3065430391,3671750063,555836226,269496352,4294908645,4092792573,3537006015,3452783745,202118168,320025894,3974901699,1600119230,2543297077,1145359496,387397934,3301201811,2812801621,2122220284,1027426170,1684319432,1566435258,421079858,1936954854,1616945344,2172753945,1330631070,3705438115,572679748,707427924,2425400123,2290647819,1179044492,4008585671,3099120491,336870440,3739122087,1583276732,185277718,3688593069,3772791771,842159716,976899700,168435220,1229577106,101059084,606366792,1549591736,3267517855,3553849021,2897014595,1650632388,2442242105,2509612081,3840161747,2038008818,3890688725,3368567691,926374254,1835907034,2374863873,3587531953,1313788572,2846482505,1819063512,1448540844,4109633523,3941213647,1701162954,2054852340,2930698567,134748176,3132806511,2021165296,623210314,774795868,471606328,2795958615,3031746419,3334885783,3907527627,3722280097,1953799400,522133822,1263263126,3183336545,2341176845,2324333839,1886425312,1044267644,3048588401,1718004428,1212733584,50529542,4143317495,235803164,1633788866,892690282,1465383342,3115962473,2256965911,3250673817,488449850,2661202215,3789633753,4177007595,2560144171,286339874,1768537042,3654906025,2391705863,2492770099,2610673197,505291324,2273808917,3924369609,3469625735,1431699370,673740880,3755965093,2358021891,2711746649,2307489801,218961690,3217021541,3873845719,1111672452,1751693520,1094828930,2576986153,757954394,252645662,2964376443,1414855848,3149649517,370555436],v=[1374988112,2118214995,437757123,975658646,1001089995,530400753,2902087851,1273168787,540080725,2910219766,2295101073,4110568485,1340463100,3307916247,641025152,3043140495,3736164937,632953703,1172967064,1576976609,3274667266,2169303058,2370213795,1809054150,59727847,361929877,3211623147,2505202138,3569255213,1484005843,1239443753,2395588676,1975683434,4102977912,2572697195,666464733,3202437046,4035489047,3374361702,2110667444,1675577880,3843699074,2538681184,1649639237,2976151520,3144396420,4269907996,4178062228,1883793496,2403728665,2497604743,1383856311,2876494627,1917518562,3810496343,1716890410,3001755655,800440835,2261089178,3543599269,807962610,599762354,33778362,3977675356,2328828971,2809771154,4077384432,1315562145,1708848333,101039829,3509871135,3299278474,875451293,2733856160,92987698,2767645557,193195065,1080094634,1584504582,3178106961,1042385657,2531067453,3711829422,1306967366,2438237621,1908694277,67556463,1615861247,429456164,3602770327,2302690252,1742315127,2968011453,126454664,3877198648,2043211483,2709260871,2084704233,4169408201,0,159417987,841739592,504459436,1817866830,4245618683,260388950,1034867998,908933415,168810852,1750902305,2606453969,607530554,202008497,2472011535,3035535058,463180190,2160117071,1641816226,1517767529,470948374,3801332234,3231722213,1008918595,303765277,235474187,4069246893,766945465,337553864,1475418501,2943682380,4003061179,2743034109,4144047775,1551037884,1147550661,1543208500,2336434550,3408119516,3069049960,3102011747,3610369226,1113818384,328671808,2227573024,2236228733,3535486456,2935566865,3341394285,496906059,3702665459,226906860,2009195472,733156972,2842737049,294930682,1206477858,2835123396,2700099354,1451044056,573804783,2269728455,3644379585,2362090238,2564033334,2801107407,2776292904,3669462566,1068351396,742039012,1350078989,1784663195,1417561698,4136440770,2430122216,775550814,2193862645,2673705150,1775276924,1876241833,3475313331,3366754619,270040487,3902563182,3678124923,3441850377,1851332852,3969562369,2203032232,3868552805,2868897406,566021896,4011190502,3135740889,1248802510,3936291284,699432150,832877231,708780849,3332740144,899835584,1951317047,4236429990,3767586992,866637845,4043610186,1106041591,2144161806,395441711,1984812685,1139781709,3433712980,3835036895,2664543715,1282050075,3240894392,1181045119,2640243204,25965917,4203181171,4211818798,3009879386,2463879762,3910161971,1842759443,2597806476,933301370,1509430414,3943906441,3467192302,3076639029,3776767469,2051518780,2631065433,1441952575,404016761,1942435775,1408749034,1610459739,3745345300,2017778566,3400528769,3110650942,941896748,3265478751,371049330,3168937228,675039627,4279080257,967311729,135050206,3635733660,1683407248,2076935265,3576870512,1215061108,3501741890],_=[1347548327,1400783205,3273267108,2520393566,3409685355,4045380933,2880240216,2471224067,1428173050,4138563181,2441661558,636813900,4233094615,3620022987,2149987652,2411029155,1239331162,1730525723,2554718734,3781033664,46346101,310463728,2743944855,3328955385,3875770207,2501218972,3955191162,3667219033,768917123,3545789473,692707433,1150208456,1786102409,2029293177,1805211710,3710368113,3065962831,401639597,1724457132,3028143674,409198410,2196052529,1620529459,1164071807,3769721975,2226875310,486441376,2499348523,1483753576,428819965,2274680428,3075636216,598438867,3799141122,1474502543,711349675,129166120,53458370,2592523643,2782082824,4063242375,2988687269,3120694122,1559041666,730517276,2460449204,4042459122,2706270690,3446004468,3573941694,533804130,2328143614,2637442643,2695033685,839224033,1973745387,957055980,2856345839,106852767,1371368976,4181598602,1033297158,2933734917,1179510461,3046200461,91341917,1862534868,4284502037,605657339,2547432937,3431546947,2003294622,3182487618,2282195339,954669403,3682191598,1201765386,3917234703,3388507166,0,2198438022,1211247597,2887651696,1315723890,4227665663,1443857720,507358933,657861945,1678381017,560487590,3516619604,975451694,2970356327,261314535,3535072918,2652609425,1333838021,2724322336,1767536459,370938394,182621114,3854606378,1128014560,487725847,185469197,2918353863,3106780840,3356761769,2237133081,1286567175,3152976349,4255350624,2683765030,3160175349,3309594171,878443390,1988838185,3704300486,1756818940,1673061617,3403100636,272786309,1075025698,545572369,2105887268,4174560061,296679730,1841768865,1260232239,4091327024,3960309330,3497509347,1814803222,2578018489,4195456072,575138148,3299409036,446754879,3629546796,4011996048,3347532110,3252238545,4270639778,915985419,3483825537,681933534,651868046,2755636671,3828103837,223377554,2607439820,1649704518,3270937875,3901806776,1580087799,4118987695,3198115200,2087309459,2842678573,3016697106,1003007129,2802849917,1860738147,2077965243,164439672,4100872472,32283319,2827177882,1709610350,2125135846,136428751,3874428392,3652904859,3460984630,3572145929,3593056380,2939266226,824852259,818324884,3224740454,930369212,2801566410,2967507152,355706840,1257309336,4148292826,243256656,790073846,2373340630,1296297904,1422699085,3756299780,3818836405,457992840,3099667487,2135319889,77422314,1560382517,1945798516,788204353,1521706781,1385356242,870912086,325965383,2358957921,2050466060,2388260884,2313884476,4006521127,901210569,3990953189,1014646705,1503449823,1062597235,2031621326,3212035895,3931371469,1533017514,350174575,2256028891,2177544179,1052338372,741876788,1606591296,1914052035,213705253,2334669897,1107234197,1899603969,3725069491,2631447780,2422494913,1635502980,1893020342,1950903388,1120974935],w=[2807058932,1699970625,2764249623,1586903591,1808481195,1173430173,1487645946,59984867,4199882800,1844882806,1989249228,1277555970,3623636965,3419915562,1149249077,2744104290,1514790577,459744698,244860394,3235995134,1963115311,4027744588,2544078150,4190530515,1608975247,2627016082,2062270317,1507497298,2200818878,567498868,1764313568,3359936201,2305455554,2037970062,1047239e3,1910319033,1337376481,2904027272,2892417312,984907214,1243112415,830661914,861968209,2135253587,2011214180,2927934315,2686254721,731183368,1750626376,4246310725,1820824798,4172763771,3542330227,48394827,2404901663,2871682645,671593195,3254988725,2073724613,145085239,2280796200,2779915199,1790575107,2187128086,472615631,3029510009,4075877127,3802222185,4107101658,3201631749,1646252340,4270507174,1402811438,1436590835,3778151818,3950355702,3963161475,4020912224,2667994737,273792366,2331590177,104699613,95345982,3175501286,2377486676,1560637892,3564045318,369057872,4213447064,3919042237,1137477952,2658625497,1119727848,2340947849,1530455833,4007360968,172466556,266959938,516552836,0,2256734592,3980931627,1890328081,1917742170,4294704398,945164165,3575528878,958871085,3647212047,2787207260,1423022939,775562294,1739656202,3876557655,2530391278,2443058075,3310321856,547512796,1265195639,437656594,3121275539,719700128,3762502690,387781147,218828297,3350065803,2830708150,2848461854,428169201,122466165,3720081049,1627235199,648017665,4122762354,1002783846,2117360635,695634755,3336358691,4234721005,4049844452,3704280881,2232435299,574624663,287343814,612205898,1039717051,840019705,2708326185,793451934,821288114,1391201670,3822090177,376187827,3113855344,1224348052,1679968233,2361698556,1058709744,752375421,2431590963,1321699145,3519142200,2734591178,188127444,2177869557,3727205754,2384911031,3215212461,2648976442,2450346104,3432737375,1180849278,331544205,3102249176,4150144569,2952102595,2159976285,2474404304,766078933,313773861,2570832044,2108100632,1668212892,3145456443,2013908262,418672217,3070356634,2594734927,1852171925,3867060991,3473416636,3907448597,2614737639,919489135,164948639,2094410160,2997825956,590424639,2486224549,1723872674,3157750862,3399941250,3501252752,3625268135,2555048196,3673637356,1343127501,4130281361,3599595085,2957853679,1297403050,81781910,3051593425,2283490410,532201772,1367295589,3926170974,895287692,1953757831,1093597963,492483431,3528626907,1446242576,1192455638,1636604631,209336225,344873464,1015671571,669961897,3375740769,3857572124,2973530695,3747192018,1933530610,3464042516,935293895,3454686199,2858115069,1863638845,3683022916,4085369519,3292445032,875313188,1080017571,3279033885,621591778,1233856572,2504130317,24197544,3017672716,3835484340,3247465558,2220981195,3060847922,1551124588,1463996600],b=[4104605777,1097159550,396673818,660510266,2875968315,2638606623,4200115116,3808662347,821712160,1986918061,3430322568,38544885,3856137295,718002117,893681702,1654886325,2975484382,3122358053,3926825029,4274053469,796197571,1290801793,1184342925,3556361835,2405426947,2459735317,1836772287,1381620373,3196267988,1948373848,3764988233,3385345166,3263785589,2390325492,1480485785,3111247143,3780097726,2293045232,548169417,3459953789,3746175075,439452389,1362321559,1400849762,1685577905,1806599355,2174754046,137073913,1214797936,1174215055,3731654548,2079897426,1943217067,1258480242,529487843,1437280870,3945269170,3049390895,3313212038,923313619,679998e3,3215307299,57326082,377642221,3474729866,2041877159,133361907,1776460110,3673476453,96392454,878845905,2801699524,777231668,4082475170,2330014213,4142626212,2213296395,1626319424,1906247262,1846563261,562755902,3708173718,1040559837,3871163981,1418573201,3294430577,114585348,1343618912,2566595609,3186202582,1078185097,3651041127,3896688048,2307622919,425408743,3371096953,2081048481,1108339068,2216610296,0,2156299017,736970802,292596766,1517440620,251657213,2235061775,2933202493,758720310,265905162,1554391400,1532285339,908999204,174567692,1474760595,4002861748,2610011675,3234156416,3693126241,2001430874,303699484,2478443234,2687165888,585122620,454499602,151849742,2345119218,3064510765,514443284,4044981591,1963412655,2581445614,2137062819,19308535,1928707164,1715193156,4219352155,1126790795,600235211,3992742070,3841024952,836553431,1669664834,2535604243,3323011204,1243905413,3141400786,4180808110,698445255,2653899549,2989552604,2253581325,3252932727,3004591147,1891211689,2487810577,3915653703,4237083816,4030667424,2100090966,865136418,1229899655,953270745,3399679628,3557504664,4118925222,2061379749,3079546586,2915017791,983426092,2022837584,1607244650,2118541908,2366882550,3635996816,972512814,3283088770,1568718495,3499326569,3576539503,621982671,2895723464,410887952,2623762152,1002142683,645401037,1494807662,2595684844,1335535747,2507040230,4293295786,3167684641,367585007,3885750714,1865862730,2668221674,2960971305,2763173681,1059270954,2777952454,2724642869,1320957812,2194319100,2429595872,2815956275,77089521,3973773121,3444575871,2448830231,1305906550,4021308739,2857194700,2516901860,3518358430,1787304780,740276417,1699839814,1592394909,2352307457,2272556026,188821243,1729977011,3687994002,274084841,3594982253,3613494426,2701949495,4162096729,322734571,2837966542,1640576439,484830689,1202797690,3537852828,4067639125,349075736,3342319475,4157467219,4255800159,1030690015,1155237496,2951971274,1757691577,607398968,2738905026,499347990,3794078908,1011452712,227885567,2818666809,213114376,3034881240,1455525988,3414450555,850817237,1817998408,3092726480],E=[0,235474187,470948374,303765277,941896748,908933415,607530554,708780849,1883793496,2118214995,1817866830,1649639237,1215061108,1181045119,1417561698,1517767529,3767586992,4003061179,4236429990,4069246893,3635733660,3602770327,3299278474,3400528769,2430122216,2664543715,2362090238,2193862645,2835123396,2801107407,3035535058,3135740889,3678124923,3576870512,3341394285,3374361702,3810496343,3977675356,4279080257,4043610186,2876494627,2776292904,3076639029,3110650942,2472011535,2640243204,2403728665,2169303058,1001089995,899835584,666464733,699432150,59727847,226906860,530400753,294930682,1273168787,1172967064,1475418501,1509430414,1942435775,2110667444,1876241833,1641816226,2910219766,2743034109,2976151520,3211623147,2505202138,2606453969,2302690252,2269728455,3711829422,3543599269,3240894392,3475313331,3843699074,3943906441,4178062228,4144047775,1306967366,1139781709,1374988112,1610459739,1975683434,2076935265,1775276924,1742315127,1034867998,866637845,566021896,800440835,92987698,193195065,429456164,395441711,1984812685,2017778566,1784663195,1683407248,1315562145,1080094634,1383856311,1551037884,101039829,135050206,437757123,337553864,1042385657,807962610,573804783,742039012,2531067453,2564033334,2328828971,2227573024,2935566865,2700099354,3001755655,3168937228,3868552805,3902563182,4203181171,4102977912,3736164937,3501741890,3265478751,3433712980,1106041591,1340463100,1576976609,1408749034,2043211483,2009195472,1708848333,1809054150,832877231,1068351396,766945465,599762354,159417987,126454664,361929877,463180190,2709260871,2943682380,3178106961,3009879386,2572697195,2538681184,2236228733,2336434550,3509871135,3745345300,3441850377,3274667266,3910161971,3877198648,4110568485,4211818798,2597806476,2497604743,2261089178,2295101073,2733856160,2902087851,3202437046,2968011453,3936291284,3835036895,4136440770,4169408201,3535486456,3702665459,3467192302,3231722213,2051518780,1951317047,1716890410,1750902305,1113818384,1282050075,1584504582,1350078989,168810852,67556463,371049330,404016761,841739592,1008918595,775550814,540080725,3969562369,3801332234,4035489047,4269907996,3569255213,3669462566,3366754619,3332740144,2631065433,2463879762,2160117071,2395588676,2767645557,2868897406,3102011747,3069049960,202008497,33778362,270040487,504459436,875451293,975658646,675039627,641025152,2084704233,1917518562,1615861247,1851332852,1147550661,1248802510,1484005843,1451044056,933301370,967311729,733156972,632953703,260388950,25965917,328671808,496906059,1206477858,1239443753,1543208500,1441952575,2144161806,1908694277,1675577880,1842759443,3610369226,3644379585,3408119516,3307916247,4011190502,3776767469,4077384432,4245618683,2809771154,2842737049,3144396420,3043140495,2673705150,2438237621,2203032232,2370213795],C=[0,185469197,370938394,487725847,741876788,657861945,975451694,824852259,1483753576,1400783205,1315723890,1164071807,1950903388,2135319889,1649704518,1767536459,2967507152,3152976349,2801566410,2918353863,2631447780,2547432937,2328143614,2177544179,3901806776,3818836405,4270639778,4118987695,3299409036,3483825537,3535072918,3652904859,2077965243,1893020342,1841768865,1724457132,1474502543,1559041666,1107234197,1257309336,598438867,681933534,901210569,1052338372,261314535,77422314,428819965,310463728,3409685355,3224740454,3710368113,3593056380,3875770207,3960309330,4045380933,4195456072,2471224067,2554718734,2237133081,2388260884,3212035895,3028143674,2842678573,2724322336,4138563181,4255350624,3769721975,3955191162,3667219033,3516619604,3431546947,3347532110,2933734917,2782082824,3099667487,3016697106,2196052529,2313884476,2499348523,2683765030,1179510461,1296297904,1347548327,1533017514,1786102409,1635502980,2087309459,2003294622,507358933,355706840,136428751,53458370,839224033,957055980,605657339,790073846,2373340630,2256028891,2607439820,2422494913,2706270690,2856345839,3075636216,3160175349,3573941694,3725069491,3273267108,3356761769,4181598602,4063242375,4011996048,3828103837,1033297158,915985419,730517276,545572369,296679730,446754879,129166120,213705253,1709610350,1860738147,1945798516,2029293177,1239331162,1120974935,1606591296,1422699085,4148292826,4233094615,3781033664,3931371469,3682191598,3497509347,3446004468,3328955385,2939266226,2755636671,3106780840,2988687269,2198438022,2282195339,2501218972,2652609425,1201765386,1286567175,1371368976,1521706781,1805211710,1620529459,2105887268,1988838185,533804130,350174575,164439672,46346101,870912086,954669403,636813900,788204353,2358957921,2274680428,2592523643,2441661558,2695033685,2880240216,3065962831,3182487618,3572145929,3756299780,3270937875,3388507166,4174560061,4091327024,4006521127,3854606378,1014646705,930369212,711349675,560487590,272786309,457992840,106852767,223377554,1678381017,1862534868,1914052035,2031621326,1211247597,1128014560,1580087799,1428173050,32283319,182621114,401639597,486441376,768917123,651868046,1003007129,818324884,1503449823,1385356242,1333838021,1150208456,1973745387,2125135846,1673061617,1756818940,2970356327,3120694122,2802849917,2887651696,2637442643,2520393566,2334669897,2149987652,3917234703,3799141122,4284502037,4100872472,3309594171,3460984630,3545789473,3629546796,2050466060,1899603969,1814803222,1730525723,1443857720,1560382517,1075025698,1260232239,575138148,692707433,878443390,1062597235,243256656,91341917,409198410,325965383,3403100636,3252238545,3704300486,3620022987,3874428392,3990953189,4042459122,4227665663,2460449204,2578018489,2226875310,2411029155,3198115200,3046200461,2827177882,2743944855],S=[0,218828297,437656594,387781147,875313188,958871085,775562294,590424639,1750626376,1699970625,1917742170,2135253587,1551124588,1367295589,1180849278,1265195639,3501252752,3720081049,3399941250,3350065803,3835484340,3919042237,4270507174,4085369519,3102249176,3051593425,2734591178,2952102595,2361698556,2177869557,2530391278,2614737639,3145456443,3060847922,2708326185,2892417312,2404901663,2187128086,2504130317,2555048196,3542330227,3727205754,3375740769,3292445032,3876557655,3926170974,4246310725,4027744588,1808481195,1723872674,1910319033,2094410160,1608975247,1391201670,1173430173,1224348052,59984867,244860394,428169201,344873464,935293895,984907214,766078933,547512796,1844882806,1627235199,2011214180,2062270317,1507497298,1423022939,1137477952,1321699145,95345982,145085239,532201772,313773861,830661914,1015671571,731183368,648017665,3175501286,2957853679,2807058932,2858115069,2305455554,2220981195,2474404304,2658625497,3575528878,3625268135,3473416636,3254988725,3778151818,3963161475,4213447064,4130281361,3599595085,3683022916,3432737375,3247465558,3802222185,4020912224,4172763771,4122762354,3201631749,3017672716,2764249623,2848461854,2331590177,2280796200,2431590963,2648976442,104699613,188127444,472615631,287343814,840019705,1058709744,671593195,621591778,1852171925,1668212892,1953757831,2037970062,1514790577,1463996600,1080017571,1297403050,3673637356,3623636965,3235995134,3454686199,4007360968,3822090177,4107101658,4190530515,2997825956,3215212461,2830708150,2779915199,2256734592,2340947849,2627016082,2443058075,172466556,122466165,273792366,492483431,1047239e3,861968209,612205898,695634755,1646252340,1863638845,2013908262,1963115311,1446242576,1530455833,1277555970,1093597963,1636604631,1820824798,2073724613,1989249228,1436590835,1487645946,1337376481,1119727848,164948639,81781910,331544205,516552836,1039717051,821288114,669961897,719700128,2973530695,3157750862,2871682645,2787207260,2232435299,2283490410,2667994737,2450346104,3647212047,3564045318,3279033885,3464042516,3980931627,3762502690,4150144569,4199882800,3070356634,3121275539,2904027272,2686254721,2200818878,2384911031,2570832044,2486224549,3747192018,3528626907,3310321856,3359936201,3950355702,3867060991,4049844452,4234721005,1739656202,1790575107,2108100632,1890328081,1402811438,1586903591,1233856572,1149249077,266959938,48394827,369057872,418672217,1002783846,919489135,567498868,752375421,209336225,24197544,376187827,459744698,945164165,895287692,574624663,793451934,1679968233,1764313568,2117360635,1933530610,1343127501,1560637892,1243112415,1192455638,3704280881,3519142200,3336358691,3419915562,3907448597,3857572124,4075877127,4294704398,3029510009,3113855344,2927934315,2744104290,2159976285,2377486676,2594734927,2544078150],z=[0,151849742,303699484,454499602,607398968,758720310,908999204,1059270954,1214797936,1097159550,1517440620,1400849762,1817998408,1699839814,2118541908,2001430874,2429595872,2581445614,2194319100,2345119218,3034881240,3186202582,2801699524,2951971274,3635996816,3518358430,3399679628,3283088770,4237083816,4118925222,4002861748,3885750714,1002142683,850817237,698445255,548169417,529487843,377642221,227885567,77089521,1943217067,2061379749,1640576439,1757691577,1474760595,1592394909,1174215055,1290801793,2875968315,2724642869,3111247143,2960971305,2405426947,2253581325,2638606623,2487810577,3808662347,3926825029,4044981591,4162096729,3342319475,3459953789,3576539503,3693126241,1986918061,2137062819,1685577905,1836772287,1381620373,1532285339,1078185097,1229899655,1040559837,923313619,740276417,621982671,439452389,322734571,137073913,19308535,3871163981,4021308739,4104605777,4255800159,3263785589,3414450555,3499326569,3651041127,2933202493,2815956275,3167684641,3049390895,2330014213,2213296395,2566595609,2448830231,1305906550,1155237496,1607244650,1455525988,1776460110,1626319424,2079897426,1928707164,96392454,213114376,396673818,514443284,562755902,679998e3,865136418,983426092,3708173718,3557504664,3474729866,3323011204,4180808110,4030667424,3945269170,3794078908,2507040230,2623762152,2272556026,2390325492,2975484382,3092726480,2738905026,2857194700,3973773121,3856137295,4274053469,4157467219,3371096953,3252932727,3673476453,3556361835,2763173681,2915017791,3064510765,3215307299,2156299017,2307622919,2459735317,2610011675,2081048481,1963412655,1846563261,1729977011,1480485785,1362321559,1243905413,1126790795,878845905,1030690015,645401037,796197571,274084841,425408743,38544885,188821243,3613494426,3731654548,3313212038,3430322568,4082475170,4200115116,3780097726,3896688048,2668221674,2516901860,2366882550,2216610296,3141400786,2989552604,2837966542,2687165888,1202797690,1320957812,1437280870,1554391400,1669664834,1787304780,1906247262,2022837584,265905162,114585348,499347990,349075736,736970802,585122620,972512814,821712160,2595684844,2478443234,2293045232,2174754046,3196267988,3079546586,2895723464,2777952454,3537852828,3687994002,3234156416,3385345166,4142626212,4293295786,3841024952,3992742070,174567692,57326082,410887952,292596766,777231668,660510266,1011452712,893681702,1108339068,1258480242,1343618912,1494807662,1715193156,1865862730,1948373848,2100090966,2701949495,2818666809,3004591147,3122358053,2235061775,2352307457,2535604243,2653899549,3915653703,3764988233,4219352155,4067639125,3444575871,3294430577,3746175075,3594982253,836553431,953270745,600235211,718002117,367585007,484830689,133361907,251657213,2041877159,1891211689,1806599355,1654886325,1568718495,1418573201,1335535747,1184342925];function k(t){for(var e=[],r=0;r<t.length;r+=4)e.push(t[r]<<24|t[r+1]<<16|t[r+2]<<8|t[r+3]);return e}var K=function(t){if(!(this instanceof K))throw Error(\\\"AES must be instanitated with `new`\\\");Object.defineProperty(this,\\\"key\\\",{value:n(t,!0)}),this._prepare()};K.prototype._prepare=function(){var t=u[this.key.length];if(null==t)throw new Error(\\\"invalid key size (must be 16, 24 or 32 bytes)\\\");this._Ke=[],this._Kd=[];for(var e=0;e<=t;e++)this._Ke.push([0,0,0,0]),this._Kd.push([0,0,0,0]);var r,i=4*(t+1),n=this.key.length/4,s=k(this.key);for(e=0;e<n;e++)r=e>>2,this._Ke[r][e%4]=s[e],this._Kd[t-r][e%4]=s[e];for(var o,a=0,h=n;h<i;){if(o=s[n-1],s[0]^=f[o>>16&255]<<24^f[o>>8&255]<<16^f[255&o]<<8^f[o>>24&255]^c[a]<<24,a+=1,8!=n)for(e=1;e<n;e++)s[e]^=s[e-1];else{for(e=1;e<n/2;e++)s[e]^=s[e-1];o=s[n/2-1],s[n/2]^=f[255&o]^f[o>>8&255]<<8^f[o>>16&255]<<16^f[o>>24&255]<<24;for(e=n/2+1;e<n;e++)s[e]^=s[e-1]}for(e=0;e<n&&h<i;)l=h>>2,p=h%4,this._Ke[l][p]=s[e],this._Kd[t-l][p]=s[e++],h++}for(var l=1;l<t;l++)for(var p=0;p<4;p++)o=this._Kd[l][p],this._Kd[l][p]=E[o>>24&255]^C[o>>16&255]^S[o>>8&255]^z[255&o]},K.prototype.encrypt=function(t){if(16!=t.length)throw new Error(\\\"invalid plaintext size (must be 16 bytes)\\\");for(var e=this._Ke.length-1,r=[0,0,0,0],i=k(t),n=0;n<4;n++)i[n]^=this._Ke[0][n];for(var o=1;o<e;o++){for(n=0;n<4;n++)r[n]=d[i[n]>>24&255]^g[i[(n+1)%4]>>16&255]^y[i[(n+2)%4]>>8&255]^m[255&i[(n+3)%4]]^this._Ke[o][n];i=r.slice()}var a,h=s(16);for(n=0;n<4;n++)a=this._Ke[e][n],h[4*n]=255&(f[i[n]>>24&255]^a>>24),h[4*n+1]=255&(f[i[(n+1)%4]>>16&255]^a>>16),h[4*n+2]=255&(f[i[(n+2)%4]>>8&255]^a>>8),h[4*n+3]=255&(f[255&i[(n+3)%4]]^a);return h},K.prototype.decrypt=function(t){if(16!=t.length)throw new Error(\\\"invalid ciphertext size (must be 16 bytes)\\\");for(var e=this._Kd.length-1,r=[0,0,0,0],i=k(t),n=0;n<4;n++)i[n]^=this._Kd[0][n];for(var o=1;o<e;o++){for(n=0;n<4;n++)r[n]=v[i[n]>>24&255]^_[i[(n+3)%4]>>16&255]^w[i[(n+2)%4]>>8&255]^b[255&i[(n+1)%4]]^this._Kd[o][n];i=r.slice()}var a,h=s(16);for(n=0;n<4;n++)a=this._Kd[e][n],h[4*n]=255&(p[i[n]>>24&255]^a>>24),h[4*n+1]=255&(p[i[(n+3)%4]>>16&255]^a>>16),h[4*n+2]=255&(p[i[(n+2)%4]>>8&255]^a>>8),h[4*n+3]=255&(p[255&i[(n+1)%4]]^a);return h};var I=function(t){if(!(this instanceof I))throw Error(\\\"AES must be instanitated with `new`\\\");this.description=\\\"Electronic Code Block\\\",this.name=\\\"ecb\\\",this._aes=new K(t)};I.prototype.encrypt=function(t){if((t=n(t)).length%16!=0)throw new Error(\\\"invalid plaintext size (must be multiple of 16 bytes)\\\");for(var e=s(t.length),r=s(16),i=0;i<t.length;i+=16)o(t,r,0,i,i+16),o(r=this._aes.encrypt(r),e,i);return e},I.prototype.decrypt=function(t){if((t=n(t)).length%16!=0)throw new Error(\\\"invalid ciphertext size (must be multiple of 16 bytes)\\\");for(var e=s(t.length),r=s(16),i=0;i<t.length;i+=16)o(t,r,0,i,i+16),o(r=this._aes.decrypt(r),e,i);return e};var x=function(t,e){if(!(this instanceof x))throw Error(\\\"AES must be instanitated with `new`\\\");if(this.description=\\\"Cipher Block Chaining\\\",this.name=\\\"cbc\\\",e){if(16!=e.length)throw new Error(\\\"invalid initialation vector size (must be 16 bytes)\\\")}else e=s(16);this._lastCipherblock=n(e,!0),this._aes=new K(t)};x.prototype.encrypt=function(t){if((t=n(t)).length%16!=0)throw new Error(\\\"invalid plaintext size (must be multiple of 16 bytes)\\\");for(var e=s(t.length),r=s(16),i=0;i<t.length;i+=16){o(t,r,0,i,i+16);for(var a=0;a<16;a++)r[a]^=this._lastCipherblock[a];this._lastCipherblock=this._aes.encrypt(r),o(this._lastCipherblock,e,i)}return e},x.prototype.decrypt=function(t){if((t=n(t)).length%16!=0)throw new Error(\\\"invalid ciphertext size (must be multiple of 16 bytes)\\\");for(var e=s(t.length),r=s(16),i=0;i<t.length;i+=16){o(t,r,0,i,i+16),r=this._aes.decrypt(r);for(var a=0;a<16;a++)e[i+a]=r[a]^this._lastCipherblock[a];o(t,this._lastCipherblock,0,i,i+16)}return e};var A=function(t,e,r){if(!(this instanceof A))throw Error(\\\"AES must be instanitated with `new`\\\");if(this.description=\\\"Cipher Feedback\\\",this.name=\\\"cfb\\\",e){if(16!=e.length)throw new Error(\\\"invalid initialation vector size (must be 16 size)\\\")}else e=s(16);r||(r=1),this.segmentSize=r,this._shiftRegister=n(e,!0),this._aes=new K(t)};A.prototype.encrypt=function(t){if(t.length%this.segmentSize!=0)throw new Error(\\\"invalid plaintext size (must be segmentSize bytes)\\\");for(var e,r=n(t,!0),i=0;i<r.length;i+=this.segmentSize){e=this._aes.encrypt(this._shiftRegister);for(var s=0;s<this.segmentSize;s++)r[i+s]^=e[s];o(this._shiftRegister,this._shiftRegister,0,this.segmentSize),o(r,this._shiftRegister,16-this.segmentSize,i,i+this.segmentSize)}return r},A.prototype.decrypt=function(t){if(t.length%this.segmentSize!=0)throw new Error(\\\"invalid ciphertext size (must be segmentSize bytes)\\\");for(var e,r=n(t,!0),i=0;i<r.length;i+=this.segmentSize){e=this._aes.encrypt(this._shiftRegister);for(var s=0;s<this.segmentSize;s++)r[i+s]^=e[s];o(this._shiftRegister,this._shiftRegister,0,this.segmentSize),o(t,this._shiftRegister,16-this.segmentSize,i,i+this.segmentSize)}return r};var U=function(t,e){if(!(this instanceof U))throw Error(\\\"AES must be instanitated with `new`\\\");if(this.description=\\\"Output Feedback\\\",this.name=\\\"ofb\\\",e){if(16!=e.length)throw new Error(\\\"invalid initialation vector size (must be 16 bytes)\\\")}else e=s(16);this._lastPrecipher=n(e,!0),this._lastPrecipherIndex=16,this._aes=new K(t)};U.prototype.encrypt=function(t){for(var e=n(t,!0),r=0;r<e.length;r++)16===this._lastPrecipherIndex&&(this._lastPrecipher=this._aes.encrypt(this._lastPrecipher),this._lastPrecipherIndex=0),e[r]^=this._lastPrecipher[this._lastPrecipherIndex++];return e},U.prototype.decrypt=U.prototype.encrypt;var P=function(t){if(!(this instanceof P))throw Error(\\\"Counter must be instanitated with `new`\\\");0!==t&&!t&&(t=1),\\\"number\\\"==typeof t?(this._counter=s(16),this.setValue(t)):this.setBytes(t)};P.prototype.setValue=function(t){if(\\\"number\\\"!=typeof t||parseInt(t)!=t)throw new Error(\\\"invalid counter value (must be an integer)\\\");if(t>Number.MAX_SAFE_INTEGER)throw new Error(\\\"integer value out of safe range\\\");for(var e=15;e>=0;--e)this._counter[e]=t%256,t=parseInt(t/256)},P.prototype.setBytes=function(t){if(16!=(t=n(t,!0)).length)throw new Error(\\\"invalid counter bytes size (must be 16 bytes)\\\");this._counter=t},P.prototype.increment=function(){for(var t=15;t>=0;t--){if(255!==this._counter[t]){this._counter[t]++;break}this._counter[t]=0}};var R=function(t,e){if(!(this instanceof R))throw Error(\\\"AES must be instanitated with `new`\\\");this.description=\\\"Counter\\\",this.name=\\\"ctr\\\",e instanceof P||(e=new P(e)),this._counter=e,this._remainingCounter=null,this._remainingCounterIndex=16,this._aes=new K(t)};R.prototype.encrypt=function(t){for(var e=n(t,!0),r=0;r<e.length;r++)16===this._remainingCounterIndex&&(this._remainingCounter=this._aes.encrypt(this._counter._counter),this._remainingCounterIndex=0,this._counter.increment()),e[r]^=this._remainingCounter[this._remainingCounterIndex++];return e},R.prototype.decrypt=R.prototype.encrypt;var B={AES:K,Counter:P,ModeOfOperation:{ecb:I,cbc:x,cfb:A,ofb:U,ctr:R},utils:{hex:l,utf8:h},padding:{pkcs7:{pad:function(t){var e=16-(t=n(t,!0)).length%16,r=s(t.length+e);o(t,r);for(var i=t.length;i<r.length;i++)r[i]=e;return r},strip:function(t){if((t=n(t,!0)).length<16)throw new Error(\\\"PKCS#7 invalid length\\\");var e=t[t.length-1];if(e>16)throw new Error(\\\"PKCS#7 padding byte out of range\\\");for(var r=t.length-e,i=0;i<e;i++)if(t[r+i]!==e)throw new Error(\\\"PKCS#7 invalid padding byte\\\");var a=s(r);return o(t,a,0,0,r),a}}},_arrayTest:{coerceArray:n,createArray:s,copyArray:o}};t.exports=B}()}(t0);var S0=t0.exports;const H=F0(S0);function calculateKey(t){const e=H.utils.utf8.toBytes(\\\"qwertyuioplkjhgf\\\"),r=H.utils.utf8.toBytes(t),i=H.padding.pkcs7.pad(r),n=new H.ModeOfOperation.ecb(e).encrypt(i);return H.utils.hex.fromBytes(n)}function sendRequest(t,e,r=null,i={}){const n={accept:\\\"*/*\\\",\\\"accept-language\\\":\\\"en-GB,en;q=0.9\\\",origin:\\\"https://fastvideosave.net\\\",referer:\\\"https://fastvideosave.net/\\\",\\\"sec-fetch-dest\\\":\\\"empty\\\",\\\"sec-fetch-mode\\\":\\\"cors\\\",\\\"sec-fetch-site\\\":\\\"cross-site\\\",\\\"user-agent\\\":\\\"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/104.0.0.0 Safari/537.36\\\"};try{const s={method:t,headers:{...n,...i},...\\\"POST\\\"===t&&r&&{body:r}};let o=\\\"\\\";if(\\\"undefined\\\"!=typeof fetch2){if(o=fetch2(t,e,s),!o)return null;const r=JSON.parse(o);return{url:r.url,statusCode:r.statusCode,headers:JSON.parse(r.headers)||{},body:r.body}}return o=fetch(e,s),o?{url:e,statusCode:0,headers:{},body:o}:null}catch(t){return logE(\\\"mockBrowserRequest failed:\\\",t?.message,t?.stack),null}}function getUrl(){return\\\"function\\\"==typeof getInputUrl?getInputUrl():\\\"_atlasv_url_\\\"}function getParamFromUrl(t,e){try{const r=new RegExp(e+\\\"=([^&]+)\\\"),i=t.match(r);if(i&&i.length>1)return i[1]}catch(t){return logError(\\\"Get Param Failed\\\",t.stack),null}}function decodeCacheKey(t){let e=t.split(\\\"=\\\")[0];return e.length%4!=0&&(e+=\\\"==\\\"),base64Decode(e)}function getMediaIdFromUrl(t){if(!t)return null;let e=getParamFromUrl(t,\\\"ig_cache_key\\\");return e?decodeCacheKey(decodeURIComponent(e)):null}function getUserName(t){if(!t||\\\"string\\\"!=typeof t)return null;if(t.includes(\\\"/stories/highlights/\\\"))return null;const e=t.match(/\\\\/stories\\\\/([^/?]+)/);return e&&e[1]||\\\"\\\"}function getFastvideosaveNetParseResult(t){const e=sendRequest(\\\"GET\\\",\\\"https://api.videodropper.app/allinone\\\",null,{url:calculateKey(t)}),r=e?.body?JSON.parse(e.body):{},i=r?.video||[],n=r?.image||[],s=[];for(const t of i){let e=t.video,r=t.thumbnail,i=getMediaIdFromUrl(r||e);s.push({itemId:i||\\\"\\\",mediaUrl:e,displayUrl:r,isVideo:!0})}for(const t of n){const e=t,r=getMediaIdFromUrl(e);s.push({itemId:r||\\\"\\\",mediaUrl:e,displayUrl:e,isVideo:!1})}if(0===s.length)return null;let o={parseClient:\\\"fastvideosave.net\\\",basicInfo:{displayUrl:s[0].displayUrl},nodes:s};const a=getUserName(t);return a&&(o.userProfile={username:a}),o}function main(t=getUrl()){try{let e=getFastvideosaveNetParseResult(t);return JSON.stringify(e)}catch(t){return logE(\\\"Parse fastvideosave.net response failed:\\\",t?.message,t?.stack),\\\"\\\"}}main();\"\n  },\n  {\n    \"name\": \"ummy_spider\",\n    \"js\": \"var crypto,fetchKeys,isAndroid=\\\"undefined\\\"!=typeof inAndroid;function send(t,e,r){return isAndroid?fetch(t,r):require(\\\"sync-request\\\")(e,t,r).getBody().toString()}function base64url(t){let e=require(\\\"crypto-js\\\").enc.Base64.stringify(t);return e=(e=(e=e.replace(/=+$/,\\\"\\\")).replace(/\\\\+/g,\\\"-\\\")).replace(/\\\\//g,\\\"_\\\")}function parseUrl(t){var e,t=t.replace(/^https?:\\\\/\\\\//,\\\"\\\"),r=t.indexOf(\\\"/\\\"),t=-1===r?(e=t,\\\"/\\\"):(e=t.substring(0,r),t.substring(r));return{hostname:e,pathname:t}}function parseInstagramStoriesUrl(t){if(\\\"string\\\"!=typeof t)throw new Error(\\\"URL must be a string\\\");t.startsWith(\\\"http://\\\")||t.startsWith(\\\"https://\\\")||(t=\\\"https://\\\"+t);try{var e=parseUrl(t).pathname;if(e.match(/\\\\/(p|reel)\\\\/([^\\\\/]+)/))return{url:t,type:\\\"media\\\"};var r,s=e.match(/\\\\/stories\\\\/([^\\\\/]+)(?:\\\\/(\\\\d+))?/);if(s)return r=s[1],s[2]?{url:t,type:\\\"story\\\"}:{username:r,type:\\\"stories\\\"};throw new Error(\\\"Not a valid Instagram Stories, Post, or Reel URL\\\")}catch(t){throw new Error(\\\"Invalid URL: \\\"+t.message)}}function getUserName(t){var e,r,s;return\\\"string\\\"==typeof t&&-1!==(t=0!==t.indexOf(\\\"http://\\\")&&0!==t.indexOf(\\\"https://\\\")?\\\"https://\\\"+t:t).indexOf(\\\"instagram.com\\\")&&-1!==(e=t.indexOf(\\\"/stories/\\\"))&&(e=(t=t.substring(e+9)).indexOf(\\\"/\\\"),r=t.indexOf(\\\"?\\\"),s=t.length,-1!==e&&(s=e),t.substring(0,s=-1!==r&&r<s?r:s))||\\\"\\\"}function getStoryId(t){var e;return\\\"string\\\"==typeof t&&-1!==(t=0!==t.indexOf(\\\"http://\\\")&&0!==t.indexOf(\\\"https://\\\")?\\\"https://\\\"+t:t).indexOf(\\\"instagram.com\\\")&&-1!==(e=t.indexOf(\\\"/stories/\\\"))&&-1!==(e=(t=t.substring(e+9)).indexOf(\\\"/\\\"))&&((t=-1!==(e=(t=t.substring(e+1)).indexOf(\\\"?\\\"))?t.substring(0,e):t).endsWith(\\\"/\\\")&&(t=t.substring(0,t.length-1)),/^\\\\d+$/.test(t))?t:\\\"\\\"}function getUrl(){return\\\"undefined\\\"!=typeof inAndroid?\\\"_atlasv_url_\\\":\\\"https://www.instagram.com/p/DOVTJg9gdam/?utm_source=ig_web_copy_link&igsh=MzRlODBiNWFlZA==\\\"}function buildRequestBody(t){var e,r=[];for(e in t){var s=encodeURIComponent(e),a=encodeURIComponent(t[e]);r.push(s+\\\"=\\\"+a)}return r.join(\\\"&\\\")}function utf8Encode(e){var r=[];for(let t=0;t<e.length;t++){var s,a,n=e.charCodeAt(t);n<128?r.push(n):n<2048?(r.push(192|n>>6),r.push(128|63&n)):n<55296||57344<=n?(r.push(224|n>>12),r.push(128|n>>6&63),r.push(128|63&n)):t+1<e.length&&(s=n,a=e.charCodeAt(++t),r.push(240|(n=65536+((1023&s)<<10|1023&a))>>18),r.push(128|n>>12&63),r.push(128|n>>6&63),r.push(128|63&n))}return new Uint8Array(r)}function sha256(t){function p(t,e){return t>>>e|t<<32-e}var h=[1779033703,3144134277,1013904242,2773480762,1359893119,2600822924,528734635,1541459225],l=[1116352408,1899447441,3049323471,3921009573,961987163,1508970993,2453635748,2870763221,3624381080,310598401,607225278,1426881987,1925078388,2162078206,2614888103,3248222580,3835390401,4022224774,264347078,604807628,770255983,1249150122,1555081692,1996064986,2554220882,2821834349,2952996808,3210313671,3336571891,3584528711,113926993,338241895,666307205,773529912,1294757372,1396182291,1695183700,1986661051,2177026350,2456956037,2730485921,2820302411,3259730800,3345764771,3516065817,3600352804,4094571909,275423344,430227734,506948616,659060556,883997877,958139571,1322822218,1537002063,1747873779,1955562222,2024104815,2227730452,2361852424,2428436474,2756734187,3204031479,3329325298],e=8*(t=\\\"string\\\"==typeof t?utf8Encode(t):t).length,r=new Uint8Array(t.length+1+(64-(t.length+9)%64)%64+8),m=(r.set(t),r[t.length]=128,new DataView(r.buffer));m.setUint32(r.length-4,e,!1);for(let d=0;d<r.length;d+=64){var c=new Array(64);for(let t=0;t<16;t++)c[t]=m.getUint32(d+4*t,!1);for(let t=16;t<64;t++){var f=p(c[t-15],7)^p(c[t-15],18)^c[t-15]>>>3,g=p(c[t-2],17)^p(c[t-2],19)^c[t-2]>>>10;c[t]=c[t-16]+f+c[t-7]+g>>>0}let[e,r,s,a,n,i,o,u]=h;for(let t=0;t<64;t++){var y=p(n,6)^p(n,11)^p(n,25),v=n&i^~n&o,y=u+y+v+l[t]+c[t]>>>0,v=p(e,2)^p(e,13)^p(e,22),O=e&r^e&s^r&s;u=o,o=i,i=n,n=a+y>>>0,a=s,s=r,r=e,e=y+(v+O>>>0)>>>0}h[0]=h[0]+e>>>0,h[1]=h[1]+r>>>0,h[2]=h[2]+s>>>0,h[3]=h[3]+a>>>0,h[4]=h[4]+n>>>0,h[5]=h[5]+i>>>0,h[6]=h[6]+o>>>0,h[7]=h[7]+u>>>0}return h.map(t=>t.toString(16).padStart(8,\\\"0\\\")).join(\\\"\\\")}function buildJwt(e,r,s,a){e=JSON.stringify(e),r=JSON.stringify(r);if(isAndroid)return generateJwt(e,r,s,a);{var n=require(\\\"crypto-js\\\");let t;\\\"HS256\\\"===s&&(t=\\\"HmacSHA256\\\");s=base64url(n.enc.Utf8.parse(e))+\\\".\\\"+base64url(n.enc.Utf8.parse(r));return s+\\\".\\\"+base64url(n[t](s,a))}}function parseInsData(t){return((\\\"string\\\"==typeof t?JSON.parse(t):t).result||[]).reduce((t,e)=>{var r=getBestMediaItem(e.video_versions)?.url,s=getBestMediaItem(e.image_versions2.candidates)?.url;return(s||r)&&t.push({itemId:e.pk,displayUrl:s||r,mediaUrl:r||s,isVideo:null!=r}),t},[])}function parsePostReelData(t){t=\\\"string\\\"==typeof t?JSON.parse(t):t;let s=\\\"\\\";return{mediaItems:(Array.isArray(t)?t:[t]).map(t=>{!s&&t.meta&&t.meta.username&&(s=t.meta.username);var e=t.url&&0<t.url.length&&\\\"mp4\\\"===t.url[0].type;let r=null;return t.url&&0<t.url.length&&(r=t.url[0].url),{itemId:t.meta?t.meta.shortcode:null,displayUrl:t.thumb,mediaUrl:r,isVideo:e}}).filter(t=>t.mediaUrl&&t.itemId),userName:s}}function getBestMediaItem(t){return t&&0!==t.length?t.reduce((t,e)=>!t||e.width>t.width||e.height>t.height?e:t,null):null}void 0===crypto?crypto={createHash:function(t){if(\\\"sha256\\\"!==t)throw new Error(\\\"只支持 sha256 算法\\\");return{update:function(t){return this._data=t,this},digest:function(t){var e=sha256(this._data);return e}}}}:crypto.createHash||(crypto.createHash=function(t){if(\\\"sha256\\\"!==t)throw new Error(\\\"只支持 sha256 算法\\\");return{update:function(t){return this._data=t,this},digest:function(t){var e=sha256(this._data);return e}}}),void 0===fetchKeys&&(fetchKeys=()=>{var t=send(\\\"https://d38otkd9bhckry.cloudfront.net/ummy.json\\\",\\\"GET\\\");return logD(t,\\\"response\\\"),JSON.parse(t)});var getUmmSpiderParse=()=>{try{var s=fetchKeys(),a=getUrl(),n=parseInstagramStoriesUrl(a),i=(new Date).getTime(),o=n.type;delete n.type;let e,r;if(\\\"media\\\"===o){var t=crypto.createHash(\\\"sha256\\\").update(n.url+i+s?.data?.crypto?.key).digest(\\\"hex\\\"),u={body_type:\\\"application/x-www-form-urlencoded;charset=UTF-8\\\",body_content:buildRequestBody({sf_url:a,ts:i,_ts:s?.data?.params?._ts,_tsc:s?.data?.params?._tsc,_s:t})},d=parsePostReelData(send(\\\"https://ummy.net/api/convert\\\",\\\"POST\\\",{headers:s?.data?.headers,body:JSON.stringify(u)}));e=d.mediaItems,r=d.userName}else{var p=crypto.createHash(\\\"sha256\\\").update(JSON.stringify(n)+i+s?.data?.crypto?.key).digest(\\\"hex\\\"),h={...n,ts:i,_ts:s?.data?.params?._ts,_tsc:s?.data?.params?._tsc,_s:p};let t=\\\"https://ummy.net/api/v1/instagram/stories\\\";var l=send(t=\\\"story\\\"===o?\\\"https://ummy.net/api/v1/instagram/story\\\":t,s?.data?.method,{method:s?.data?.method,headers:s?.data?.headers,body:JSON.stringify(h)});e=parseInsData(l),r=getUserName(a)}var m={parseClient:\\\"spider(ummy.com)\\\",nodes:e,userProfile:{userName:r}};return logD(m,\\\"insData\\\"),JSON.stringify(m)}catch(t){return logD(\\\"ERROR\\\",t),401===t.statusCode&&send(\\\"https://9pmu53ddg1.execute-api.us-east-1.amazonaws.com/v1/keys/refresh_key\\\",\\\"POST\\\",{method:\\\"POST\\\",headers:{\\\"Content-Type\\\":\\\"application/json\\\"},body:JSON.stringify({app:\\\"ummy\\\"})}),JSON.stringify({error:\\\"ummy parse response failed: \\\"+t})}};getUmmSpiderParse();\"\n  },\n  {\n    \"name\": \"sss_in\",\n    \"js\": \"function runSssinstagramParse(){\\\"use strict\\\";var a=\\\"https://sssinstagram.com\\\",i=a+\\\"/en1\\\",e=\\\"https://api-wh.sssinstagram.com\\\",o=e+\\\"/api/v1/instagram/story\\\",u=e+\\\"/api/v1/instagram/stories\\\",l=e+\\\"/api/convert\\\",s=\\\"c4bf420504b206b5b3986206bbec04d34f67ff504fa11ced2b003265b86d2e85\\\",c=1781695801126,d=\\\"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36\\\";function f(){\\\"undefined\\\"!=typeof logE&&logE.apply(null,arguments)}function p(e,t,r,n){var s,a,n={method:e,headers:function(e){var t,r={accept:\\\"*/*\\\",\\\"accept-language\\\":\\\"en-US,en;q=0.9,zh-CN;q=0.8\\\",\\\"cache-control\\\":\\\"no-cache\\\",\\\"user-agent\\\":d};for(t in e)Object.prototype.hasOwnProperty.call(e,t)&&(r[t]=e[t]);return r}(n||{})};r&&(n.body=r);try{return\\\"undefined\\\"!=typeof fetch2?(s=fetch2(e,t,n),{statusCode:(a=JSON.parse(s)).statusCode,headers:function(e){if(!e)return{};if(\\\"object\\\"==typeof e)return e;try{return JSON.parse(String(e))||{}}catch(e){return{}}}(a.headers),body:a.body}):{statusCode:0,headers:{},body:fetch(t,n)}}catch(e){return f(\\\"sssinstagram request failed:\\\",e&&e.message,e&&e.stack),null}}function n(e){e=String(e||\\\"\\\").trim();return e=0!==e.indexOf(\\\"http://\\\")&&0!==e.indexOf(\\\"https://\\\")?\\\"https://\\\"+e:e}function h(e){var t,e=n(e),r=0<=(r=e.indexOf(\\\"://\\\"))?e.indexOf(\\\"/\\\",r+3):e.indexOf(\\\"/\\\");return r<0?\\\"/\\\":0<=(t=e.indexOf(\\\"?\\\",r))?e.slice(r,t):e.slice(r)}function g(e){var e=h(e),t=\\\"/stories/\\\",r=e.indexOf(t);return r<0?\\\"\\\":0<=(t=e.indexOf(\\\"/\\\",r+=t.length))?e.slice(r,t):e.slice(r)}function k(e,t){return e>>>t|e<<32-t}function m(e){var t=[1116352408,1899447441,3049323471,3921009573,961987163,1508970993,2453635748,2870763221,3624381080,310598401,607225278,1426881987,1925078388,2162078206,2614888103,3248222580,3835390401,4022224774,264347078,604807628,770255983,1249150122,1555081692,1996064986,2554220882,2821834349,2952996808,3210313671,3336571891,3584528711,113926993,338241895,666307205,773529912,1294757372,1396182291,1695183700,1986661051,2177026350,2456956037,2730485921,2820302411,3259730800,3345764771,3516065817,3600352804,4094571909,275423344,430227734,506948616,659060556,883997877,958139571,1322822218,1537002063,1747873779,1955562222,2024104815,2227730452,2361852424,2428436474,2756734187,3204031479,3329325298],r=[1779033703,3144134277,1013904242,2773480762,1359893119,2600822924,528734635,1541459225],n=e.slice(0),e=8*n.length;for(n.push(128);n.length%64!=56;)n.push(0);var s,a=Math.floor(e/4294967296),e=e>>>0;for(n.push(a>>>24&255,a>>>16&255,a>>>8&255,255&a),n.push(e>>>24&255,e>>>16&255,e>>>8&255,255&e),s=0;s<n.length;s+=64){for(var i=[],o=0;o<16;o++){var u=s+4*o;i[o]=(n[u]<<24|n[u+1]<<16|n[u+2]<<8|n[u+3])>>>0}for(o=16;o<64;o++){var l=(k(i[o-15],7)^k(i[o-15],18)^i[o-15]>>>3)>>>0,c=(k(i[o-2],17)^k(i[o-2],19)^i[o-2]>>>10)>>>0;i[o]=i[o-16]+l+i[o-7]+c>>>0}var d=r[0],f=r[1],p=r[2],h=r[3],g=r[4],m=r[5],y=r[6],v=r[7];for(o=0;o<64;o++)var b=v+((k(g,6)^k(g,11)^k(g,25))>>>0)+((g&m^~g&y)>>>0)+t[o]+i[o]>>>0,S=(d&f^d&p^f&p)>>>0,v=y,y=m,m=g,g=h+b>>>0,h=p,p=f,f=d,d=b+(((k(d,2)^k(d,13)^k(d,22))>>>0)+S>>>0)>>>0;r[0]=r[0]+d>>>0,r[1]=r[1]+f>>>0,r[2]=r[2]+p>>>0,r[3]=r[3]+h>>>0,r[4]=r[4]+g>>>0,r[5]=r[5]+m>>>0,r[6]=r[6]+y>>>0,r[7]=r[7]+v>>>0}for(var _=[],O=0;O<r.length;O++)_.push(r[O]>>>24&255,r[O]>>>16&255,r[O]>>>8&255,255&r[O]);return _}function y(e,t){var r=function(e){for(var t=[],r=String(e||\\\"\\\"),n=0;n+1<r.length;n+=2)t.push(255&parseInt(r.slice(n,n+2),16));return t}(t);for(64<r.length&&(r=m(r));r.length<64;)r.push(0);for(var n=[],s=[],a=0;a<64;a++)n.push(92^r[a]),s.push(54^r[a]);for(var i=m(n.concat(m(s.concat(function(e){for(var t=String(e||\\\"\\\"),r=[],n=0;n<t.length;n++){var s=t.charCodeAt(n);s<128?r.push(s):(s<2048?r.push(192|s>>6):(r.push(224|s>>12),r.push(128|s>>6&63)),r.push(128|63&s))}return r}(e))))),o=\\\"\\\",u=0;u<i.length;u++)o+=(i[u]+256).toString(16).slice(1);return o}function v(e){var t,r=(new Date).getTime(),n={};for(t in e)Object.prototype.hasOwnProperty.call(e,t)&&(n[t]=e[t]);return n.ts=r,n._ts=c,n._tsc=0,n._sv=2,n._s=y(function(e){var t,r=[];for(t in e)Object.prototype.hasOwnProperty.call(e,t)&&r.push(t);r.sort();for(var n=\\\"{\\\",s=0;s<r.length;s++)0<s&&(n+=\\\",\\\"),t=r[s],n+=JSON.stringify(t)+\\\":\\\"+JSON.stringify(e[t]);return n+\\\"}\\\"}(e)+r,s),n}function b(e){if(!e||!e.length)return null;for(var t=null,r=0;r<e.length;r++){var n=e[r];n&&(!t||Number(n.width||0)*Number(n.height||0)>Number(t.width||0)*Number(t.height||0))&&(t=n)}return t}function S(e){return e&&(e.url_downloadable||e.url_wrapped||e.url)||\\\"\\\"}function _(e){return e&&(e.url||e.url_wrapped||e.url_downloadable)||\\\"\\\"}function t(e){var t,r,n,s=0===(s=h(t=e)).indexOf(\\\"/stories/\\\")?0<=(r=(s=s.slice(\\\"/stories/\\\".length)).indexOf(\\\"/\\\"))&&0<s.slice(r+1).length?{type:\\\"story\\\",endpoint:o,body:{url:t}}:{type:\\\"stories\\\",endpoint:u,body:{username:g(t)}}:{type:\\\"media\\\",endpoint:l,body:{target_url:t}};return\\\"stories\\\"!==s.type||s.body.username?(n=(t=p(\\\"POST\\\",s.endpoint,JSON.stringify(v(s.body)),(r={accept:\\\"application/json, text/plain, */*\\\",\\\"content-type\\\":\\\"application/json\\\",origin:a,referer:i},\\\"undefined\\\"!=typeof atlasSssInstagramWhToken&&atlasSssInstagramWhToken&&(r[\\\"x-token\\\"]=atlasSssInstagramWhToken),\\\"undefined\\\"!=typeof atlasSssInstagramCfToken&&atlasSssInstagramCfToken&&(r[\\\"wh-cf-token\\\"]=atlasSssInstagramCfToken),r)))&&function(e){try{return JSON.parse(String(e||\\\"\\\"))}catch(e){return null}}(t.body))?\\\"CAPTCHA_REQUIRED\\\"===n.code?(f(\\\"sssinstagram captcha required\\\"),\\\"\\\"):n.error||400<=t.statusCode?(f(\\\"sssinstagram api failed:\\\",t&&t.statusCode,JSON.stringify(n).slice(0,200)),\\\"\\\"):(s=\\\"media\\\"===s.type?function(e){for(var t=e&&\\\"number\\\"==typeof e.length?e:[e],r=[],n=\\\"\\\",s=0;s<t.length;s++){var a,i=t[s];i&&(!n&&i.meta&&i.meta.username&&(n=i.meta.username),a=i.url&&i.url[0])&&a.url&&r.push({itemId:String(i.meta&&i.meta.shortcode||r.length),displayUrl:i.thumb||a.url,mediaUrl:a.url,isVideo:\\\"mp4\\\"===a.type,originalMediaUrl:a.url,takenAt:i.meta&&(i.meta.taken_at||i.meta.taken_at_ts)||null})}return{parseClient:\\\"quickjs(ssinstagram.com)\\\",nodes:r,userProfile:{userName:n}}}(n):function(e,t){for(var r=e&&e.result,n=(r=(r=!r&&e&&\\\"number\\\"==typeof e.length?e:r)||[],[]),s=g(t),a=0;a<r.length;a++){var i,o,u,l=r[a];l&&(!s&&l.user&&l.user.username&&(s=l.user.username),i=b(l.image_versions2&&l.image_versions2.candidates||l.image_versions||l.images),u=S(o=b(l.video_versions||l.videos))||S(i))&&n.push({itemId:String(l.pk||l.id||l.code||n.length),displayUrl:S(i)||u,mediaUrl:u,isVideo:!!o,originalMediaUrl:_(o)||_(i)||u,takenAt:l.taken_at||l.taken_at_ts||null})}return{parseClient:\\\"quickjs(ssinstagram.com)\\\",nodes:n,userProfile:{userName:s}}}(n,e))&&s.nodes&&s.nodes.length?JSON.stringify(s):(f(\\\"sssinstagram parse produced empty nodes:\\\",t&&t.statusCode),\\\"\\\"):(f(\\\"sssinstagram empty response:\\\",t&&t.statusCode,t&&String(t.body).slice(0,120)),\\\"\\\"):(f(\\\"sssinstagram username missing:\\\",e),\\\"\\\")}e=\\\"undefined\\\"!=typeof inAndroid&&\\\"undefined\\\"!=typeof atlasJsInput?atlasJsInput:\\\"_atlasv_url_\\\";try{return(e=n(e))&&\\\"https://_atlasv_url_\\\"!==e?t(e):\\\"\\\"}catch(e){return f(\\\"sssinstagram parse failed:\\\",e&&e.message,e&&e.stack),\\\"\\\"}}runSssinstagramParse();\"\n  },\n  {\n    \"name\": \"snap_Ins\",\n    \"js\": \"function runSnapInstaToParse(){\\\"use strict\\\";var t,e,n,r,a,o,i,s,c=\\\"https://snap-insta.to\\\",l=c+\\\"/en\\\",u=c+\\\"/api/ajaxSearch\\\",d=\\\"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36\\\";function f(){\\\"undefined\\\"!=typeof logE&&logE.apply(null,arguments)}function h(t){for(var e=String(null==t?\\\"\\\":t),n=0,r=e.length;n<r&&S(e.charAt(n));)n++;for(;n<r&&S(e.charAt(r-1));)r--;return e.slice(n,r)}function p(t,e,n,r){var a,o,r={method:t,headers:function(t,e){var n,r={};for(n in t)Object.prototype.hasOwnProperty.call(t,n)&&(r[n]=t[n]);for(n in e)Object.prototype.hasOwnProperty.call(e,n)&&(r[n]=e[n]);return r}({accept:\\\"*/*\\\",\\\"accept-language\\\":\\\"en-US,en;q=0.9\\\",\\\"cache-control\\\":\\\"no-cache\\\",pragma:\\\"no-cache\\\",\\\"user-agent\\\":d},r||{}),redirect:\\\"follow\\\",followRedirects:!0};n&&(r.body=n);try{return\\\"undefined\\\"!=typeof fetch2?(a=fetch2(t,e,r),{url:(o=JSON.parse(a)).url||e,statusCode:o.statusCode,headers:function(t){if(!t)return{};if(\\\"object\\\"==typeof t)return t;try{return JSON.parse(String(t))||{}}catch(t){return{}}}(o.headers),body:o.body}):{url:e,statusCode:0,headers:{},body:fetch(e,r)}}catch(t){return f(\\\"snap-insta.to request failed:\\\",t&&t.message,t&&t.stack),null}}function g(t){for(var e,n,r,a=String(t||\\\"\\\"),t=String.fromCharCode(92),o=[[t+\\\"u0026\\\",\\\"&\\\"],[t+\\\"/\\\",\\\"/\\\"],[t+'\\\"','\\\"'],[\\\"&amp;\\\",\\\"&\\\"],[\\\"&quot;\\\",'\\\"'],[\\\"&#039;\\\",\\\"'\\\"],[\\\"&#39;\\\",\\\"'\\\"],[\\\"&lt;\\\",\\\"<\\\"],[\\\"&gt;\\\",\\\">\\\"]],i=0;i<o.length;i++)e=a,n=o[i][0],r=o[i][1],e=String(e||\\\"\\\"),a=(n=String(n||\\\"\\\"))?e.split(n).join(r):e;return a}function m(t){for(var e=String(t||\\\"\\\"),n=\\\"\\\",r=!1,a=!1,o=0;o<e.length;o++){var i=e.charAt(o);\\\"<\\\"===i?(a||(n+=\\\" \\\"),a=r=!0):\\\">\\\"===i?(a||(n+=\\\" \\\"),a=!(r=!1)):r||(a=S(i)?(a||(n+=\\\" \\\"),!0):(n+=i,!1))}return h(g(n))}function y(t){return String(t||\\\"\\\").toLowerCase()}function S(t){t=String(t||\\\"\\\").charCodeAt(0);return 32===t||9===t||10===t||12===t||13===t}function v(t,e){for(var n=String(t||\\\"\\\"),r=y(n),a=y(e),o=r.indexOf(a);0<=o;){var i=0<o?r.charAt(o-1):\\\" \\\",s=r.charAt(o+a.length);if((\\\"<\\\"===i||\\\"/\\\"===i||S(i))&&(\\\"=\\\"===s||S(s))){for(var c=o+a.length;c<n.length&&S(n.charAt(c));)c++;if(\\\"=\\\"!==n.charAt(c))return\\\"\\\";for(c++;c<n.length&&S(n.charAt(c));)c++;var l,u,i=n.charAt(c);if('\\\"'===i||\\\"'\\\"===i)return g(0<=(u=n.indexOf(i,l=c+1))?n.slice(l,u):n.slice(l));for(u=l=c;u<n.length&&!S(n.charAt(u))&&\\\">\\\"!==n.charAt(u);)u++;return g(n.slice(l,u))}o=r.indexOf(a,o+a.length)}return\\\"\\\"}function x(t){t=h(g(t));return!t||\\\"#\\\"===t||/^javascript:/i.test(t)?\\\"\\\":0===t.indexOf(\\\"//\\\")?\\\"https:\\\"+t:0===t.indexOf(\\\"http://\\\")||0===t.indexOf(\\\"https://\\\")?t:\\\"/\\\"===t.charAt(0)?c+t:c+\\\"/\\\"+t}function b(t){t=String(t||\\\"\\\");return/(?:dl|i)\\\\.snapcdn\\\\.app\\\\/(?:get|photo)|cdninstagram\\\\.com|fbcdn\\\\.net|\\\\.mp4(?:[?&]|$)|\\\\.jpe?g(?:[?&]|$)|\\\\.webp(?:[?&]|$)|\\\\/(?:dl|download|fetch|photo|video|get)[/?]/i.test(t)}function k(t,e){var e=e+\\\"=\\\",t=String(t||\\\"\\\"),n=t.indexOf(e);if(n<0)return\\\"\\\";e=t.indexOf(\\\"&\\\",n+=e.length),e=0<=e?t.slice(n,e):t.slice(n);try{return decodeURIComponent(e)}catch(t){return e}}function O(t){for(var e=x(t),n=0;n<5;n++){var r=k(e,\\\"url\\\")||k(e,\\\"uri\\\")||k(e,\\\"u\\\");if(!r)break;e=g(r)}return e}function w(t,e,n){var t=String(t||\\\"\\\"),r=t.indexOf(e);if(r<0)return\\\"\\\";r+=e.length;e=t.indexOf(n,r);return e<0?\\\"\\\":t.slice(r,e)}function C(t,e){if(!t)return null;for(var n={parseClient:\\\"snap-insta.to\\\",source:e||\\\"\\\",basicInfo:{displayUrl:\\\"\\\",caption:\\\"\\\",takenAtTimestampInSeconds:0,commentCount:-1,starCount:-1},userProfile:{userName:\\\"\\\",fullName:\\\"\\\",profilePicUrl:\\\"\\\",ownerId:\\\"\\\"},nodes:[]},r=function(t){for(var e,n=String(t||\\\"\\\"),r=[],a=[],o=/<(li|div)\\\\b[^>]*class=[\\\"'][^\\\"']*(download-box|download-items|download-item|download)[^\\\"']*[\\\"'][^>]*>/gi;null!==(e=o.exec(n));)a.push({index:e.index,tag:e[1].toLowerCase()});if(0===a.length)return[n];for(var i=n.toLowerCase(),s=0;s<a.length;s++){var c=a[s].index,l=s+1<a.length?a[s+1].index:n.length,u=\\\"</\\\"+a[s].tag+\\\">\\\",d=i.indexOf(u,c);c<d&&d+u.length<l&&(l=d+u.length),r.push(n.slice(c,l))}return r}(t),a=[],o=0;o<r.length;o++){var i,s=function(t,e){if(t){for(var n=String(t).match(/<a\\\\b[\\\\s\\\\S]*?>/gi)||[],r=String(t).match(/<img\\\\b[\\\\s\\\\S]*?>/gi)||[],a=\\\"\\\",o=0;o<r.length&&(!(a=x(v(r[o],\\\"data-src\\\")||v(r[o],\\\"src\\\")))||!b(a));o++);for(b(a)||(a=\\\"\\\"),o=0;o<n.length;o++){var i,s,c=x(v(n[o],\\\"href\\\"));if(c&&b(c))return i=m(0<=(s=0<=(i=String(t).indexOf(n[o]))?String(t).indexOf(\\\"</a>\\\",i):-1)?String(t).slice(i+n[o].length,s):\\\"\\\"),{isVideo:s=/\\\\.mp4(?:[?&]|$)|video/i.test(c+\\\" \\\"+i+\\\" \\\"+t),itemId:String(e),mediaUrl:s?c:\\\"\\\",displayUrl:a,downloadUrl:c,originalUrl:O(c),originalDisplayUrl:O(a),label:i||(s?\\\"Download Video\\\":\\\"Download Photo\\\"),downloadHeader:{Referer:l,\\\"User-Agent\\\":d}}}}return null}(r[o],n.nodes.length);s&&!function(t,e){for(var n=0;n<t.length;n++)if(t[n]===e)return 1}(a,i=s.originalUrl||s.downloadUrl)&&(a.push(i),!n.basicInfo.displayUrl&&s.displayUrl&&(n.basicInfo.displayUrl=s.displayUrl),n.nodes.push(s))}return 0<n.nodes.length?n:null}function U(t,e){t=function(t){var e,n=[];for(e in t)Object.prototype.hasOwnProperty.call(t,e)&&n.push(encodeURIComponent(e)+\\\"=\\\"+encodeURIComponent(null==t[e]?\\\"\\\":String(t[e])));return n.join(\\\"&\\\")}({k_exp:e.kExp,k_token:e.kToken,q:t,t:\\\"media\\\",lang:e.kLang||\\\"en\\\",v:\\\"v2\\\",html:\\\"\\\"});return p(\\\"POST\\\",u,t,{accept:\\\"application/json, text/javascript, */*; q=0.01\\\",\\\"content-type\\\":\\\"application/x-www-form-urlencoded; charset=UTF-8\\\",origin:c,referer:l,\\\"sec-fetch-dest\\\":\\\"empty\\\",\\\"sec-fetch-mode\\\":\\\"cors\\\",\\\"sec-fetch-site\\\":\\\"same-origin\\\",\\\"x-requested-with\\\":\\\"XMLHttpRequest\\\"})}var A=\\\"undefined\\\"!=typeof inAndroid&&\\\"undefined\\\"!=typeof atlasJsInput?atlasJsInput:\\\"_atlasv_url_\\\";try{return(A=(s=h(g(s=A)))?0!==s.indexOf(\\\"http://\\\")&&0!==s.indexOf(\\\"https://\\\")?\\\"https://\\\"+s:s:\\\"\\\")&&\\\"https://_atlasv_url_\\\"!==A?(t=p(\\\"GET\\\",l,null,{accept:\\\"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8\\\",referer:c+\\\"/\\\",\\\"sec-fetch-dest\\\":\\\"document\\\",\\\"sec-fetch-mode\\\":\\\"navigate\\\",\\\"sec-fetch-site\\\":\\\"none\\\",\\\"upgrade-insecure-requests\\\":\\\"1\\\"}))&&t.body?400<=t.statusCode||/Just a moment|cf-chl|checking if the site connection is secure|verify you are human/i.test(String(t.body))?(f(\\\"snap-insta.to home blocked:\\\",t.statusCode,String(t.body).slice(0,160)),\\\"\\\"):(i=(i=w(o=t.body,'var k_lang=\\\"','\\\"'))||\\\"en\\\",(e={kExp:w(o,'k_exp=\\\"','\\\"'),kToken:w(o,'k_token=\\\"','\\\"'),kLang:i}).kExp&&e.kToken?(n=U(A,e))&&n.body?400<=n.statusCode||/Just a moment|cf-chl|checking if the site connection is secure|verify you are human/i.test(String(n.body))?(f(\\\"snap-insta.to ajaxSearch blocked:\\\",n.statusCode,String(n.body).slice(0,160)),\\\"\\\"):(r=function(t){try{return JSON.parse(String(t||\\\"\\\"))}catch(t){return null}}(n.body))&&\\\"ok\\\"===r.status?(a=C(function(t){if(t&&\\\"object\\\"==typeof t)for(var e=[\\\"data\\\",\\\"html\\\",\\\"result\\\",\\\"content\\\",\\\"code\\\",\\\"output\\\"],n=0;n<e.length;n++){var r=t[e[n]];if(\\\"string\\\"==typeof r&&/<(a|div|li|img|video)\\\\b/i.test(r))return g(r)}return\\\"\\\"}(r),u))&&a.nodes&&0!==a.nodes.length?JSON.stringify(a):(r.mess&&f(\\\"snap-insta.to no nodes:\\\",m(r.mess)),\\\"\\\"):(f(\\\"snap-insta.to ajaxSearch failed:\\\",String(n.body).slice(0,200)),\\\"\\\"):(f(\\\"snap-insta.to ajaxSearch request failed\\\"),\\\"\\\"):(f(\\\"snap-insta.to token extract failed\\\"),\\\"\\\")):(f(\\\"snap-insta.to home request failed\\\"),\\\"\\\"):\\\"\\\"}catch(t){return f(\\\"snap-insta.to parse failed:\\\",t&&t.message,t&&t.stack),\\\"\\\"}}runSnapInstaToParse();\"\n  },\n  {\n    \"name\": \"inflact_downloader\",\n    \"js\": \"function e(){\\\"use strict\\\";var e=\\\"https://inflact.com\\\",r=\\\"https://inflact.com/instagram-downloader/photo/\\\",t=\\\"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36\\\";function n(e){\\\"undefined\\\"!=typeof logE&&logE.apply(null,arguments)}function o(){\\\"undefined\\\"!=typeof logD&&logD.apply(null,arguments)}function i(e,r){return 0===String(e||\\\"\\\").indexOf(r)}function a(e){var r=String(e||\\\"\\\").charCodeAt(0);return 32===r||10===r||13===r||9===r||12===r}function l(e){return String(e||\\\"\\\").trim()}function s(e){if(!e)return{};if(\\\"object\\\"==typeof e)return e;try{return JSON.parse(String(e))||{}}catch(e){return{}}}function d(e,r,o,i){var a={method:e,headers:function(e,r){var t,n={};for(t in e)Object.prototype.hasOwnProperty.call(e,t)&&(n[t]=e[t]);for(t in r)Object.prototype.hasOwnProperty.call(r,t)&&(n[t]=r[t]);return n}({accept:\\\"*/*\\\",\\\"accept-language\\\":\\\"en-US,en;q=0.9\\\",\\\"cache-control\\\":\\\"no-cache\\\",\\\"user-agent\\\":t},i||{})};o&&(a.body=o);try{if(\\\"undefined\\\"!=typeof fetch2){var l=fetch2(e,r,a),d=JSON.parse(l);return{url:d.url,statusCode:d.statusCode,headers:s(d.headers),body:d.body}}return{url:r,statusCode:0,headers:{},body:fetch(r,a)}}catch(e){return n(\\\"inflact request failed:\\\",e&&e.message,e&&e.stack),null}}function u(e){var r=function(e){var r,t=String(\\\"set-cookie\\\").toLowerCase();for(r in e)if(Object.prototype.hasOwnProperty.call(e,r)&&String(r).toLowerCase()===t)return e[r];return\\\"\\\"}(e||{});if(!r)return\\\"\\\";var t,n=String(r).split(\\\",\\\"),o=[],i=\\\"\\\";for(t=0;t<n.length;t++){var a=l(n[t]),s=a.indexOf(\\\"=\\\"),d=a.indexOf(\\\";\\\");s>0&&(d<0||s<d)&&i?(o.push(i.split(\\\";\\\")[0]),i=a):i=i?i+\\\",\\\"+a:a}return i&&o.push(i.split(\\\";\\\")[0]),o.join(\\\"; \\\")}function f(e,r){for(var t=String(e||\\\"\\\"),n=t.toLowerCase(),o=String(r||\\\"\\\").toLowerCase(),i=n.indexOf(o);i>=0;){var l=i>0?n.charAt(i-1):\\\" \\\",s=n.charAt(i+o.length);if((a(l)||\\\"<\\\"===l||\\\"/\\\"===l)&&(\\\"=\\\"===s||a(s))){for(var d=i+o.length;d<t.length&&a(t.charAt(d));)d++;if(\\\"=\\\"===t.charAt(d)){for(d++;d<t.length&&a(t.charAt(d));)d++;var u=t.charAt(d);if('\\\"'===u||\\\"'\\\"===u){var f=t.indexOf(u,d+1);return f>=0?t.slice(d+1,f):\\\"\\\"}}}i=n.indexOf(o,i+o.length)}return\\\"\\\"}function c(e){var r=function(e){for(var r=String(e||\\\"\\\"),t=r.toLowerCase(),n=\\\"<\\\"+String(\\\"meta\\\").toLowerCase(),o=String(\\\"csrf-token\\\").toLowerCase(),i=t.indexOf(n);i>=0;){var a=r.indexOf(\\\">\\\",i+n.length);if(a<0)return\\\"\\\";var l=r.slice(i,a+1);if(!o||l.toLowerCase().indexOf(o)>=0)return l;i=t.indexOf(n,a+1)}return\\\"\\\"}(e);return f(r,\\\"content\\\")}function p(e){var r=String(e||\\\"\\\"),t=r.indexOf(\\\"window.serverTimeDelta\\\");if(t<0)return Math.floor(Date.now()/1e3);var n=r.slice(t,t+220),o=n.indexOf(\\\"-\\\");if(o<0)return Math.floor(Date.now()/1e3);for(var i=o+1;i<n.length&&a(n.charAt(i));)i++;for(var l=i;i<n.length&&n.charAt(i)>=\\\"0\\\"&&n.charAt(i)<=\\\"9\\\";)i++;var s=Number(n.slice(l,i));return s>0?s:Math.floor(Date.now()/1e3)}function h(e){var r=String(e||\\\"\\\");return i(r,\\\"//\\\")?\\\"https:\\\"+r:i(r,\\\"/\\\")?\\\"https://reelsvideo.io\\\"+r:r}function g(e){var r=h(e),t=r.indexOf(\\\"ssscdn.io/reelsvideo/\\\");if(t<0)return\\\"\\\";var n=r.slice(t+21),o=n.indexOf(\\\"/\\\");if(o<1||o>2)return\\\"\\\";var i=n.slice(0,o);if(\\\"a\\\"!==i&&\\\"p\\\"!==i)return\\\"\\\";var a=function(e){try{if(\\\"undefined\\\"!=typeof base64Decode)return base64Decode(e)||\\\"\\\"}catch(e){}return\\\"\\\"}(n.slice(o+1).split(\\\"?\\\")[0].split(\\\"#\\\")[0]);return j(a)?a:\\\"\\\"}function v(e){var r,t=String(e||\\\"\\\"),n=\\\"\\\",o=!1,i=\\\"\\\",s=!1;for(r=0;r<t.length;r++){var d=t.charAt(r);\\\"<\\\"===d?(o=!0,n+=\\\" \\\"):\\\">\\\"===d?o=!1:o||(n+=d)}for(n=n.split(\\\"&amp;\\\").join(\\\"&\\\").split(\\\"&nbsp;\\\").join(\\\" \\\"),r=0;r<n.length;r++){var u=n.charAt(r);a(u)?s||(i+=\\\" \\\",s=!0):(i+=u,s=!1)}return l(i)}function m(e,r,t){var n=String(e||\\\"\\\"),o=String(r||\\\"\\\");return o?n.split(o).join(t):n}function _(e){for(var r=String(e||\\\"\\\"),t=String.fromCharCode(92),n=[[t+\\\"u0026\\\",\\\"&\\\"],[t+\\\"/\\\",\\\"/\\\"],[t+'\\\"','\\\"'],[\\\"&amp;\\\",\\\"&\\\"],[\\\"&quot;\\\",'\\\"'],[\\\"&#039;\\\",\\\"'\\\"],[\\\"&#39;\\\",\\\"'\\\"],[\\\"&lt;\\\",\\\"<\\\"],[\\\"&gt;\\\",\\\">\\\"]],o=0;o<n.length;o++)r=m(r,n[o][0],n[o][1]);return r}function y(e,r){for(var t=String(e||\\\"\\\"),n=t.toLowerCase(),o=\\\"<\\\"+String(r||\\\"\\\").toLowerCase(),i=[],a=n.indexOf(o);a>=0;){var l=t.indexOf(\\\">\\\",a+o.length);if(l<0)break;i.push({start:a,end:l+1,tag:t.slice(a,l+1)}),a=n.indexOf(o,l+1)}return i}function w(e,r){var t,n=String(e||\\\"\\\"),o=\\\"\\\";for(t=0;t<n.length;t++){var i=n.charAt(t);if(a(i)){if(o===r)return!0;o=\\\"\\\"}else o+=i}return o===r}function b(e,r,t){var n=String(e||\\\"\\\").toLowerCase().indexOf(t,r.end);return n>=0?e.slice(r.end,n):\\\"\\\"}function S(e,r){for(var t=y(e,\\\"input\\\"),n=0;n<t.length;n++)if(f(t[n].tag,\\\"name\\\")===r||f(t[n].tag,\\\"id\\\")===r)return f(t[n].tag,\\\"value\\\");return\\\"\\\"}function x(e){var r,t=\\\"\\\";for(r=0;r<e;r++)t+=(Math.floor(256*Math.random())+256).toString(16).slice(1);return t}function O(e){var r,t=\\\"\\\";for(r=0;r<e.length;r++)t+=String.fromCharCode(e[r]);var n=\\\"\\\";for(r=0;r<t.length;r++)n+=String.fromCharCode(t.charCodeAt(r)^r%t.length);return n}function U(){var e,r=[[53,56,97,55,98,52,52,48],[97,48,102,50,97,55,48,55],[98,57,48,97,61,96,103,50],[52,54,58,49,101,55,96,50],[102,53,100,103,97,96,98,49],[100,52,50,59,61,96,101,50],[52,101,59,58,96,100,96,100],[102,103,59,102,102,53,50,49]],t=\\\"\\\";for(e=0;e<r.length;e++)t+=O(r[e]);return t}function C(e){var r,t=String(e||\\\"\\\"),n=[];for(r=0;r<t.length;r++){var o=t.charCodeAt(r);o<128?n.push(o):o<2048?(n.push(192|o>>6),n.push(128|63&o)):(n.push(224|o>>12),n.push(128|o>>6&63),n.push(128|63&o))}return n}function I(e,r){return e>>>r|e<<32-r}function k(e){var r=[1116352408,1899447441,3049323471,3921009573,961987163,1508970993,2453635748,2870763221,3624381080,310598401,607225278,1426881987,1925078388,2162078206,2614888103,3248222580,3835390401,4022224774,264347078,604807628,770255983,1249150122,1555081692,1996064986,2554220882,2821834349,2952996808,3210313671,3336571891,3584528711,113926993,338241895,666307205,773529912,1294757372,1396182291,1695183700,1986661051,2177026350,2456956037,2730485921,2820302411,3259730800,3345764771,3516065817,3600352804,4094571909,275423344,430227734,506948616,659060556,883997877,958139571,1322822218,1537002063,1747873779,1955562222,2024104815,2227730452,2361852424,2428436474,2756734187,3204031479,3329325298],t=[1779033703,3144134277,1013904242,2773480762,1359893119,2600822924,528734635,1541459225],n=e.slice(0),o=8*n.length;for(n.push(128);n.length%64!=56;)n.push(0);var i,a=Math.floor(o/4294967296),l=o>>>0;for(n.push(a>>>24&255,a>>>16&255,a>>>8&255,255&a),n.push(l>>>24&255,l>>>16&255,l>>>8&255,255&l),i=0;i<n.length;i+=64){var s,d=[];for(s=0;s<16;s++){var u=i+4*s;d[s]=(n[u]<<24|n[u+1]<<16|n[u+2]<<8|n[u+3])>>>0}for(s=16;s<64;s++){var f=(I(d[s-15],7)^I(d[s-15],18)^d[s-15]>>>3)>>>0,c=(I(d[s-2],17)^I(d[s-2],19)^d[s-2]>>>10)>>>0;d[s]=d[s-16]+f+d[s-7]+c>>>0}var p=t[0],h=t[1],g=t[2],v=t[3],m=t[4],_=t[5],y=t[6],w=t[7];for(s=0;s<64;s++){var b=w+((I(m,6)^I(m,11)^I(m,25))>>>0)+((m&_^~m&y)>>>0)+r[s]+d[s]>>>0,S=(p&h^p&g^h&g)>>>0;w=y,y=_,_=m,m=v+b>>>0,v=g,g=h,h=p,p=b+(((I(p,2)^I(p,13)^I(p,22))>>>0)+S>>>0)>>>0}t[0]=t[0]+p>>>0,t[1]=t[1]+h>>>0,t[2]=t[2]+g>>>0,t[3]=t[3]+v>>>0,t[4]=t[4]+m>>>0,t[5]=t[5]+_>>>0,t[6]=t[6]+y>>>0,t[7]=t[7]+w>>>0}for(var x=[],O=0;O<t.length;O++)x.push(t[O]>>>24&255,t[O]>>>16&255,t[O]>>>8&255,255&t[O]);return x}function P(e,r){var t=C(r);for(t.length>64&&(t=k(t));t.length<64;)t.push(0);var n,o=[],i=[];for(n=0;n<64;n++)o.push(92^t[n]),i.push(54^t[n]);return function(e){var r,t=\\\"\\\";for(r=0;r<e.length;r++)t+=(e[r]+256).toString(16).slice(1);return t}(k(o.concat(k(i.concat(C(e))))))}function A(e){var r,t=\\\"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/\\\",n=\\\"\\\";for(r=0;r<e.length;r+=3){var o=e[r]<<16|(r+1<e.length?e[r+1]:0)<<8|(r+2<e.length?e[r+2]:0);n+=t.charAt(o>>18&63),n+=t.charAt(o>>12&63),n+=r+1<e.length?t.charAt(o>>6&63):\\\"=\\\",n+=r+2<e.length?t.charAt(63&o):\\\"=\\\"}return n}function L(e){for(var r=String(e||\\\"\\\"),t=\\\"\\\",n=!1,o=\\\"\\\",i=!1,a=0;a<r.length;){var l=r.charAt(a);if(n)t+=l,i?i=!1:92===l.charCodeAt(0)?i=!0:l===o&&(n=!1),a++;else if('\\\"'!==l&&\\\"'\\\"!==l)if(l>=\\\"0\\\"&&l<=\\\"9\\\"||\\\"-\\\"===l){var s=a;for(\\\"-\\\"===l&&a++;a<r.length&&r.charAt(a)>=\\\"0\\\"&&r.charAt(a)<=\\\"9\\\";)a++;var d=r.slice(s,a),u=r.charAt(a);d.length>=16&&(\\\",\\\"===u||\\\"}\\\"===u||\\\"]\\\"===u)?t+='\\\"'+d+'\\\"':t+=d}else t+=l,a++;else n=!0,o=l,t+=l,a++}return JSON.parse(t)}function N(e){if(null==e)return\\\"\\\";var r=String(e);return r&&\\\"null\\\"!==r?r:\\\"\\\"}function j(e){var r=String(e||\\\"\\\").toLowerCase();return i(r,\\\"http://\\\")||i(r,\\\"https://\\\")}function T(e){var r=N(e);if(!r)return\\\"\\\";try{if(\\\"undefined\\\"!=typeof URL){var t=new URL(r).searchParams.get(\\\"url\\\");return t&&j(t)?t:r}}catch(e){return r}return r}function q(r){return{parseClient:r,source:e+\\\"/downloader/api/downloader/post/\\\",basicInfo:{displayUrl:\\\"\\\",takenAtTimestampInSeconds:0,caption:\\\"\\\",commentCount:-1,starCount:-1},userProfile:{profilePicUrl:\\\"\\\",userName:\\\"\\\",fullName:\\\"\\\",ownerId:\\\"\\\"},nodes:[]}}function M(e,r){var t=e&&e.dimensions;return Number(t&&t[r])||0}function D(e,r){if(!e)return r;var t=[],n=e.edge_sidecar_to_children&&e.edge_sidecar_to_children.edges;if(n&&n.length)for(var o=0;o<n.length;o++)n[o]&&t.push(n[o].node||n[o]);else e.children&&e.children.length&&(t=e.children);if(t.length){for(var i=0;i<t.length;i++)D(t[i],r);return r}var a=function(e){var r=String(e&&(e.__typename||e.type)||\\\"\\\").toLowerCase();return r.indexOf(\\\"video\\\")>=0?\\\"video\\\":r.indexOf(\\\"sidecar\\\")>=0||r.indexOf(\\\"gallery\\\")>=0?\\\"gallery\\\":e&&(!0===e.is_video||!0===e.isVideo||e.video_url||e.video)?\\\"video\\\":\\\"image\\\"}(e),l=\\\"video\\\"===a,s=_(N(e.download_url||e.downloadUrl||e.video_url||e.video||e.display_url)),d=_(N(e.display_url||e.image||e.thumbnail_src||e.preview));return s||d?(r.push({isVideo:l,itemId:N(e.id||e.post_id||r.length),mediaUrl:l?_(N(e.video_url||e.video||s)):\\\"\\\",displayUrl:d,downloadUrl:s,width:M(e,\\\"width\\\"),height:M(e,\\\"height\\\")}),r):r}function H(e){var r=e&&e.data&&e.data.post;if(o(\\\"inflact normalize post:\\\",\\\"hasPost=\\\",r?\\\"yes\\\":\\\"no\\\",\\\"status=\\\",e&&e.status,\\\"dataKeys=\\\",e&&e.data?Object.keys(e.data).join(\\\",\\\"):\\\"\\\"),!r)return null;var t=q(\\\"inflact.com(api)\\\"),n=r.owner||{};return D(r,t.nodes),t.basicInfo.id=N(r.id||r.post_id),t.basicInfo.displayUrl=t.nodes.length?N(t.nodes[0].displayUrl||t.nodes[0].downloadUrl):\\\"\\\",t.basicInfo.caption=function(e){var r=e&&e.edge_media_to_caption&&e.edge_media_to_caption.edges;return r&&r.length&&r[0]&&r[0].node?N(r[0].node.text):N(e&&(e.caption||e.title||e.description))}(r),t.basicInfo.takenAtTimestampInSeconds=Number(r.taken_at_timestamp)||0,t.basicInfo.commentCount=Number(r.edge_media_to_comment&&r.edge_media_to_comment.count)||-1,t.basicInfo.starCount=Number(r.edge_media_preview_like&&r.edge_media_preview_like.count||r.edge_liked_by&&r.edge_liked_by.count)||-1,t.userProfile.ownerId=N(n.id||n.pk),t.userProfile.userName=N(n.username),t.userProfile.fullName=N(n.full_name||n.fullName),t.userProfile.profilePicUrl=N(n.profile_pic_url||n.profilePicUrl),o(\\\"inflact normalize result:\\\",\\\"nodeCount=\\\",t.nodes.length,\\\"displayUrl=\\\",t.basicInfo.displayUrl,\\\"captionLen=\\\",t.basicInfo.caption.length),t}function J(e,r){var t=e&&(e.post||e.reel);if(!t)return null;var n=t.owner||{},o=q(r);o.basicInfo.id=N(t.id||t.post_id),o.basicInfo.displayUrl=N(t.url||t.display_url),o.basicInfo.takenAtTimestampInSeconds=Number(t.taken_at_timestamp||t.created_at||0),o.userProfile.ownerId=N(n.id||n.pk),o.userProfile.userName=N(n.username),o.userProfile.fullName=N(n.full_name),o.userProfile.profilePicUrl=N(n.profile_pic_url);var i=[],a=t.edge_sidecar_to_children&&t.edge_sidecar_to_children.edges;if(a&&a.length>0)for(var l=0;l<a.length;l++)a[l]&&a[l].node&&i.push(a[l].node);else i.push(t);for(var s=0;s<i.length;s++){var d=i[s]||{},u=Boolean(d.is_video);o.nodes.push({isVideo:u,itemId:N(d.id||d.post_id||s),mediaUrl:u?_(N(d.video_url||d.url||d.download_url)):\\\"\\\",displayUrl:_(N(d.thumbnail_src||d.display_url||d.url)),downloadUrl:_(N(d.download_url))})}return o}return function(a){try{if(null==a||\\\"\\\"===String(a).trim())return\\\"\\\";var l=function(e){var r=String(e||\\\"\\\").toLowerCase();return r.indexOf(\\\"/stories/\\\")>=0&&r.indexOf(\\\"/stories/highlights/\\\")<0?\\\"stories\\\":r.indexOf(\\\"/s/\\\")>=0||r.indexOf(\\\"/stories/highlights/\\\")>=0?\\\"highlights\\\":r.indexOf(\\\"/reel/\\\")>=0||r.indexOf(\\\"/p/\\\")>=0?\\\"post\\\":\\\"profile\\\"}(a);o(\\\"inflact parse start:\\\",\\\"target=\\\",String(a),\\\"endpoint=\\\",l);var s=function(n,i,a){var l=function(e,r){var t={timestamp:Number(r)||Math.floor(Date.now()/1e3),clientId:e,nonce:x(16)},n=JSON.stringify(t),i={token:A(C(n)),signature:P(n,U())};return o(\\\"inflact proof:\\\",\\\"timestamp=\\\",t.timestamp,\\\"clientIdLen=\\\",String(e||\\\"\\\").length,\\\"nonceLen=\\\",String(t.nonce||\\\"\\\").length,\\\"tokenLen=\\\",i.token.length,\\\"signaturePrefix=\\\",i.signature.slice(0,12)),i}(n.clientId,n.serverTimestamp),s=e+function(e){return\\\"profile\\\"===e?\\\"/downloader/api/downloader/profile/?lang=en\\\":\\\"post\\\"===e?\\\"/downloader/api/downloader/post/\\\":\\\"stories\\\"===e?\\\"/downloader/api/downloader/stories/\\\":\\\"reels\\\"===e?\\\"/downloader/api/downloader/reels/\\\":\\\"highlights\\\"===e?\\\"/downloader/api/downloader/highlights/\\\":\\\"update\\\"===e?\\\"/downloader/api/downloader/update/\\\":\\\"\\\"}(i),u=\\\"----AtlasvInflactBoundary\\\"+x(8),f=function(e,r){var t,n=\\\"\\\";for(t in e)Object.prototype.hasOwnProperty.call(e,t)&&(n+=\\\"--\\\"+r+\\\"\\\\r\\\\n\\\",n+='Content-Disposition: form-data; name=\\\"'+t+'\\\"\\\\r\\\\n\\\\r\\\\n',n+=String(null==e[t]?\\\"\\\":e[t])+\\\"\\\\r\\\\n\\\");return n+\\\"--\\\"+r+\\\"--\\\\r\\\\n\\\"}({url:a},u),c={accept:\\\"application/json\\\",\\\"content-type\\\":\\\"multipart/form-data; boundary=\\\"+u,origin:e,referer:r,\\\"user-agent\\\":t,\\\"x-client-token\\\":l.token,\\\"x-client-signature\\\":l.signature};n.cookieHeader&&(c.cookie=n.cookieHeader),o(\\\"inflact api request:\\\",\\\"endpoint=\\\",i,\\\"apiUrl=\\\",s,\\\"target=\\\",a,\\\"bodyLen=\\\",f.length,\\\"boundary=\\\",u,\\\"cookieLen=\\\",n.cookieHeader?n.cookieHeader.length:0);var p=d(\\\"POST\\\",s,f,c);return o(\\\"inflact api response:\\\",\\\"status=\\\",p?p.statusCode:\\\"null\\\",\\\"bodyLen=\\\",p&&p.body?String(p.body).length:0,\\\"bodyHead=\\\",p&&p.body?String(p.body).slice(0,240):\\\"\\\"),p&&p.body?{statusCode:p.statusCode,apiUrl:s,json:L(p.body)}:null}((_=d(\\\"GET\\\",r,null,{accept:\\\"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8\\\",referer:r}),O=_&&_.body?_.body:\\\"\\\",I={csrfToken:c(O),cookieHeader:_?u(_.headers):\\\"\\\",clientId:x(16),serverTimestamp:p(O)},o(\\\"inflact session:\\\",\\\"status=\\\",_?_.statusCode:\\\"null\\\",\\\"htmlLen=\\\",O.length,\\\"csrf=\\\",I.csrfToken?\\\"yes\\\":\\\"no\\\",\\\"cookieLen=\\\",I.cookieHeader.length,\\\"serverTimestamp=\\\",I.serverTimestamp,\\\"waf=\\\",O.indexOf(\\\"Just a moment\\\")>=0||O.indexOf(\\\"Cloudflare\\\")>=0?\\\"yes\\\":\\\"no\\\"),I),l,String(a)),m=null;return s&&s.json&&\\\"success\\\"===s.json.status&&(m=\\\"post\\\"===l?H(s.json):function(e,r){return\\\"stories\\\"===e?function(e){var r=e&&e.stories;if(!r||0===r.length)return null;var t=r[0]||{},n=t.owner||{},o=q(\\\"inflact-stories\\\");o.basicInfo.id=N(t.id||t.post_id),o.basicInfo.displayUrl=T(t.displayUrl),o.basicInfo.takenAtTimestampInSeconds=Number(t.takenAt||t.createdAt||0),o.userProfile.ownerId=N(n.pk||n.id),o.userProfile.userName=N(n.username),o.userProfile.fullName=N(n.full_name),o.userProfile.profilePicUrl=N(n.profile_pic_url);for(var i=0;i<r.length;i++){var a=r[i]||{},l=Boolean(a.isVideo)||2===Number(a.mediaType||0);o.nodes.push({isVideo:l,itemId:N(a.id||a.post_id||i),mediaUrl:l?T(a.videoUrl||a.downloadUrl):\\\"\\\",displayUrl:T(a.displayUrl||a.downloadUrl),downloadUrl:N(a.downloadUrl)})}return o}(r):\\\"post\\\"===e?J(r,\\\"inflact\\\"):\\\"reels\\\"===e?J(r,\\\"inflact-reels\\\"):\\\"profile\\\"===e?function(e){var r=e&&e.profile;if(!r)return null;var t=q(\\\"inflact-profile\\\");t.userProfile.ownerId=N(r.id),t.userProfile.userName=N(r.username),t.userProfile.fullName=N(r.full_name),t.userProfile.profilePicUrl=N(r.profile_pic_url_hd||r.profile_pic_url);var n=r.edge_owner_to_timeline_media,o=n&&n.edges;if(o)for(var i=0;i<o.length;i++){var a=o[i]&&o[i].node;if(a){var l=Boolean(a.is_video);t.nodes.push({isVideo:l,itemId:N(a.id||i),mediaUrl:l?N(a.video_url||a.url||a.download_url):\\\"\\\",displayUrl:N(a.thumbnail_src||a.display_url||a.url),downloadUrl:N(a.download_url)})}}return t.nodes.length>0&&(t.basicInfo.displayUrl=t.nodes[0].displayUrl),t}(r):null}(l,s.json.data)),m||\\\"highlights\\\"!==l&&\\\"profile\\\"!==l||(m=function(e){var r=function(e){var r=String(e||\\\"\\\");try{if(\\\"undefined\\\"!=typeof URL){for(var t=new URL(r).pathname||\\\"\\\";\\\"/\\\"===t.charAt(0);)t=t.slice(1);return t&&\\\"/\\\"!==t.charAt(t.length-1)&&(t+=\\\"/\\\"),\\\"https://reelsvideo.io/\\\"+t}}catch(e){}var n=r.toLowerCase().indexOf(\\\"instagram.com/\\\");if(n<0)return\\\"\\\";var o=n+14,i=r.length,a=r.indexOf(\\\"?\\\",o);a>=0&&(i=a);var l=r.slice(o,i);return l&&\\\"/\\\"!==l.charAt(l.length-1)&&(l+=\\\"/\\\"),\\\"https://reelsvideo.io/\\\"+l}(e);if(!r)return null;var t=d(\\\"GET\\\",\\\"https://reelsvideo.io/\\\",null,{accept:\\\"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8\\\",referer:\\\"https://reelsvideo.io/\\\"}),n=t&&t.body?t.body:\\\"\\\",o=d(\\\"POST\\\",r,function(e){var r,t=[];for(r in e)Object.prototype.hasOwnProperty.call(e,r)&&t.push(encodeURIComponent(r)+\\\"=\\\"+encodeURIComponent(e[r]));return t.join(\\\"&\\\")}({id:e,locale:\\\"en\\\",tt:S(n,\\\"tt\\\"),ts:S(n,\\\"ts\\\"),\\\"cf-turnstile-response\\\":\\\"\\\"}),{accept:\\\"text/html, */*; q=0.01\\\",\\\"content-type\\\":\\\"application/x-www-form-urlencoded; charset=UTF-8\\\",origin:\\\"https://reelsvideo.io\\\",referer:\\\"https://reelsvideo.io/\\\",\\\"x-requested-with\\\":\\\"XMLHttpRequest\\\",\\\"hx-request\\\":\\\"true\\\",\\\"hx-current-url\\\":\\\"https://reelsvideo.io/\\\",\\\"hx-target\\\":\\\"target\\\",\\\"hx-trigger\\\":\\\"main-form\\\"});return o&&o.body?function(e){var r,t=q(\\\"reelsvideo-fallback\\\"),n=String(e||\\\"\\\"),o=y(n,\\\"div\\\"),a=[];for(r=0;r<o.length;r++){var l=f(o[r].tag,\\\"class\\\");w(l,\\\"bg-white\\\")&&w(l,\\\"rounded-3xl\\\")&&a.push(o[r].start)}for(0===a.length&&a.push(0),r=0;r<a.length;r++){for(var s=n.slice(a[r],r+1<a.length?a[r+1]:n.length),d=y(s,\\\"a\\\"),u=null,c=0;c<d.length;c++)if(w(f(d[c].tag,\\\"class\\\"),\\\"download_link\\\")){u=d[c];break}if(u){var p=h(f(u.tag,\\\"href\\\"));if(i(p.toLowerCase(),\\\"https://ssscdn.io/reelsvideo/\\\")){for(var m=v(b(s,u,\\\"</a>\\\")),_=f(u.tag,\\\"class\\\").toLowerCase(),S=_.indexOf(\\\"type_video\\\")>=0||_.indexOf(\\\"type_reel\\\")>=0||m.toLowerCase().indexOf(\\\"video\\\")>=0,x=\\\"\\\",O=\\\"\\\",U=\\\"\\\",C=y(s,\\\"div\\\"),I=0;I<C.length;I++)x||(x=f(C[I].tag,\\\"data-bg\\\"));for(var k=y(s,\\\"img\\\"),P=0;P<k.length;P++)!O&&w(f(k[P].tag,\\\"class\\\"),\\\"rounded-full\\\")&&(O=f(k[P].tag,\\\"src\\\"));for(var A=y(s,\\\"span\\\"),L=0;L<A.length;L++)!U&&f(A[L].tag,\\\"class\\\").indexOf(\\\"text-400-16-18\\\")>=0&&(U=v(b(s,A[L],\\\"</span>\\\")));var N=g(x)||x||p;t.basicInfo.displayUrl||(t.basicInfo.displayUrl=N),t.userProfile.profilePicUrl||(t.userProfile.profilePicUrl=g(O)||O),t.userProfile.userName||(t.userProfile.userName=U),t.nodes.push({isVideo:S,itemId:t.nodes.length,mediaUrl:S?p:\\\"\\\",displayUrl:N,label:m,mediaType:S?\\\"video\\\":\\\"photo\\\"})}}}return t.nodes.length>0?t:null}(o.body):null}(String(a))),m||s&&s.json&&\\\"success\\\"===s.json.status?(o(\\\"inflact parse done:\\\",\\\"hasNormalized=\\\",m?\\\"yes\\\":\\\"no\\\",\\\"nodeCount=\\\",m&&m.nodes?m.nodes.length:0),m&&m.nodes&&m.nodes.length>0?JSON.stringify(m):\\\"\\\"):(n(\\\"inflact api failed:\\\",s&&s.json?s.json.message:\\\"\\\"),\\\"\\\")}catch(e){return n(\\\"inflact parse failed:\\\",e&&e.message,e&&e.stack),\\\"\\\"}var _,O,I}(\\\"undefined\\\"!=typeof inAndroid&&\\\"undefined\\\"!=typeof atlasJsInput?atlasJsInput:\\\"_atlasv_url_\\\")}e();\"\n  },\n  {\n    \"name\": \"iqsaved_downloader\",\n    \"js\": \"function e(){\\\"use strict\\\";var e=\\\"https://iqsaved.com\\\",r=e+\\\"/connect/\\\",n=e+\\\"/socket.io/\\\",t=\\\"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36\\\";function o(){\\\"undefined\\\"!=typeof logE&&logE.apply(null,arguments)}function a(e){if(!e)return{};if(\\\"object\\\"==typeof e)return e;try{return JSON.parse(String(e))||{}}catch(e){return{}}}function i(e,r,n,i){var l={method:e,headers:function(e,r){var n,t={};for(n in e)Object.prototype.hasOwnProperty.call(e,n)&&(t[n]=e[n]);for(n in r)Object.prototype.hasOwnProperty.call(r,n)&&(t[n]=r[n]);return t}({accept:\\\"*/*\\\",\\\"accept-language\\\":\\\"en-US,en;q=0.9\\\",\\\"cache-control\\\":\\\"no-cache\\\",pragma:\\\"no-cache\\\",\\\"user-agent\\\":t},i||{}),redirect:\\\"follow\\\",followRedirects:!0};null!=n&&(l.body=n);try{if(\\\"undefined\\\"!=typeof fetch2){var s=fetch2(e,r,l),u=JSON.parse(s);return{url:u.url||r,statusCode:u.statusCode,headers:a(u.headers),body:u.body}}return{url:r,statusCode:0,headers:{},body:fetch(r,l)}}catch(e){return o(\\\"iqsaved request failed:\\\",e&&e.message,e&&e.stack),null}}function l(e){try{return JSON.parse(String(e||\\\"\\\"))}catch(e){return null}}function s(e){for(var r=String(e||\\\"\\\");r.length>0&&\\\"/\\\"===r.charAt(r.length-1);)r=r.slice(0,r.length-1);return r}function u(e){var r=String(e||\\\"\\\"),n=r.indexOf(\\\"/stories/\\\");if(n<0)return\\\"\\\";var t=n+9,o=r.indexOf(\\\"/\\\",t);return o<0&&(o=r.indexOf(\\\"?\\\",t)),o<0&&(o=r.indexOf(\\\"#\\\",t)),o<0&&(o=r.length),r.slice(t,o)}function d(r){var n=u(r);return n?e+\\\"/en/download-stories/\\\"+encodeURIComponent(n)+\\\"/\\\":e+\\\"/en1/\\\"}function c(e){var r=n+\\\"?EIO=4&transport=polling&t=\\\"+(String((new Date).getTime())+String(Math.floor(1e5*Math.random())));return e&&(r+=\\\"&sid=\\\"+encodeURIComponent(e)),r}function f(r){return i(\\\"GET\\\",c(r),null,{accept:\\\"*/*\\\",referer:e+\\\"/\\\"})}function p(r,n){return i(\\\"POST\\\",c(r),n,{accept:\\\"*/*\\\",\\\"content-type\\\":\\\"text/plain;charset=UTF-8\\\",origin:e,referer:e+\\\"/\\\"})}function v(e){return String(e||\\\"\\\").split(String.fromCharCode(30))}function g(e){for(var r=v(e),n=0;n<r.length;n++){var t=r[n];if(0===t.indexOf(\\\"42\\\")){var o=l(t.slice(2));if(o&&o.length>1&&\\\"searchResult\\\"===o[0])return o[1]}}return null}function h(e,r){if(!e)return\\\"\\\";var n=\\\"https://cdn.iqsaved.com/img.php?url=\\\"+encodeURIComponent(e);return r&&(n+=\\\"&filename=\\\"+encodeURIComponent(r)),n}function m(e,r){var n=String(e&&e.name||\\\"\\\").split(\\\"x\\\");return Number(n[r])||0}function y(e,r,n){var t=function(e){var r=e&&e.downloadLink;if(!r||!r.length)return null;for(var n=0;n<r.length;n++)if(r[n]&&r[n].value)return r[n];return null}(e),o=function(e,r){var n=String(e&&e.type||\\\"\\\").toLowerCase(),t=String(r&&r.filename||\\\"\\\").toLowerCase();return\\\"video\\\"===n||t.indexOf(\\\".mp4\\\")>=0}(e,t),a=h(e&&e.imageSrc,e&&e.display_url_filename?e.display_url_filename:\\\"img.jpg\\\"),i=o?h(t&&t.value,t&&t.filename):\\\"\\\",l=o?i:h(t&&t.value||e&&e.imageSrc,t&&t.filename||e&&e.display_url_filename);return{isVideo:o,itemId:String(e&&e.id||r),mediaUrl:i,displayUrl:a,downloadUrl:l,width:m(t,0),height:m(t,1),downloadHeader:n}}function S(n){var o=s(n),a=function(e){var n=i(\\\"GET\\\",r,null,{accept:\\\"application/json\\\",referer:d(e)});if(!n||!n.body)throw new Error(\\\"IQSaved token request failed.\\\");if(n.statusCode>=400)throw new Error(\\\"IQSaved token failed: HTTP \\\"+n.statusCode+\\\" \\\"+String(n.body).slice(0,200));var t=l(n.body);if(!t||!t.token)throw new Error(\\\"IQSaved token missing: \\\"+String(n.body).slice(0,200));return t.token}(o);return function(r,n){var o=n&&n.data,a=o&&o.data;if(!o||\\\"success\\\"!==o.status||!a)throw new Error(\\\"IQSaved failed: \\\"+JSON.stringify(n).slice(0,500));for(var i=a.items||[],l=[],s=JSON.stringify({Referer:e+\\\"/\\\",\\\"User-Agent\\\":t}),d=0;d<i.length;d++){var c=y(i[d],d,s);(c.displayUrl||c.mediaUrl||c.downloadUrl)&&l.push(c)}if(!l.length)throw new Error(\\\"IQSaved returned no media nodes.\\\");return{parseClient:\\\"iqsaved.com(socket-polling)\\\",source:e,basicInfo:{displayUrl:l[0].displayUrl||\\\"\\\",caption:a.text||\\\"\\\",takenAtTimestampInSeconds:Number(a.takenAt)||0,commentCount:Number(a.countComments)||-1,starCount:Number(a.countLikes)||-1},userProfile:{userName:a.username||u(r),profilePicUrl:a.avatarSrc?h(a.avatarSrc,\\\"avatar.jpg\\\"):\\\"\\\",ownerId:a.id||\\\"\\\"},nodes:l}}(o,function(e,r){var n=f(\\\"\\\");if(!n||!n.body)throw new Error(\\\"IQSaved socket open failed.\\\");var t=function(e){for(var r=v(e),n=0;n<r.length;n++){var t=r[n];if(\\\"0\\\"===t.charAt(0)){var o=l(t.slice(1));return o&&o.sid?o.sid:\\\"\\\"}}return\\\"\\\"}(n.body);if(!t)throw new Error(\\\"IQSaved socket sid missing: \\\"+String(n.body).slice(0,200));!function(){\\\"undefined\\\"!=typeof logD&&logD.apply(null,arguments)}(\\\"iqsaved socket sid:\\\",t);var o=p(t,\\\"40\\\");if(!o||o.statusCode>=400)throw new Error(\\\"IQSaved socket connect post failed.\\\");f(t);var a={date:(new Date).getTime(),token:r,requestType:\\\"2\\\",serverType:\\\"link\\\",linkValue:s(e)},i=p(t,\\\"42\\\"+JSON.stringify([\\\"search\\\",a]));if(!i||i.statusCode>=400)throw new Error(\\\"IQSaved socket search post failed.\\\");for(var u=0;u<8;u++){var d=f(t),c=d&&d.body?g(d.body):null;if(c)return c}throw new Error(\\\"IQSaved socket polling timed out.\\\")}(o,a))}return function(){try{var e=\\\"undefined\\\"!=typeof inAndroid&&\\\"undefined\\\"!=typeof atlasJsInput?atlasJsInput:\\\"_atlasv_url_\\\";if(!e)return\\\"\\\";var r=S(e);return r&&r.nodes&&r.nodes.length?JSON.stringify(r):\\\"\\\"}catch(e){return o(\\\"iqsaved parse failed:\\\",e&&e.message,e&&e.stack),\\\"\\\"}}()}e();\"\n  },\n  {\n    \"name\": \"igexport\",\n    \"js\": \"function runIgexportDownloaderParse(){\\\"use strict\\\";var e=\\\"https://igexport.com\\\",r=e+\\\"/en/ig-story-download/\\\",t=e+\\\"/api/ig-stories/\\\",n=\\\"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36\\\";function i(){\\\"undefined\\\"!=typeof logE&&logE.apply(null,arguments)}function o(){\\\"undefined\\\"!=typeof logE&&logE.apply(null,arguments)}function a(e){var r=String(e||\\\"\\\").charCodeAt(0);return 32===r||9===r||10===r||12===r||13===r}function s(e){for(var r=String(null==e?\\\"\\\":e),t=0,n=r.length;t<n&&a(r.charAt(t));)t++;for(;n>t&&a(r.charAt(n-1));)n--;return r.slice(t,n)}function l(e){return String(e||\\\"\\\").toLowerCase()}function u(e){return s(function(e,r,t){var n=String(e||\\\"\\\"),i=String(r||\\\"\\\");return i?n.split(i).join(t):n}(String(e||\\\"\\\"),\\\"&amp;\\\",\\\"&\\\"))}function d(t){var i,o={accept:\\\"application/json, text/plain, */*\\\",\\\"accept-language\\\":\\\"en-US,en;q=0.9\\\",\\\"cache-control\\\":\\\"no-cache\\\",origin:e,pragma:\\\"no-cache\\\",referer:r,\\\"user-agent\\\":n};for(i in t)Object.prototype.hasOwnProperty.call(t,i)&&(o[i]=t[i]);return o}function c(e){if(!e)return{};if(\\\"object\\\"==typeof e)return e;try{return JSON.parse(String(e))||{}}catch(e){return{}}}function f(e){if(!(e instanceof Array&&e.length))return\\\"\\\";for(var r=\\\"\\\",t=-1,n=0;n<e.length;n++){var i=e[n];if(i&&\\\"object\\\"==typeof i){var o=u(i.url);if(o){var a=Number(i.width||0)*Number(i.height||0);a>=t&&(t=a,r=o)}}}return r}function p(e,t){var i=function(e){return!(!e||\\\"object\\\"!=typeof e)&&(!0===e.is_video||!0===e.isVideo||2===e.media_type||2===e.mediaType||e.video_versions instanceof Array&&e.video_versions.length>0)}(e),a=function(e){if(!e||\\\"object\\\"!=typeof e)return\\\"\\\";var r=e.image_versions,t=null;return r&&r.items instanceof Array?t=r.items:r instanceof Array?t=r:e.image_versions2&&e.image_versions2.candidates instanceof Array&&(t=e.image_versions2.candidates),f(t)||u(e.thumbnail_url||e.thumbnail_url_original||e.display_url||\\\"\\\")}(e),s=function(e){if(!e||\\\"object\\\"!=typeof e)return\\\"\\\";var r=e.video_versions;if(r instanceof Array){var t=f(r);if(t)return t}return u(e.video_url||\\\"\\\")}(e),l=i&&s||a;return l?(o(\\\"igexport create node:\\\",t,i?\\\"video\\\":\\\"image\\\",String(l).slice(0,160)),{isVideo:i,itemId:String(e.id||e.pk||t),mediaUrl:l,displayUrl:a||l,downloadUrl:l,originalUrl:l,originalDisplayUrl:a||l,label:i?\\\"Download Video\\\":\\\"Download Photo\\\",downloadHeader:JSON.stringify({Referer:r,\\\"User-Agent\\\":n})}):(o(\\\"igexport skip empty media node:\\\",t,e&&e.id?String(e.id):\\\"\\\"),null)}return function(e){try{if(o(\\\"igexport parse input:\\\",e=s(e)),!e)return o(\\\"igexport return empty: missing target\\\"),\\\"\\\";var r=function(e){var r=s(e);if(!r)return\\\"\\\";if(0!==r.indexOf(\\\"http://\\\")&&0!==r.indexOf(\\\"https://\\\"))return\\\"@\\\"===r.charAt(0)?r.slice(1):r;var t=l(r),n=\\\"instagram.com/stories/\\\",i=t.indexOf(n);if(i>=0){var o=i+22,a=r.indexOf(\\\"/\\\",o),u=a>=0?r.slice(o,a):r.slice(o),d=u.indexOf(\\\"?\\\");return d>=0&&(u=u.slice(0,d)),u}var c=\\\"instagram.com/\\\",f=t.indexOf(c);if(f<0)return\\\"\\\";var p=f+14,g=r.indexOf(\\\"/\\\",p),m=g>=0?r.slice(p,g):r.slice(p),y=m.indexOf(\\\"?\\\");return y>=0&&(m=m.slice(0,y)),{p:1,reel:1,reels:1,tv:1,stories:1,explore:1,accounts:1}[l(m)]?\\\"\\\":m}(e);if(o(\\\"igexport story username:\\\",r),!r)return o(\\\"igexport return empty: missing username\\\"),\\\"\\\";var n=function(e){o(\\\"igexport request start:\\\",e);var r={method:\\\"GET\\\",headers:d({}),redirect:\\\"follow\\\",followRedirects:!0};try{if(\\\"undefined\\\"!=typeof fetch2){var t=fetch2(\\\"GET\\\",e,r);o(\\\"igexport fetch2 raw length:\\\",t?String(t).length:0);var n=JSON.parse(t);return o(\\\"igexport response meta:\\\",n.url||e,n.statusCode,n.body?String(n.body).length:0,n.body?String(n.body).slice(0,200):\\\"\\\"),{url:n.url||e,statusCode:n.statusCode,headers:c(n.headers),body:n.body}}return{url:e,statusCode:0,headers:{},body:fetch(e,r)}}catch(e){return i(\\\"igexport request failed:\\\",e&&e.message,e&&e.stack),null}}(t+\\\"?username=\\\"+(g=r,encodeURIComponent(String(null==g?\\\"\\\":g))));if(!n||!n.body)return o(\\\"igexport return empty: missing response body\\\",n?n.statusCode:\\\"no-response\\\"),\\\"\\\";if(n.statusCode>=400)return i(\\\"igexport request failed:\\\",n.statusCode,String(n.body).slice(0,200)),\\\"\\\";if(/Just a moment|cf-chl|checking if the site connection is secure|verify you are human/i.test(String(n.body)))return i(\\\"igexport blocked by cloudflare:\\\",String(n.body).slice(0,160)),\\\"\\\";var a=function(e){try{return JSON.parse(String(e||\\\"\\\"))}catch(e){return null}}(n.body);if(!a||!a.data)return i(\\\"igexport response failed:\\\",String(n.body).slice(0,200)),\\\"\\\";var u=function(e,r){var n=e&&e.data?e.data:{},i=n.items instanceof Array?n.items:[],a=n.additional_data&&n.additional_data.user||n.user||{};o(\\\"igexport normalize story:\\\",\\\"username=\\\"+r,\\\"itemCount=\\\"+i.length,\\\"dataKeys=\\\"+Object.keys(n).join(\\\",\\\"));var s={parseClient:\\\"igexport.com\\\",source:t||\\\"\\\",basicInfo:{displayUrl:\\\"\\\",caption:\\\"\\\",takenAtTimestampInSeconds:0,commentCount:-1,starCount:-1},userProfile:{userName:\\\"\\\",fullName:\\\"\\\",profilePicUrl:\\\"\\\",ownerId:\\\"\\\"},nodes:[]};s.userProfile.userName=a.username||r||\\\"\\\",s.userProfile.fullName=a.full_name||\\\"\\\",s.userProfile.profilePicUrl=a.profile_pic_url||\\\"\\\",s.userProfile.ownerId=a.id||a.pk?String(a.id||a.pk):\\\"\\\";for(var l=[],u=0;u<i.length;u++)l.push(i[u]);l.sort(function(e,r){var t=Number(e&&(e.taken_at||e.taken_at_ts)||0);return Number(r&&(r.taken_at||r.taken_at_ts)||0)-t});for(var d={},c=0;c<l.length;c++){var f=p(l[c],s.nodes.length);if(f){var g=f.downloadUrl;if(!d[g]){d[g]=1,!s.basicInfo.displayUrl&&f.displayUrl&&(s.basicInfo.displayUrl=f.displayUrl);var m=Number(l[c]&&(l[c].taken_at||l[c].taken_at_ts)||0);!s.basicInfo.takenAtTimestampInSeconds&&m&&(s.basicInfo.takenAtTimestampInSeconds=m),s.nodes.push(f)}}}return o(\\\"igexport normalize story result:\\\",\\\"nodes=\\\"+s.nodes.length,s.nodes[0]?String(s.nodes[0].downloadUrl).slice(0,160):\\\"\\\"),s}(a,r);if(!u.nodes||0===u.nodes.length)return o(\\\"igexport return empty: no story nodes\\\"),\\\"\\\";var f=JSON.stringify(u);return o(\\\"igexport return success:\\\",\\\"nodes=\\\"+u.nodes.length,\\\"first=\\\"+(u.nodes[0]?String(u.nodes[0].downloadUrl).slice(0,160):\\\"\\\"),\\\"outputLength=\\\"+f.length),f}catch(e){return i(\\\"igexport parse failed:\\\",e&&e.message,e&&e.stack),\\\"\\\"}var g}(\\\"undefined\\\"!=typeof inAndroid&&\\\"undefined\\\"!=typeof atlasJsInput?atlasJsInput:\\\"_atlasv_url_\\\")}runIgexportDownloaderParse();\"\n  }\n]");
143:                 return sb2.toString();
144:             case 11:
145:                 return ReptileConfig.spiderSettings_delegate$lambda$0();
146:             case 12:
147:                 return AbstractC19057d0.m50804S(AbstractC0490a.m1390T(new C17529b(i8)), AbstractC0490a.m1390T(new C17529b(2)), AbstractC0490a.m1390T(new C17535h()), AbstractC0490a.m1390T(new C17534g()), AbstractC0490a.m1390T(new C17533f()), AbstractC0490a.m1390T(new C17529b(z4 ? 1 : 0)), AbstractC0490a.m1390T(new C17530c()), AbstractC0490a.m1390T(new C18405f(25)));
148:             case 13:
149:                 C23119a c23119a = (C23119a) AbstractC23442g0.m56212E(C21525g.f77131b, new C1400z1(new C22282b(), continuation, 8));
150:                 return new C18609k(c23119a.f81706a, Boolean.valueOf(c23119a.f81707b));
151:             case 14:
152:                 return new C1940b("real-time-agent");
153:             case 15:
154:                 AppContextHolder.Companion.getClass();
155:                 Context contextM49995c = C18283a.m49995c();
156:                 C18079c c18079c = C18079c.f65999a;
157:                 return new C0403j(contextM49995c, (C1940b) C18079c.f66000b.getValue());
158:             case 16:
159:                 return Collections.synchronizedSet(AbstractC19071k0.m50825J("first_open", "user_second_open", "go_view_splash", "vip_subscribe_succeed", "ad_value", "parsed_post_info"));
```

## work/decompiled/sources/instasaver/instagram/video/downloader/photo/parse/cache/ParseLinkCacheDatabase_Impl.java

Símbolos: parse_link_cache, parseLink

```java
12: import java.util.Map;
13: import java.util.Set;
14: import kotlin.Metadata;
15: import kotlin.jvm.internal.AbstractC18373z;
16: import l50.C18613o;
17: import m50.C19085x;
18: 
19: /* compiled from: r8-map-id-861751c5f80e8ec6d9dbb734131bd5b0e4376fce1934f3571fef7c4ec00f9b61 */
20: @Metadata(m50085d1 = {"\u0000\f\n\u0002\u0018\u0002\n\u0002\u0018\u0002\n\u0002\b\u0003\b\u0007\u0018\u00002\u00020\u0001B\u0007¢\u0006\u0004\b\u0002\u0010\u0003¨\u0006\u0004"}, m50086d2 = {"Linstasaver/instagram/video/downloader/photo/parse/cache/ParseLinkCacheDatabase_Impl;", "Linstasaver/instagram/video/downloader/photo/parse/cache/ParseLinkCacheDatabase;", "<init>", "()V", "app"}, m50087k = 1, m50088mv = {2, 3, 0}, m50090xi = 48)
21: /* loaded from: classes6.dex */
22: public final class ParseLinkCacheDatabase_Impl extends ParseLinkCacheDatabase {
23: 
24:     /* renamed from: c */
25:     public final C18613o f58529c = new C18613o(new C0354b(this, 22));
26: 
27:     @Override // instasaver.instagram.video.downloader.photo.parse.cache.ParseLinkCacheDatabase
28:     /* renamed from: b */
29:     public final C12548c mo45713b() {
30:         return (C12548c) this.f58529c.getValue();
31:     }
32: 
33:     @Override // androidx.room.AbstractC1375r0
34:     public final void clearAllTables() {
35:         performClear(false, "parse_link_cache");
36:     }
37: 
38:     @Override // androidx.room.AbstractC1375r0
39:     public final List createAutoMigrations(Map map) {
40:         map.getClass();
41:         return new ArrayList();
42:     }
43: 
44:     @Override // androidx.room.AbstractC1375r0
45:     public final C1359m createInvalidationTracker() {
46:         return new C1359m(this, new LinkedHashMap(), new LinkedHashMap(), "parse_link_cache");
47:     }
48: 
49:     @Override // androidx.room.AbstractC1375r0
50:     public final InterfaceC1393x0 createOpenDelegate() {
51:         return new C12549d(this);
52:     }
53: 
54:     @Override // androidx.room.AbstractC1375r0
55:     public final Set getRequiredAutoMigrationSpecClasses() {
56:         return new LinkedHashSet();
57:     }
58: 
59:     @Override // androidx.room.AbstractC1375r0
60:     public final Map getRequiredTypeConverterClasses() {
61:         LinkedHashMap linkedHashMap = new LinkedHashMap();
62:         linkedHashMap.put(AbstractC18373z.f67212a.mo50093b(C12548c.class), C19085x.f69331b);
63:         return linkedHashMap;
```

## work/decompiled/sources/m10/AbstractC18961a.java

Símbolos: DownloadActivity, setOnClickListener

```java
26: import com.secmtp.sdk.core.common.p319vw.C9705nn;
27: import com.secmtp.sdk.core.common.p319vw.C9710vv;
28: import f20.C13638o;
29: import g30.C14055a;
30: import gp.AbstractC14344v0;
31: import gq.AbstractC14353a;
32: import h40.C14595m0;
33: import ht.AbstractC14886w;
34: import instasaver.instagram.video.downloader.photo.batchdownload.BatchDownloadActivity;
35: import instasaver.instagram.video.downloader.photo.downloads.DownloadHistoryActivity;
36: import instasaver.instagram.video.downloader.photo.main.MainActivity;
37: import instasaver.instagram.video.downloader.photo.member.center.MemberCenterActivity;
38: import instasaver.instagram.video.downloader.photo.p651ui.web.InsWebViewActivity;
39: import instasaver.instagram.video.downloader.photo.purchase.p648ui.PurchaseActivity;
40: import instasaver.instagram.video.downloader.photo.themes.p650ui.ThemeSkinSelectActivity;
41: import instasaver.instagram.video.downloader.photo.timeline.data.database.InsTimelineDatabase;
42: import instasaver.instagram.video.downloader.photo.view.activity.BrowserActivity;
43: import instasaver.instagram.video.downloader.photo.view.activity.SettingActivity;
44: import java.util.List;
45: import k70.C18217z;
46: import ke.C18283a;
47: import kotlin.jvm.internal.AbstractC18360m;
48: import l50.C18598a0;
49: import l50.C18609k;
50: import l50.C18610l;
51: import l50.C18611m;
288:             list = null;
289:             imageView.setImageBitmap(null);
290:             gradientDrawable.setColor(C1954i.m4451a(c18984l02.f69093k));
291:             appCompatTextView3.setBackground(gradientDrawable);
292:         } else {
293:             ComponentCallbacks2C3543b.m10899b(mainActivity).m43679d(mainActivity).m11073j(str5).m11056C(imageView);
294:             list = null;
295:         }
296:         abstractC2431p3.f9065u.setOnClickListener(new ViewOnClickListenerC7760a(8, mainActivity, c18969e));
297:         C18969e.f69034f.add(str);
298:         String strConcat3 = "home_notification_show_record_".concat(str);
299:         int i16 = AbstractC1985x0.f7486a;
300:         AppContextHolder.Companion.getClass();
301:         String strM4497f2 = AbstractC1985x0.m4497f(C18283a.m49995c(), strConcat3, "");
302:         List listM54833y02 = AbstractC22187n.m54833y0(strM4497f2 != null ? strM4497f2 : "", new String[]{"|"}, 0, 6);
303:         List list2 = listM54833y02.size() == 2 ? listM54833y02 : list;
304:         C18609k c18609k2 = list2 != null ? new C18609k(list2.get(0), Integer.valueOf(Integer.parseInt((String) list2.get(1)))) : new C18609k(AbstractC19394r.m51276a(), 0);
305:         if (AbstractC18360m.m50122d(c18609k2.f67999b, AbstractC19394r.m51276a())) {
306:             AbstractC1985x0.m4501j(C18283a.m49995c(), "home_notification_show_record_".concat(str), AbstractC23310a.m56036p(AbstractC19394r.m51276a(), "|", ((Number) c18609k2.f68000c).intValue() + 1));
307:             return true;
308:         }
309:         AbstractC1985x0.m4501j(C18283a.m49995c(), "home_notification_show_record_".concat(str), AbstractC19394r.m51276a().concat("|1"));
310:         return true;
311:     }
312: 
313:     /* JADX WARN: Failed to restore switch over string. Please report as a decompilation issue */
380:             case 93509434:
381:                 if (strOptString.equals("batch")) {
382:                     String strOptString2 = jSONObject.optString(AppLovinEventParameters.USER_ACCOUNT_IDENTIFIER);
383:                     String strOptString3 = jSONObject.optString("profileUrl");
384:                     String strOptString4 = jSONObject.optString("userId");
385:                     if (strOptString2 != null && strOptString2.length() != 0) {
386:                         InsTimelineDatabase insTimelineDatabase = C22060f.f78763a;
387:                         AbstractC24273b.m57340m(C22060f.f78763a.f58711g, strOptString2, strOptString4, null, strOptString3);
388:                         int i15 = BatchDownloadActivity.f58346s;
389:                         AbstractC24139a.m57001g(mainActivity, strOptString2, EnumC24687b.HOME_NOTIFICATION);
390:                         break;
391:                     }
392:                 }
393:                 break;
394:             case 1985941072:
395:                 if (strOptString.equals("setting")) {
396:                     mainActivity.startActivity(new Intent(mainActivity, (Class<?>) SettingActivity.class));
397:                     break;
398:                 }
399:                 break;
400:         }
401:     }
402: }
```

## work/decompiled/sources/m10/C18992p0.java

Símbolos: DownloadActivity, parseLink

```java
21: import b40.AbstractC1977t0;
22: import com.android.now.appcontext.AppContextHolder;
23: import com.atlasv.android.downloader.socialappsupport.AppType;
24: import com.blankj.utilcode.util.AbstractC3524i;
25: import com.blankj.utilcode.util.AbstractC3533r;
26: import f20.DialogC13626c;
27: import ga0.AbstractC14207g;
28: import instagram.video.downloader.story.saver.p645ig.R;
29: import instasaver.instagram.video.downloader.photo.batchdownload.BatchDownloadActivity;
30: import instasaver.instagram.video.downloader.photo.view.activity.BrowserActivity;
31: import j10.C17480m;
32: import j40.C17545a;
33: import ke.C18283a;
34: import kotlin.coroutines.Continuation;
35: import l50.C18609k;
36: import my.C19399w;
37: import p017an.AbstractC0485v;
38: import p053cb.AbstractC2624g;
39: import p1021wz.EnumC24687b;
40: import p1079ys.AbstractC26392d;
41: import p1097zd.AbstractC26726a;
42: import p603h2.AbstractC14510c;
43: import p625hy.EnumC15001a;
44: import p695jv.C17849c;
45: import p719ks.C18405f;
46: import p722kv.C18432d;
188:                 c23014b.m55745k("ParseViewModel");
189:                 if (c23014b.mo51787e(3)) {
190:                     AbstractC23015c[] abstractC23015cArr = AbstractC23016d.f81303c;
191:                     int length = abstractC23015cArr.length;
192:                     String strConcat = null;
193:                     while (i11 < length) {
194:                         AbstractC23015c abstractC23015c2 = abstractC23015cArr[i11];
195:                         if (strConcat == null && abstractC23015c2.mo51787e(3)) {
196:                             strConcat = "judgeParseLink: username: ".concat(str6);
197:                         }
198:                         abstractC23015c2.m55748g(3, strConcat, null);
199:                         i11++;
200:                     }
201:                 }
202:                 int i12 = BatchDownloadActivity.f58346s;
203:                 AbstractC24139a.m57001g(context, str6, EnumC24687b.LIVE_URL);
204:                 break;
205:             case 3:
206:                 String str7 = c1854cM44117A.f7123e;
207:                 AppContextHolder.Companion.getClass();
208:                 try {
209:                     Object systemService = C18283a.m49995c().getSystemService("clipboard");
210:                     systemService.getClass();
211:                     ClipData clipDataNewPlainText = ClipData.newPlainText(null, "");
212:                     clipDataNewPlainText.getClass();
213:                     ((ClipboardManager) systemService).setPrimaryClip(clipDataNewPlainText);
214:                 } catch (Exception e11) {
215:                     e11.printStackTrace();
216:                 }
217:                 AbstractC23442g0.m56208A(AbstractC23876f.f83895a, null, null, new C1893u(i8, str7, continuation), 3);
218:                 break;
219:             case 4:
```

## work/decompiled/sources/a50/C0214i.java

Símbolos: DownloadActivity

```java
15: import c30.AbstractC2560b;
16: import com.atlasv.android.downloader.downloading.DownloadingHistoryService;
17: import com.tradplus.ads.base.util.AppKeyManager;
18: import d60.AbstractC12659a;
19: import g30.C14055a;
20: import g40.C14061d;
21: import ht.AbstractC14886w;
22: import i60.AbstractC15197b0;
23: import instasaver.instagram.video.downloader.photo.batchdownload.BatchDownloadActivity;
24: import instasaver.instagram.video.downloader.photo.downloads.DownloadHistoryActivity;
25: import instasaver.instagram.video.downloader.photo.feedback.howtouse.HowToUseFeedbackActivity;
26: import instasaver.instagram.video.downloader.photo.main.MainActivity;
27: import instasaver.instagram.video.downloader.photo.member.model.VipFeatureBean;
28: import instasaver.instagram.video.downloader.photo.p651ui.web.InsWebViewActivity;
29: import instasaver.instagram.video.downloader.photo.view.activity.BrowserActivity;
30: import j30.C17537b;
31: import java.io.File;
32: import java.util.Locale;
33: import l50.C18598a0;
34: import l50.C18609k;
35: import m10.C19007y;
36: import my.C19399w;
37: import p1006wb.AbstractC24531g;
38: import p625hy.EnumC15002b;
39: import ua0.C23626l0;
40: import uz.AbstractC23877g;
67:                 C1360m0 c1360m0 = C19399w.f70637a;
68:                 Bundle bundleM3850H = AbstractC1381t0.m3850H();
69:                 bundleM3850H.putString("type", VipFeatureBean.BATCH_DOWNLOAD);
70:                 C19399w.m51287b(bundleM3850H, "widget_click");
71:                 if (!AbstractC23877g.m56677a(context)) {
72:                     AbstractC15197b0.m45133t0(context, "action_batch");
73:                     break;
74:                 } else {
75:                     Intent intent = new Intent(context, (Class<?>) BatchDownloadActivity.class);
76:                     intent.addFlags(268435456);
77:                     context.startActivity(intent);
78:                     break;
79:                 }
80:             case 1:
81:                 C1360m0 c1360m02 = C19399w.f70637a;
82:                 Bundle bundleM3850H2 = AbstractC1381t0.m3850H();
83:                 bundleM3850H2.putString("type", "browser_download");
84:                 C19399w.m51287b(bundleM3850H2, "widget_click");
85:                 if (!AbstractC23877g.m56677a(context)) {
86:                     AbstractC15197b0.m45133t0(context, "action_browser");
87:                     break;
88:                 } else {
89:                     Intent intent2 = new Intent(context, (Class<?>) BrowserActivity.class);
90:                     intent2.addFlags(268435456);
91:                     context.startActivity(intent2);
92:                     break;
```

## work/decompiled/sources/ac/C0354b.java

Símbolos: parseLink

```java
34: import cz.C12427d;
35: import d20.C12548c;
36: import d60.AbstractC12659a;
37: import e10.C13152g;
38: import ec.C13301d;
39: import f10.AbstractC13603a;
40: import ht.AbstractC14887x;
41: import i60.InterfaceC15213q;
42: import instasaver.instagram.video.downloader.photo.parse.cache.ParseLinkCacheDatabase_Impl;
43: import io.appmetrica.analytics.networktasks.internal.CommonUrlParts;
44: import java.io.IOException;
45: import java.util.ArrayList;
46: import java.util.concurrent.Callable;
47: import kotlin.jvm.internal.AbstractC18360m;
48: import l50.C18598a0;
49: import l50.C18609k;
50: import l50.C18613o;
51: import m50.AbstractC19057d0;
52: import m50.AbstractC19078q;
53: import m50.AbstractC19083v;
54: import my.C19399w;
55: import nc.AbstractC19732i;
56: import nc.C19736m;
57: import nf.C20323c;
58: import org.json.JSONObject;
59: import p016ak.C0440h;
218:             case 19:
219:                 return ServerReceiptChecker.check$lambda$2((JSONObject) this.f1410c);
220:             case 20:
221:                 return QuickJsEngine.getModuleStringCode$lambda$10((QuickJsEngine) this.f1410c);
222:             case 21:
223:                 C12427d c12427d = (C12427d) this.f1410c;
224:                 return "logAdValue: recordKey: " + c12427d.f48084d + ", valueThreshold: " + c12427d.f48081a + ", overValue -> report & clear";
225:             case 22:
226:                 return new C12548c((ParseLinkCacheDatabase_Impl) this.f1410c);
227:             case 23:
228:                 C12763h c12763h = (C12763h) this.f1410c;
229:                 InterfaceC0372s interfaceC0372s = c12763h.f49828a;
230:                 C19736m c19736m = c12763h.f49829b;
231:                 InterfaceC0372s interfaceC0372sM44696G = AbstractC14887x.m44696G(interfaceC0372s, true);
232:                 try {
233:                     Movie movieDecodeStream = Movie.decodeStream(interfaceC0372sM44696G.source().inputStream());
234:                     AbstractC12659a.m41652e(interfaceC0372sM44696G, null);
235:                     if (movieDecodeStream == null || movieDecodeStream.width() <= 0 || movieDecodeStream.height() <= 0) {
236:                         C23626l0.m56472x("Failed to decode GIF.");
237:                         return null;
238:                     }
239:                     C12765j c12765j = new C12765j(movieDecodeStream, (movieDecodeStream.isOpaque() && ((Boolean) AbstractC25117m.m58528e(c19736m, AbstractC19732i.f72089g)).booleanValue()) ? Bitmap.Config.RGB_565 : AbstractC25453c.m58926u(AbstractC19732i.m51600a(c19736m)) ? Bitmap.Config.ARGB_8888 : (Bitmap.Config) AbstractC25117m.m58528e(c19736m, AbstractC19732i.f72084b), c19736m.f72095c);
240:                     C14474e c14474e = AbstractC12764i.f49830a;
241:                     if (((Number) AbstractC25117m.m58528e(c19736m, c14474e)).intValue() != -2) {
242:                         int iIntValue = ((Number) AbstractC25117m.m58528e(c19736m, c14474e)).intValue();
243:                         if (iIntValue < -1) {
```

## work/decompiled/sources/androidx/appcompat/app/DialogInterfaceC0510k.java

Símbolos: setOnClickListener

```java
104:                 viewGroup2.addView(c0506i.f1882e, iIndexOfChild, new ViewGroup.LayoutParams(-1, -1));
105:             } else {
106:                 viewGroupM1511b2.setVisibility(8);
107:             }
108:         }
109:         Button button = (Button) viewGroupM1511b3.findViewById(android.R.id.button1);
110:         c0506i.f1885h = button;
111:         ViewOnClickListenerC0496d viewOnClickListenerC0496d = c0506i.f1877E;
112:         button.setOnClickListener(viewOnClickListenerC0496d);
113:         boolean zIsEmpty = TextUtils.isEmpty(c0506i.f1886i);
114:         Button button2 = c0506i.f1885h;
115:         if (zIsEmpty) {
116:             button2.setVisibility(8);
117:             i8 = 0;
118:         } else {
119:             button2.setText(c0506i.f1886i);
120:             c0506i.f1885h.setVisibility(0);
121:             i8 = 1;
122:         }
123:         Button button3 = (Button) viewGroupM1511b3.findViewById(android.R.id.button2);
124:         c0506i.f1888k = button3;
125:         button3.setOnClickListener(viewOnClickListenerC0496d);
126:         boolean zIsEmpty2 = TextUtils.isEmpty(c0506i.f1889l);
127:         Button button4 = c0506i.f1888k;
128:         if (zIsEmpty2) {
129:             button4.setVisibility(8);
130:         } else {
131:             button4.setText(c0506i.f1889l);
132:             c0506i.f1888k.setVisibility(0);
133:             i8 |= 2;
134:         }
135:         Button button5 = (Button) viewGroupM1511b3.findViewById(android.R.id.button3);
136:         c0506i.f1891n = button5;
137:         button5.setOnClickListener(viewOnClickListenerC0496d);
138:         boolean zIsEmpty3 = TextUtils.isEmpty(c0506i.f1892o);
139:         Button button6 = c0506i.f1891n;
140:         if (zIsEmpty3) {
141:             button6.setVisibility(8);
142:         } else {
143:             button6.setText(c0506i.f1892o);
144:             c0506i.f1891n.setVisibility(0);
145:             i8 |= 4;
146:         }
147:         TypedValue typedValue = new TypedValue();
148:         context.getTheme().resolveAttribute(R.attr.alertDialogCenterButtons, typedValue, true);
149:         if (typedValue.data != 0) {
150:             if (i8 == 1) {
151:                 Button button7 = c0506i.f1885h;
152:                 LinearLayout.LayoutParams layoutParams = (LinearLayout.LayoutParams) button7.getLayoutParams();
153:                 layoutParams.gravity = 1;
154:                 layoutParams.weight = 0.5f;
```

## work/decompiled/sources/androidx/appcompat/app/LayoutInflaterFactory2C0503g0.java

Símbolos: setOnClickListener

```java
2187:             c0578i0 = view2;
2188:         }
2189:         if (c0578i0 != null) {
2190:             Context context3 = c0578i0.getContext();
2191:             if ((context3 instanceof ContextWrapper) && c0578i0.hasOnClickListeners()) {
2192:                 TypedArray typedArrayObtainStyledAttributes3 = context3.obtainStyledAttributes(attributeSet, C0513l0.f1915c);
2193:                 String string2 = typedArrayObtainStyledAttributes3.getString(0);
2194:                 if (string2 != null) {
2195:                     c0578i0.setOnClickListener(new ViewOnClickListenerC0511k0(c0578i0, string2));
2196:                 }
2197:                 typedArrayObtainStyledAttributes3.recycle();
2198:             }
2199:             if (Build.VERSION.SDK_INT <= 28) {
2200:                 TypedArray typedArrayObtainStyledAttributes4 = c19423d.obtainStyledAttributes(attributeSet, C0513l0.f1916d);
2201:                 if (typedArrayObtainStyledAttributes4.hasValue(0)) {
2202:                     boolean z4 = typedArrayObtainStyledAttributes4.getBoolean(0, false);
2203:                     WeakHashMap weakHashMap = AbstractC24342u0.f85347a;
2204:                     new C24303h0(3).m57384b(c0578i0, Boolean.valueOf(z4));
2205:                 }
2206:                 typedArrayObtainStyledAttributes4.recycle();
2207:                 TypedArray typedArrayObtainStyledAttributes5 = c19423d.obtainStyledAttributes(attributeSet, C0513l0.f1917e);
2208:                 if (typedArrayObtainStyledAttributes5.hasValue(0)) {
2209:                     AbstractC24342u0.m57523q(c0578i0, typedArrayObtainStyledAttributes5.getString(0));
2210:                 }
2211:                 typedArrayObtainStyledAttributes5.recycle();
2212:                 TypedArray typedArrayObtainStyledAttributes6 = c19423d.obtainStyledAttributes(attributeSet, C0513l0.f1918f);
```

## work/decompiled/sources/androidx/appcompat/view/menu/ActionMenuItemView.java

Símbolos: setOnClickListener

```java
62:     public ActionMenuItemView(Context context, AttributeSet attributeSet, int i8) {
63:         super(context, attributeSet, i8);
64:         Resources resources = context.getResources();
65:         this.f1996B = m1588j();
66:         TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, AbstractC17911a.f65434c, i8, 0);
67:         this.f1998D = typedArrayObtainStyledAttributes.getDimensionPixelSize(0, 0);
68:         typedArrayObtainStyledAttributes.recycle();
69:         this.f2000F = (int) ((resources.getDisplayMetrics().density * 32.0f) + 0.5f);
70:         setOnClickListener(this);
71:         this.f1999E = -1;
72:         setSaveEnabled(false);
73:     }
74: 
75:     @Override // p789o.InterfaceC20421a0
76:     /* renamed from: a */
77:     public final void mo1587a(C20441p c20441p) {
78:         this.f2001v = c20441p;
79:         setIcon(c20441p.getIcon());
80:         setTitle(c20441p.getTitleCondensed());
81:         setId(c20441p.f72867b);
82:         setVisibility(c20441p.isVisible() ? 0 : 8);
83:         setEnabled(c20441p.isEnabled());
84:         if (c20441p.hasSubMenu() && this.f2005z == null) {
85:             this.f2005z = new C0592l(this);
86:         }
87:     }
```

## work/decompiled/sources/androidx/appcompat/widget/ActionBarContextView.java

Símbolos: setOnClickListener

```java
137:             View viewInflate = LayoutInflater.from(getContext()).inflate(this.f2053u, (ViewGroup) this, false);
138:             this.f2044l = viewInflate;
139:             addView(viewInflate);
140:         } else if (view.getParent() == null) {
141:             addView(this.f2044l);
142:         }
143:         View viewFindViewById = this.f2044l.findViewById(R.id.action_mode_close_button);
144:         this.f2045m = viewFindViewById;
145:         viewFindViewById.setOnClickListener(new ViewOnClickListenerC0547c(abstractC19421b, i8));
146:         MenuC20438m menuC20438mMo1561c = abstractC19421b.mo1561c();
147:         C0612p c0612p = this.f2037e;
148:         if (c0612p != null) {
149:             c0612p.m1748j();
150:             C0577i c0577i = c0612p.f2380u;
151:             if (c0577i != null && c0577i.m52068b()) {
152:                 c0577i.f72912i.dismiss();
153:             }
154:         }
155:         C0612p c0612p2 = new C0612p(getContext());
156:         this.f2037e = c0612p2;
157:         c0612p2.f2372m = true;
158:         c0612p2.f2373n = true;
159:         ViewGroup.LayoutParams layoutParams = new ViewGroup.LayoutParams(-2, -1);
160:         menuC20438mMo1561c.m52039b(this.f2037e, this.f2035c);
161:         C0612p c0612p3 = this.f2037e;
162:         InterfaceC20423b0 interfaceC20423b0 = c0612p3.f2368i;
207:     /* renamed from: e */
208:     public final void m1600e() {
209:         removeAllViews();
210:         this.f2046n = null;
211:         this.f2036d = null;
212:         this.f2037e = null;
213:         View view = this.f2045m;
214:         if (view != null) {
215:             view.setOnClickListener(null);
216:         }
217:     }
218: 
219:     @Override // android.view.ViewGroup
220:     public final ViewGroup.LayoutParams generateDefaultLayoutParams() {
221:         return new ViewGroup.MarginLayoutParams(-1, -2);
222:     }
223: 
224:     @Override // android.view.ViewGroup
225:     public final ViewGroup.LayoutParams generateLayoutParams(AttributeSet attributeSet) {
226:         return new ViewGroup.MarginLayoutParams(getContext(), attributeSet);
227:     }
228: 
229:     public int getAnimatedVisibility() {
230:         return this.f2039g != null ? this.f2034b.f2193a : getVisibility();
231:     }
232: 
```

## work/decompiled/sources/androidx/appcompat/widget/Toolbar.java

Símbolos: setOnClickListener

```java
437:             AppCompatImageButton appCompatImageButton = new AppCompatImageButton(getContext(), null, R.attr.toolbarNavigationButtonStyle);
438:             this.f2169i = appCompatImageButton;
439:             appCompatImageButton.setImageDrawable(this.f2167g);
440:             this.f2169i.setContentDescription(this.f2168h);
441:             C0601m3 c0601m3M1619h = m1619h();
442:             c0601m3M1619h.f2355a = (this.f2175o & 112) | 8388611;
443:             c0601m3M1619h.f2356b = 2;
444:             this.f2169i.setLayoutParams(c0601m3M1619h);
445:             this.f2169i.setOnClickListener(new ViewOnClickListenerC0547c(this, 1));
446:         }
447:     }
448: 
449:     @Override // android.view.ViewGroup
450:     public final boolean checkLayoutParams(ViewGroup.LayoutParams layoutParams) {
451:         return super.checkLayoutParams(layoutParams) && (layoutParams instanceof C0601m3);
452:     }
453: 
454:     /* renamed from: d */
455:     public final void m1626d() {
456:         if (this.f2181u == null) {
457:             C0655x2 c0655x2 = new C0655x2();
458:             c0655x2.f2510a = 0;
459:             c0655x2.f2511b = 0;
460:             c0655x2.f2512c = Integer.MIN_VALUE;
461:             c0655x2.f2513d = Integer.MIN_VALUE;
462:             c0655x2.f2514e = 0;
1497:         AppCompatImageButton appCompatImageButton2 = this.f2165e;
1498:         if (appCompatImageButton2 != null) {
1499:             appCompatImageButton2.setImageDrawable(drawable);
1500:         }
1501:     }
1502: 
1503:     public void setNavigationOnClickListener(View.OnClickListener onClickListener) {
1504:         m1629g();
1505:         this.f2165e.setOnClickListener(onClickListener);
1506:     }
1507: 
1508:     public void setOnMenuItemClickListener(InterfaceC0606n3 interfaceC0606n3) {
1509:         this.f2150J = interfaceC0606n3;
1510:     }
1511: 
1512:     public void setOverflowIcon(Drawable drawable) {
1513:         m1627e();
1514:         this.f2162b.setOverflowIcon(drawable);
1515:     }
1516: 
1517:     public void setPopupTheme(int i8) {
1518:         if (this.f2172l != i8) {
1519:             this.f2172l = i8;
1520:             if (i8 == 0) {
1521:                 this.f2171k = getContext();
1522:             } else {
```

## work/decompiled/sources/androidx/media3/p021ui/PlayerView.java

Símbolos: setOnClickListener

```java
317:             if (i17 == 2) {
318:                 this.f4422e = new TextureView(context);
319:             } else if (i17 == 3) {
320:                 try {
321:                     int i26 = C0313l.f1296m;
322:                     this.f4422e = (View) C0313l.class.getConstructor(Context.class).newInstance(context);
323:                     z16 = true;
324:                     this.f4422e.setLayoutParams(layoutParams);
325:                     this.f4422e.setOnClickListener(viewOnClickListenerC19714x);
326:                     this.f4422e.setClickable(false);
327:                     aspectRatioFrameLayout.addView(this.f4422e, 0);
328:                 } catch (Exception e11) {
329:                     C20730a.m52521u("spherical_gl_surface_view requires an ExoPlayer dependency", e11);
330:                     throw th2;
331:                 }
332:             } else if (i17 != 4) {
333:                 SurfaceView surfaceView = new SurfaceView(context);
334:                 if (Build.VERSION.SDK_INT >= 34) {
335:                     AbstractC0879n.m2528A(surfaceView);
336:                 }
337:                 this.f4422e = surfaceView;
338:             } else {
339:                 try {
340:                     int i27 = C26649u.f107060c;
341:                     this.f4422e = (View) C26649u.class.getConstructor(Context.class).newInstance(context);
342:                 } catch (Exception e12) {
343:                     C20730a.m52521u("video_decoder_gl_surface_view requires an ExoPlayer dependency", e12);
344:                     throw th2;
345:                 }
346:             }
347:             z16 = false;
348:             this.f4422e.setLayoutParams(layoutParams);
349:             this.f4422e.setOnClickListener(viewOnClickListenerC19714x);
350:             this.f4422e.setClickable(false);
351:             aspectRatioFrameLayout.addView(this.f4422e, 0);
352:         }
353:         this.f4423f = z16;
354:         this.f4424g = Build.VERSION.SDK_INT == 34 ? new C19219w0() : null;
355:         this.f4431n = (FrameLayout) findViewById(R.id.exo_ad_overlay);
356:         this.f4432o = (FrameLayout) findViewById(R.id.exo_overlay);
357:         this.f4425h = (ImageView) findViewById(R.id.exo_image);
358:         this.f4441x = i15;
359:         try {
360:             cls = ExoPlayer.class;
361:             Class<?>[] clsArr = new Class[1];
362:             i21 = 0;
363:             try {
364:                 clsArr[0] = ImageOutput.class;
365:                 method = cls.getMethod("setImageOutput", clsArr);
366:                 objNewProxyInstance = Proxy.newProxyInstance(ImageOutput.class.getClassLoader(), new Class[]{ImageOutput.class}, new InvocationHandler() { // from class: n9.w
```

## work/decompiled/sources/b10/C1814h.java

Símbolos: setOnClickListener

```java
97:         RecyclerView recyclerView = abstractC2409l1.f8918z;
98:         this.f6964D = abstractC2409l1;
99:         C21032g c21032g = new C21032g();
100:         this.f6965E = c21032g;
101:         Context context = getContext();
102:         context.getClass();
103:         ((ComposeView) findViewById(R.id.cvBottomComponent)).setContent(new C18504b(1026544449, new C0833u(this, 6), true));
104:         abstractC2409l1.f8911B.setText(getContext().getString(R.string.open_xx, context.getString(R.string.app_name)));
105:         abstractC2409l1.f8917y.setOnClickListener(new ViewOnClickListenerC1800a(this, 1));
106:         abstractC2409l1.f8913u.setOnClickListener(new ViewOnClickListenerC1800a(this, 2));
107:         abstractC2409l1.f8914v.setOnClickListener(new ViewOnClickListenerC1800a(this, 3));
108:         abstractC2409l1.f8910A.setOnClickListener(new ViewOnClickListenerC1800a(this, 4));
109:         AppCompatImageView appCompatImageView = abstractC2409l1.f8915w;
110:         appCompatImageView.setOnClickListener(new ViewOnClickListenerC1800a(this, 5));
111:         AbstractC23442g0.m56208A(AbstractC1163n1.m3431c(c26558j), null, null, new C0043k0(appCompatImageView, continuation, 8), 3);
112:         int i11 = 0;
113:         appCompatImageView.setVisibility(AbstractC20991y.m53383d() ? 8 : 0);
114:         recyclerView.setLayoutManager(new LinearLayoutManager(0, false));
115:         recyclerView.setItemAnimator(null);
116:         this.f6969u = new C0112e(floatingWindowService, context, interfaceC2030q);
117:         recyclerView.addItemDecoration(new C21029d((int) ((8.0f * context.getResources().getDisplayMetrics().density) + 0.5f)));
118:         C0112e c0112e = this.f6969u;
119:         if (c0112e == null) {
120:             AbstractC18360m.m50128j("historyAdapter");
121:             throw null;
122:         }
123:         recyclerView.setAdapter(c0112e);
124:         AbstractC23442g0.m56208A(AbstractC1142g1.m3398f(c21032g), null, null, new C1806d(this, continuation, i11), 3);
125:     }
126: 
127:     public final InterfaceC2030q getAction() {
189:             linearLayout.getClass();
190:             linearLayout.setVisibility(8);
191:         } else {
192:             LinearLayout linearLayout2 = abstractC2409l1.f8917y;
193:             linearLayout2.getClass();
194:             linearLayout2.setVisibility(0);
195:             abstractC2409l1.f8912t.setImageResource(R.mipmap.ic_launcher_compose);
196:             abstractC2409l1.f8911B.setText(getContext().getString(R.string.open_xx, getContext().getString(R.string.app_name)));
197:             abstractC2409l1.f8917y.setOnClickListener(new ViewOnClickListenerC1800a(this, 0));
198:         }
199:         AbstractC23442g0.m56208A(AbstractC1142g1.m3398f(c21032g), null, null, new C1806d(this, null, 1), 3);
200:     }
201: 
202:     @Override // android.view.ViewGroup, android.view.View
203:     public final void onDetachedFromWindow() {
204:         super.onDetachedFromWindow();
205:         this.f6965E.f75538b.m3391e(EnumC1186w.CREATED);
206:     }
207: 
208:     public final void setOnBuyVipAction(InterfaceC2025l interfaceC2025l) {
209:         this.f6962B = interfaceC2025l;
210:     }
211: 
212:     public final void setOnClickUserAction(InterfaceC2025l interfaceC2025l) {
213:         this.f6963C = interfaceC2025l;
214:     }
```

## work/decompiled/sources/b10/C1830p.java

Símbolos: ExtractResult

```java
16: import com.airbnb.lottie.C2730j;
17: import com.airbnb.lottie.EnumC2712a;
18: import com.atlasv.android.basead3.business.showconfig.AdShowConfig;
19: import com.atlasv.android.downloads.p080db.LinkInfo;
20: import f00.C13593y;
21: import f20.C13642s;
22: import i60.AbstractC15197b0;
23: import instasaver.instagram.video.downloader.photo.app.App;
24: import instasaver.instagram.video.downloader.photo.extract.ExtractResult;
25: import instasaver.instagram.video.downloader.photo.parse.reptile.ReptileConfig;
26: import j20.C17529b;
27: import java.io.File;
28: import kotlin.coroutines.Continuation;
29: import ky.C18444a;
30: import kz.AbstractC18462o;
31: import l50.C18598a0;
32: import l50.C18613o;
33: import m50.AbstractC19078q;
34: import my.C19399w;
35: import p027b1.C1636k0;
36: import p027b1.EnumC1664m6;
37: import p1054y0.C25368m0;
38: import p20.AbstractC20970d;
39: import p528dx.C12976d;
40: import p551en.AbstractC13365b;
41: import p551en.EnumC13364a;
311:                             }
312:                         }
313:                     }
314:                     uriM50231c = null;
315:                 }
316:                 if (uriM50231c != null) {
317:                     C1360m0 c1360m05 = C19399w.f70637a;
318:                     C19399w.m51287b(null, "extraction_success");
319:                     ExtractResult extractResult = (ExtractResult) C22013a.f78645a.get(c20335d.f72526a.f73739b);
320:                     if (extractResult != null) {
321:                         C20335d c20335d2 = (C20335d) this.f7050u;
322:                         InterfaceC2029p interfaceC2029p = (InterfaceC2029p) this.f7051v;
323:                         extractResult.setCode(4099);
324:                         String string = uriM50231c.toString();
325:                         string.getClass();
326:                         extractResult.setUri(string);
327:                         C18613o c18613o = C19314m.f70390a;
328:                         C19314m.m51201i().mo55740a(new C13593y(c20335d, 5));
329:                         c20335d.f72532g = true;
330:                         LinkInfo linkInfo = (LinkInfo) AbstractC19078q.m50913i1(0, c20335d.f72527b);
331:                         if (linkInfo != null) {
332:                             linkInfo.setEndCause(Integer.valueOf(EnumC19319r.SUCCESS.ordinal()));
333:                             if (C19314m.m51201i().mo51787e(3)) {
334:                                 String strM56031k = null;
335:                                 for (AbstractC23015c abstractC23015c2 : AbstractC23016d.f81303c) {
336:                                     if (strM56031k == null && abstractC23015c2.mo51787e(3)) {
337:                                         strM56031k = AbstractC23310a.m56031k(c20335d.f72526a.f73749l, "updateAudioExtractSuccess: totalLength: ");
338:                                     }
339:                                     abstractC23015c2.m55748g(3, strM56031k, null);
340:                                 }
341:                             }
342:                             C19314m.m51202j().m52319b(linkInfo);
343:                             C19314m.m51203k().m52362a(c20335d.f72526a);
```

## work/decompiled/sources/b20/C1869i.java

Símbolos: ins_parse

```java
186: 
187:     @Override // p896rm.C22300c
188:     /* renamed from: k */
189:     public final String mo4306k() {
190:         String strM4470b = AbstractC1977t0.m4470b("server_parse_request_url_new_v2", "");
191:         if (strM4470b.length() <= 0) {
192:             strM4470b = null;
193:         }
194:         return strM4470b == null ? "https://downloader-api-service-709322174368.us-central1.run.app/v1/ins_parse/app" : strM4470b;
195:     }
196: 
197:     @Override // p896rm.C22300c
198:     /* renamed from: l */
199:     public final long mo4307l() {
200:         C25059m1 c25059m1 = AbstractC1977t0.f7451a;
201:         return C18432d.m50211e().m50217f("server_parse_timeout_new");
202:     }
203: 
204:     @Override // p896rm.C22300c
205:     /* renamed from: m */
206:     public final String mo4308m() {
207:         return C1958k.m4452a();
208:     }
209: 
210:     @Override // p896rm.C22300c
211:     /* renamed from: n */
```

## work/decompiled/sources/b20/C1898w0.java

Símbolos: ins_parse

```java
431:         int i14 = 1;
432:         String str2 = null;
433:         switch (this.f7257r) {
434:             case 0:
435:                 EnumC20334c enumC20334c = (EnumC20334c) this.f7259t;
436:                 EnumC22077a enumC22077a = EnumC22077a.COROUTINE_SUSPENDED;
437:                 AbstractC20970d.m53329B(obj);
438:                 C25059m1 c25059m1 = AbstractC1977t0.f7451a;
439:                 boolean zM50215c = C18432d.m50211e().m50215c("force_disable_ins_parse");
440:                 C18613o c18613o = C22299b.f79243a;
441:                 String str3 = (String) this.f7258s;
442:                 str3.getClass();
443:                 if (AbstractC13365b.m42597e(str3) || AbstractC13365b.m42598f(str3)) {
444:                     C19390n c19390n = C19390n.f70615a;
445:                     z4 = !((Boolean) C19390n.f70621g.getValue()).booleanValue();
446:                 }
447:                 InterfaceC14520h interfaceC14520h = (zM50215c || !z4) ? (C14518f) C1904z0.f7289r.getValue() : (C14521i) C1904z0.f7288q.getValue();
448:                 C5598d c5598d = AbstractC23875e.f83894c;
449:                 c5598d.m19616d(true);
450:                 interfaceC14520h.mo44172a(str3, enumC20334c.toString(), new C13304c(enumC20334c));
451:                 c5598d.m19616d(false);
452:                 return C18598a0.f67992a;
453:             case 1:
454:                 EnumC22077a enumC22077a2 = EnumC22077a.COROUTINE_SUSPENDED;
455:                 AbstractC20970d.m53329B(obj);
456:                 C22070b c22070b = (C22070b) this.f7258s;
```

## work/decompiled/sources/b20/RunnableC1852b0.java

Símbolos: DownloadActivity

```java
1: package b20;
2: 
3: import android.content.Context;
4: import android.view.ViewGroup;
5: import com.android.now.appcontext.AppContextHolder;
6: import com.applovin.impl.C3123l4;
7: import com.inmobi.media.AbstractC6670Tg;
8: import com.vungle.ads.internal.p496ui.VungleWebClient;
9: import instasaver.instagram.video.downloader.photo.batchdownload.BatchDownloadActivity;
10: import ke.C18283a;
11: import m10.C19007y;
12: import p009a7.AbstractC0246k0;
13: import p1021wz.EnumC24687b;
14: import p635i7.C15227b0;
15: import p635i7.C15280t;
16: import p635i7.SurfaceHolderCallbackC15290y;
17: import p707k7.C18137g;
18: import vu.AbstractC24139a;
19: import x80.C25059m1;
20: import yads.C25653em;
21: import yads.yi5;
22: 
23: /* compiled from: r8-map-id-861751c5f80e8ec6d9dbb734131bd5b0e4376fce1934f3571fef7c4ec00f9b61 */
24: /* renamed from: b20.b0 */
25: /* loaded from: classes6.dex */
26: public final /* synthetic */ class RunnableC1852b0 implements Runnable {
49:             case 0:
50:                 String str = (String) obj;
51:                 if (!z4) {
52:                     AppContextHolder.Companion.getClass();
53:                     Context contextM49996d = C18283a.m49996d();
54:                     if (contextM49996d == null) {
55:                         contextM49996d = C18283a.m49995c();
56:                     }
57:                     int i11 = BatchDownloadActivity.f58346s;
58:                     AbstractC24139a.m57001g(contextM49996d, str, EnumC24687b.MAIN_PARSE);
59:                     break;
60:                 } else {
61:                     C25059m1 c25059m1 = C19007y.f69162r;
62:                     Boolean bool = Boolean.TRUE;
63:                     c25059m1.getClass();
64:                     c25059m1.m58491l(null, bool);
65:                     break;
66:                 }
67:             case 1:
68:                 ((C3123l4) obj).m7688a(z4);
69:                 break;
70:             case 2:
71:                 VungleWebClient.m65879notifyPropertiesChange$lambda25(z4, (VungleWebClient) obj);
72:                 break;
73:             case 3:
74:                 AbstractC6670Tg.m21908a((Context) obj, z4);
```

## work/decompiled/sources/c00/C2444s1.java

Símbolos: setOnClickListener

```java
111:             ConstraintLayout constraintLayout = this.f9123t;
112:             constraintLayout.getClass();
113:             constraintLayout.setVisibility(z4 ? 0 : 4);
114:             ConstraintLayout constraintLayout2 = this.f9143y;
115:             constraintLayout2.getClass();
116:             constraintLayout2.setVisibility(objArr == true ? 0 : 8);
117:         }
118:         if ((j3 & 4) != 0) {
119:             this.f9125v.setOnClickListener(this.f9144z);
120:         }
121:     }
122: 
123:     @Override // p705k5.AbstractC18097m
124:     /* renamed from: S */
125:     public final boolean mo4932S() {
126:         synchronized (this) {
127:             try {
128:                 return this.f9142A != 0;
129:             } catch (Throwable th2) {
130:                 throw th2;
131:             }
132:         }
133:     }
134: 
135:     @Override // p705k5.AbstractC18097m
136:     /* renamed from: Y */
```

## work/decompiled/sources/com/applovin/impl/AbstractActivityC3118l.java

Símbolos: setOnClickListener

```java
345:         setTitle(this.f12097d.m7795k());
346:         this.f12107n = (ListView) findViewById(C3443R.id.listView);
347:         this.f12108o = findViewById(C3443R.id.ad_presenter_view);
348:         this.f12109p = (AdControlButton) findViewById(C3443R.id.ad_control_button);
349:         this.f12110q = (TextView) findViewById(C3443R.id.status_textview);
350:         this.f12107n.setAdapter((ListAdapter) this.f12097d);
351:         this.f12110q.setText(m7656a());
352:         this.f12110q.setTypeface(Typeface.DEFAULT_BOLD);
353:         this.f12109p.setOnClickListener(this);
354:         ShapeDrawable shapeDrawable = new ShapeDrawable();
355:         shapeDrawable.setPadding(0, 10, 0, 0);
356:         shapeDrawable.getPaint().setColor(-1);
357:         shapeDrawable.getPaint().setShadowLayer(10, 0.0f, -10, 855638016);
358:         shapeDrawable.setShape(new RectShape());
359:         LayerDrawable layerDrawable = new LayerDrawable(new Drawable[]{shapeDrawable});
360:         layerDrawable.setLayerInset(0, 0, 10, 0, 0);
361:         this.f12108o.setBackground(layerDrawable);
362:     }
363: 
364:     @Override // com.applovin.impl.AbstractActivityC3196n3, android.app.Activity
365:     public void onDestroy() {
366:         super.onDestroy();
367:         if (this.f12096c != null) {
368:             this.f12094a.m9566s0().m7280a(this.f12106m);
369:         }
370:         MaxAdView maxAdView = this.f12098e;
```

## work/decompiled/sources/com/applovin/impl/AbstractActivityC3206o1.java

Símbolos: setOnClickListener

```java
58:             return;
59:         }
60:         setTitle(this.f12691a.m8844d() + " - " + this.f12691a.m8846f());
61:         setContentView(C3443R.layout.creative_debugger_displayed_ad_detail_activity);
62:         m8517b();
63:         AbstractC3043e8.m7160a(findViewById(R.id.content), this.f12692b);
64:         Button button = (Button) findViewById(C3443R.id.report_ad_button);
65:         this.f12694d = button;
66:         button.setOnClickListener(new ViewOnClickListenerC3032d9(this, 1));
67:     }
68: 
69:     @Override // android.app.Activity
70:     public boolean onCreateOptionsMenu(Menu menu) {
71:         getMenuInflater().inflate(C3443R.menu.creative_debugger_displayed_ad_activity_menu, menu);
72:         return true;
73:     }
74: 
75:     @Override // android.app.Activity
76:     public boolean onOptionsItemSelected(MenuItem menuItem) {
77:         if (!m8516a()) {
78:             finish();
79:             return false;
80:         }
81:         if (C3443R.id.action_share != menuItem.getItemId()) {
82:             return super.onOptionsItemSelected(menuItem);
83:         }
```

## work/decompiled/sources/com/applovin/impl/AbstractC3378w1.java

Símbolos: setOnClickListener

```java
363:             this.f13837j = new C2986k(c3012c2, activity);
364:         }
365:         c3303k.m9551k().trackImpression(abstractC3288b);
366:         List listM9170F = abstractC3288b.m9170F();
367:         if (abstractC3288b.m9256r() >= 0 || listM9170F != null) {
368:             C2982g c2982g = new C2982g(abstractC3288b.m9252p(), activity);
369:             this.f13838k = c2982g;
370:             c2982g.setVisibility(8);
371:             c2982g.setOnClickListener(hVar);
372:         } else {
373:             this.f13838k = null;
374:         }
375:         C2982g c2982g2 = new C2982g(AbstractC2980e.a.WHITE_ON_TRANSPARENT, activity);
376:         this.f13839l = c2982g2;
377:         c2982g2.setOnClickListener(new ViewOnClickListenerC3032d9(this, 2));
378:         if (abstractC3288b.m9202V0()) {
379:             this.f13835h = new b();
380:         } else {
381:             this.f13835h = null;
382:         }
383:         this.f13834g = new c(c3303k);
384:         if (abstractC3288b.m9194R0()) {
385:             this.f13819D = c3303k.m9559p().m9402b();
386:             this.f13818C = new d(handler, c3303k);
387:             activity.getContentResolver().registerContentObserver(Settings.System.CONTENT_URI.buildUpon().appendPath("volume_music_speaker").build(), false, this.f13818C);
388:         }
389:     }
390: 
391:     /* renamed from: B */
392:     private void m10285B() {
393:         if (this.f13835h != null) {
394:             this.f13829b.m9559p().m9401a(this.f13835h);
```

## work/decompiled/sources/com/applovin/impl/AbstractViewOnClickListenerC3264s2.java

Símbolos: setOnClickListener

```java
110:         if (view == null) {
111:             view = LayoutInflater.from(viewGroup.getContext()).inflate(item.m8919j(), viewGroup, false);
112:             c3240q2 = new C3240q2();
113:             c3240q2.f12936a = (TextView) view.findViewById(R.id.text1);
114:             c3240q2.f12937b = (TextView) view.findViewById(R.id.text2);
115:             c3240q2.f12938c = (ImageView) view.findViewById(C3443R.id.imageView);
116:             c3240q2.f12939d = (ImageView) view.findViewById(C3443R.id.detailImageView);
117:             view.setTag(c3240q2);
118:             view.setOnClickListener(this);
119:             view.setBackground(m8964a(view));
120:         } else {
121:             c3240q2 = (C3240q2) view.getTag();
122:         }
123:         c3240q2.m8848a(i8);
124:         c3240q2.m8849a(item);
125:         view.setEnabled(item.mo7798o());
126:         return view;
127:     }
128: 
129:     @Override // android.widget.BaseAdapter, android.widget.Adapter
130:     public int getViewTypeCount() {
131:         return C3252r2.m8913n();
132:     }
133: 
134:     @Override // android.widget.BaseAdapter, android.widget.ListAdapter
135:     public boolean isEnabled(int i8) {
```

## work/decompiled/sources/com/applovin/impl/C2962a2.java

Símbolos: setOnClickListener

```java
286:             appLovinVideoView.setOnTouchListener(new AppLovinTouchToClickListener(c3303k, C3393x4.f14177e0, activity, eVar));
287:             view.setOnTouchListener(new ViewOnTouchListenerC3349t8(0));
288:         }
289:         f fVar = new f(this, aVar);
290:         if (abstractC3288b.m9230d0() >= 0) {
291:             C2982g c2982g = new C2982g(abstractC3288b.m9199U(), activity);
292:             this.f11113R = c2982g;
293:             c2982g.setVisibility(8);
294:             c2982g.setOnClickListener(fVar);
295:         } else {
296:             this.f11113R = null;
297:         }
298:         if (m6400a(this.f11127f0, c3303k)) {
299:             ImageView imageView = new ImageView(activity);
300:             this.f11115T = imageView;
301:             imageView.setScaleType(ImageView.ScaleType.FIT_CENTER);
302:             imageView.setClickable(true);
303:             imageView.setOnClickListener(fVar);
304:             m6404e(this.f11127f0);
305:         } else {
306:             this.f11115T = null;
307:         }
308:         String strM9218a0 = abstractC3288b.m9218a0();
309:         if (StringUtils.isValidString(strM9218a0)) {
310:             C3139m8 c3139m8 = new C3139m8(c3303k);
311:             c3139m8.m7856a(new WeakReference(dVar));
312:             C2987l c2987l = new C2987l(abstractC3288b.m9209Z(), abstractC3288b, c3139m8, activity);
313:             this.f11116U = c2987l;
314:             c2987l.m6663a(strM9218a0);
315:         } else {
316:             this.f11116U = null;
317:         }
318:         if (zMo8584C0) {
319:             C2959a c2959a = new C2959a(activity, ((Integer) c3303k.m9512a(C3393x4.f14233k2)).intValue(), R.attr.progressBarStyleLarge);
320:             this.f11112Q = c2959a;
```

## work/decompiled/sources/com/applovin/impl/C3036e1.java

Símbolos: setOnClickListener

```java
451:         if (this.f11679j) {
452:             button.setOnTouchListener(new View.OnTouchListener() { // from class: com.applovin.impl.c9
453:                 @Override // android.view.View.OnTouchListener
454:                 public final boolean onTouch(View view, MotionEvent motionEvent) {
455:                     return this.f11440b.m7036a(frameLayout, view, motionEvent);
456:                 }
457:             });
458:         } else {
459:             button.setOnClickListener(new ViewOnClickListenerC3032d9(this, 0));
460:         }
461:         if (AbstractC3205o0.m8489d()) {
462:             button.setElevation(AppLovinSdkUtils.dpToPx(activity, 5));
463:         }
464:         return button;
465:     }
466: 
467:     /* JADX INFO: Access modifiers changed from: private */
468:     /* renamed from: a */
469:     public /* synthetic */ boolean m7036a(FrameLayout frameLayout, View view, MotionEvent motionEvent) {
470:         if (motionEvent.getAction() == 0) {
471:             this.f11680k = SystemClock.elapsedRealtime();
472:             AppLovinSdkUtils.runOnUiThreadDelayed(new RunnableC3421z8(this, 2), 10000L);
473:             return true;
474:         }
475:         if (motionEvent.getAction() != 1 && motionEvent.getAction() != 3) {
476:             return true;
```

## work/decompiled/sources/com/applovin/impl/C3414z1.java

Símbolos: setOnClickListener

```java
84:         super(abstractC3288b, activity, map, c3303k, appLovinAdClickListener, appLovinAdDisplayListener, appLovinAdVideoPlaybackListener);
85:         HashSet hashSet = new HashSet();
86:         this.f14483q0 = hashSet;
87:         C3212o7 c3212o7 = (C3212o7) abstractC3288b;
88:         this.f14482p0 = c3212o7;
89:         if (c3212o7.m8602r1()) {
90:             ImageView imageViewM10204a = C3360u7.m10204a(c3212o7.m8597l1().m10210e(), activity, c3303k);
91:             this.f11119X = imageViewM10204a;
92:             imageViewM10204a.setOnClickListener(new ViewOnClickListenerC3008bb(this, abstractC3288b, c3303k, activity, 0));
93:         }
94:         C3212o7.d dVar = C3212o7.d.VIDEO;
95:         hashSet.addAll(c3212o7.m8588a(dVar, AbstractC3420z7.f14544a));
96:         m10597a(C3212o7.d.IMPRESSION);
97:         m10599a(dVar, "creativeView");
98:         c3212o7.getAdEventTracker().m7242g();
99:     }
100: 
101:     /* renamed from: V */
102:     private boolean m10594V() {
103:         return this.f11119X != null && this.f14482p0.m8602r1();
104:     }
105: 
106:     /* renamed from: W */
107:     private void m10595W() {
108:         if (!m6412G() || this.f14483q0.isEmpty()) {
109:             return;
```

## work/decompiled/sources/com/applovin/impl/DialogC3249r.java

Símbolos: setOnClickListener

```java
54:         layoutParams.addRule(12);
55:         ImageButton imageButton = new ImageButton(this.f12967c);
56:         imageButton.setLayoutParams(layoutParams);
57:         imageButton.setImageDrawable(this.f12967c.getResources().getDrawable(C3443R.drawable.applovin_ic_x_mark));
58:         imageButton.setScaleType(ImageView.ScaleType.FIT_CENTER);
59:         imageButton.setColorFilter(-1);
60:         imageButton.setBackground(null);
61:         final int i8 = 0;
62:         imageButton.setOnClickListener(new View.OnClickListener(this) { // from class: com.applovin.impl.ja
63: 
64:             /* renamed from: c */
65:             public final /* synthetic */ DialogC3249r f12057c;
66: 
67:             {
68:                 this.f12057c = this;
69:             }
70: 
71:             @Override // android.view.View.OnClickListener
72:             public final void onClick(View view) {
73:                 switch (i8) {
74:                     case 0:
75:                         this.f12057c.m8876a(view);
76:                         break;
77:                     default:
78:                         this.f12057c.m8878b(view);
79:                         break;
82:         });
83:         RelativeLayout relativeLayout = new RelativeLayout(this.f12967c);
84:         this.f12968d = relativeLayout;
85:         relativeLayout.setLayoutParams(new RelativeLayout.LayoutParams(-1, -1));
86:         this.f12968d.setBackgroundColor(Integer.MIN_VALUE);
87:         this.f12968d.addView(imageButton);
88:         this.f12968d.addView(this.f12965a);
89:         final int i11 = 1;
90:         this.f12968d.setOnClickListener(new View.OnClickListener(this) { // from class: com.applovin.impl.ja
91: 
92:             /* renamed from: c */
93:             public final /* synthetic */ DialogC3249r f12057c;
94: 
95:             {
96:                 this.f12057c = this;
97:             }
98: 
99:             @Override // android.view.View.OnClickListener
100:             public final void onClick(View view) {
101:                 switch (i11) {
102:                     case 0:
103:                         this.f12057c.m8876a(view);
104:                         break;
105:                     default:
106:                         this.f12057c.m8878b(view);
107:                         break;
```

## work/decompiled/sources/com/applovin/impl/adview/DialogC2981f.java

Símbolos: setOnClickListener

```java
80:                 return;
81:             }
82:             return;
83:         }
84:         AbstractC2980e abstractC2980eM6636a = AbstractC2980e.m6636a(aVar, this.f11271a);
85:         this.f11277g = abstractC2980eM6636a;
86:         abstractC2980eM6636a.setVisibility(8);
87:         final int i8 = 0;
88:         this.f11277g.setOnClickListener(new View.OnClickListener(this) { // from class: com.applovin.impl.adview.s
89: 
90:             /* renamed from: c */
91:             public final /* synthetic */ DialogC2981f f11302c;
92: 
93:             {
94:                 this.f11302c = this;
95:             }
96: 
97:             @Override // android.view.View.OnClickListener
98:             public final void onClick(View view) {
99:                 switch (i8) {
100:                     case 0:
101:                         this.f11302c.m6643a(view);
102:                         break;
103:                     default:
104:                         this.f11302c.m6645b(view);
105:                         break;
122:         View view = new View(this.f11271a);
123:         view.setBackgroundColor(0);
124:         int i11 = iM6640a + iM6640a4;
125:         RelativeLayout.LayoutParams layoutParams = new RelativeLayout.LayoutParams(i11, i11);
126:         layoutParams.addRule(10);
127:         layoutParams.addRule(((Boolean) this.f11272b.m9512a(c3393x4)).booleanValue() ? 9 : 11);
128:         layoutParams.setMargins(iM6640a3 - m6640a(5), iM6640a2 - m6640a(5), iM6640a3 - m6640a(5), 0);
129:         final int i12 = 1;
130:         view.setOnClickListener(new View.OnClickListener(this) { // from class: com.applovin.impl.adview.s
131: 
132:             /* renamed from: c */
133:             public final /* synthetic */ DialogC2981f f11302c;
134: 
135:             {
136:                 this.f11302c = this;
137:             }
138: 
139:             @Override // android.view.View.OnClickListener
140:             public final void onClick(View view2) {
141:                 switch (i12) {
142:                     case 0:
143:                         this.f11302c.m6643a(view2);
144:                         break;
145:                     default:
146:                         this.f11302c.m6645b(view2);
147:                         break;
```

## work/decompiled/sources/com/applovin/impl/mediation/debugger/p072ui/testmode/AbstractActivityC3172a.java

Símbolos: setOnClickListener

```java
200:             return;
201:         }
202:         MaxInterstitialAd maxInterstitialAd = new MaxInterstitialAd("test_mode_interstitial", this.f12438b.m9578y0(), this);
203:         this.f12441e = maxInterstitialAd;
204:         maxInterstitialAd.setExtraParameter("disable_auto_retries", "true");
205:         this.f12441e.setListener(this);
206:         AdControlButton adControlButton = (AdControlButton) findViewById(C3443R.id.interstitial_control_button);
207:         this.f12450n = adControlButton;
208:         adControlButton.setOnClickListener(this);
209:         this.f12450n.setFormat(maxAdFormat);
210:     }
211: 
212:     /* renamed from: c */
213:     private void m8104c() {
214:         this.f12456t = (FrameLayout) findViewById(C3443R.id.mrec_ad_view_container);
215:         List listM7124r = this.f12437a.m7124r();
216:         MaxAdFormat maxAdFormat = MaxAdFormat.MREC;
217:         if (!listM7124r.contains(maxAdFormat)) {
218:             findViewById(C3443R.id.mrec_control_view).setVisibility(8);
219:             this.f12456t.setVisibility(8);
220:             return;
221:         }
222:         MaxAdView maxAdView = new MaxAdView("test_mode_mrec", maxAdFormat, this.f12438b.m9578y0(), this);
223:         this.f12440d = maxAdView;
224:         maxAdView.setExtraParameter("disable_auto_retries", "true");
225:         this.f12440d.setExtraParameter("disable_precache", "true");
226:         this.f12440d.setExtraParameter("allow_pause_auto_refresh_immediately", "true");
227:         this.f12440d.stopAutoRefresh();
228:         this.f12440d.setListener(this);
229:         this.f12456t.addView(this.f12440d, new FrameLayout.LayoutParams(-1, -1));
230:         AdControlButton adControlButton = (AdControlButton) findViewById(C3443R.id.mrec_control_button);
231:         this.f12449m = adControlButton;
232:         adControlButton.setOnClickListener(this);
233:         this.f12449m.setFormat(maxAdFormat);
234:     }
235: 
236:     /* renamed from: d */
237:     private void m8107d() {
238:         this.f12457u = (FrameLayout) findViewById(C3443R.id.native_ad_view_container);
239:         if (!this.f12437a.m7105I()) {
240:             findViewById(C3443R.id.native_control_view).setVisibility(8);
241:             this.f12457u.setVisibility(8);
242:             return;
243:         }
244:         MaxNativeAdView maxNativeAdView = new MaxNativeAdView(new MaxNativeAdViewBinder.Builder(C3443R.layout.max_native_ad_template_1).setTitleTextViewId(C3443R.id.applovin_native_title_text_view).setAdvertiserTextViewId(C3443R.id.applovin_native_advertiser_text_view).setBodyTextViewId(C3443R.id.applovin_native_body_text_view).setCallToActionButtonId(C3443R.id.applovin_native_cta_button).setIconImageViewId(C3443R.id.applovin_native_icon_image_view).setOptionsContentViewGroupId(C3443R.id.applovin_native_options_view).setStarRatingContentViewGroupId(C3443R.id.applovin_native_star_rating_view).setMediaContentViewGroupId(C3443R.id.applovin_native_media_content_view).build(), this);
245:         MaxNativeAdLoader maxNativeAdLoader = new MaxNativeAdLoader("test_mode_native");
246:         this.f12445i = maxNativeAdLoader;
247:         maxNativeAdLoader.setExtraParameter("disable_auto_retries", "true");
248:         this.f12445i.setNativeAdListener(new a(maxNativeAdView));
249:         this.f12445i.setRevenueListener(this);
250:         AdControlButton adControlButton = (AdControlButton) findViewById(C3443R.id.native_control_button);
251:         this.f12453q = adControlButton;
252:         adControlButton.setOnClickListener(this);
253:         this.f12453q.setFormat(MaxAdFormat.NATIVE);
254:     }
255: 
256:     /* renamed from: e */
257:     private void m8110e() {
258:         List listM7124r = this.f12437a.m7124r();
259:         MaxAdFormat maxAdFormat = MaxAdFormat.REWARDED;
260:         if (!listM7124r.contains(maxAdFormat)) {
261:             findViewById(C3443R.id.rewarded_control_view).setVisibility(8);
262:             return;
263:         }
264:         String str = "test_mode_rewarded_" + this.f12437a.m7119m();
265:         this.f12447k = str;
266:         MaxRewardedAd maxRewardedAd = MaxRewardedAd.getInstance(str, this.f12438b.m9578y0(), this);
267:         this.f12443g = maxRewardedAd;
268:         maxRewardedAd.setExtraParameter("disable_auto_retries", "true");
269:         this.f12443g.setListener(this);
270:         AdControlButton adControlButton = (AdControlButton) findViewById(C3443R.id.rewarded_control_button);
271:         this.f12452p = adControlButton;
272:         adControlButton.setOnClickListener(this);
273:         this.f12452p.setFormat(maxAdFormat);
274:     }
275: 
276:     @Override // com.applovin.impl.AbstractActivityC3196n3
277:     public C3303k getSdk() {
278:         return this.f12438b;
279:     }
280: 
281:     public String getTestModeNetwork(MaxAdFormat maxAdFormat) {
282:         return (this.f12437a.m7130x() == null || !this.f12437a.m7130x().containsKey(maxAdFormat)) ? this.f12437a.m7119m() : (String) this.f12437a.m7130x().get(maxAdFormat);
283:     }
284: 
285:     public void initialize(C3038e3 c3038e3) {
286:         this.f12437a = c3038e3;
287:         this.f12438b = c3038e3.m7121o();
288:     }
289: 
408:         findViewById(C3443R.id.app_open_ad_control_view).setVisibility(8);
409:         this.f12454r = (Button) findViewById(C3443R.id.show_mrec_button);
410:         this.f12455s = (Button) findViewById(C3443R.id.show_native_button);
411:         if (this.f12437a.m7105I() && this.f12437a.m7124r().contains(MaxAdFormat.MREC)) {
412:             this.f12457u.setVisibility(8);
413:             this.f12454r.setBackgroundColor(-1);
414:             this.f12455s.setBackgroundColor(-3355444);
415:             final int i8 = 0;
416:             this.f12454r.setOnClickListener(new View.OnClickListener(this) { // from class: com.applovin.impl.mediation.debugger.ui.testmode.b
417: 
418:                 /* renamed from: c */
419:                 public final /* synthetic */ AbstractActivityC3172a f12464c;
420: 
421:                 {
422:                     this.f12464c = this;
423:                 }
424: 
425:                 @Override // android.view.View.OnClickListener
426:                 public final void onClick(View view) {
427:                     switch (i8) {
428:                         case 0:
429:                             this.f12464c.m8095a(view);
430:                             break;
431:                         case 1:
432:                             this.f12464c.m8100b(view);
433:                             break;
436:                             break;
437:                         default:
438:                             this.f12464c.m8108d(view);
439:                             break;
440:                     }
441:                 }
442:             });
443:             final int i11 = 1;
444:             this.f12455s.setOnClickListener(new View.OnClickListener(this) { // from class: com.applovin.impl.mediation.debugger.ui.testmode.b
445: 
446:                 /* renamed from: c */
447:                 public final /* synthetic */ AbstractActivityC3172a f12464c;
448: 
449:                 {
450:                     this.f12464c = this;
451:                 }
452: 
453:                 @Override // android.view.View.OnClickListener
454:                 public final void onClick(View view) {
455:                     switch (i11) {
456:                         case 0:
457:                             this.f12464c.m8095a(view);
458:                             break;
459:                         case 1:
460:                             this.f12464c.m8100b(view);
461:                             break;
473:             this.f12455s.setVisibility(8);
474:         }
475:         this.f12458v = (Switch) findViewById(C3443R.id.native_banner_switch);
476:         this.f12459w = (Switch) findViewById(C3443R.id.native_mrec_switch);
477:         boolean zM7106J = this.f12437a.m7106J();
478:         Switch r12 = this.f12458v;
479:         if (zM7106J) {
480:             final int i12 = 2;
481:             r12.setOnClickListener(new View.OnClickListener(this) { // from class: com.applovin.impl.mediation.debugger.ui.testmode.b
482: 
483:                 /* renamed from: c */
484:                 public final /* synthetic */ AbstractActivityC3172a f12464c;
485: 
486:                 {
487:                     this.f12464c = this;
488:                 }
489: 
490:                 @Override // android.view.View.OnClickListener
491:                 public final void onClick(View view) {
492:                     switch (i12) {
493:                         case 0:
494:                             this.f12464c.m8095a(view);
495:                             break;
496:                         case 1:
497:                             this.f12464c.m8100b(view);
498:                             break;
501:                             break;
502:                         default:
503:                             this.f12464c.m8108d(view);
504:                             break;
505:                     }
506:                 }
507:             });
508:             final int i13 = 3;
509:             this.f12459w.setOnClickListener(new View.OnClickListener(this) { // from class: com.applovin.impl.mediation.debugger.ui.testmode.b
510: 
511:                 /* renamed from: c */
512:                 public final /* synthetic */ AbstractActivityC3172a f12464c;
513: 
514:                 {
515:                     this.f12464c = this;
516:                 }
517: 
518:                 @Override // android.view.View.OnClickListener
519:                 public final void onClick(View view) {
520:                     switch (i13) {
521:                         case 0:
522:                             this.f12464c.m8095a(view);
523:                             break;
524:                         case 1:
525:                             this.f12464c.m8100b(view);
526:                             break;
657:             this.f12439c.setExtraParameter("disable_auto_retries", "true");
658:             this.f12439c.setExtraParameter("disable_precache", "true");
659:             this.f12439c.setExtraParameter("allow_pause_auto_refresh_immediately", "true");
660:             this.f12439c.stopAutoRefresh();
661:             this.f12439c.setListener(this);
662:             frameLayout.addView(this.f12439c, new FrameLayout.LayoutParams(AppLovinSdkUtils.dpToPx(this, maxAdFormat.getSize().getWidth()), AppLovinSdkUtils.dpToPx(this, maxAdFormat.getSize().getHeight())));
663:             AdControlButton adControlButton = (AdControlButton) findViewById(C3443R.id.banner_control_button);
664:             this.f12448l = adControlButton;
665:             adControlButton.setOnClickListener(this);
666:             this.f12448l.setFormat(maxAdFormat);
667:             return;
668:         }
669:         findViewById(C3443R.id.banner_control_view).setVisibility(8);
670:         frameLayout.setVisibility(8);
671:     }
672: 
673:     /* renamed from: a */
674:     private AdControlButton m8091a(String str) {
675:         if (!str.equals("test_mode_banner") && !str.equals("test_mode_leader")) {
676:             if (str.equals("test_mode_mrec")) {
677:                 return this.f12449m;
678:             }
679:             if (str.equals("test_mode_interstitial")) {
680:                 return this.f12450n;
681:             }
682:             if (str.equals("test_mode_app_open")) {
```

## work/decompiled/sources/com/applovin/impl/mediation/debugger/p072ui/testmode/AdControlButton.java

Símbolos: setOnClickListener

```java
58:         this.f12428b = button;
59:         C2959a c2959a = new C2959a(getContext(), 20, R.attr.progressBarStyleSmall);
60:         this.f12429c = c2959a;
61:         EnumC3171b enumC3171b = EnumC3171b.LOAD;
62:         this.f12430d = enumC3171b;
63:         setBackgroundColor(0);
64:         FrameLayout frameLayout = new FrameLayout(context);
65:         addView(frameLayout, new FrameLayout.LayoutParams(-1, -1, 17));
66:         button.setOnClickListener(this);
67:         frameLayout.addView(button, new FrameLayout.LayoutParams(-1, -1, 17));
68:         gradientDrawable.setCornerRadius(20.0f);
69:         button.setBackground(gradientDrawable);
70:         m8087a();
71:         c2959a.setColor(-1);
72:         addView(c2959a, new FrameLayout.LayoutParams(-1, -1, 17));
73:         m8089c(enumC3171b);
74:     }
75: 
76:     /* renamed from: a */
77:     private int m8086a(EnumC3171b enumC3171b) {
78:         return EnumC3171b.LOAD == enumC3171b ? AbstractC3131m0.m7800a(C3443R.color.applovin_sdk_brand_color, getContext()) : EnumC3171b.LOADING == enumC3171b ? AbstractC3131m0.m7800a(C3443R.color.applovin_sdk_brand_color, getContext()) : AbstractC3131m0.m7800a(C3443R.color.applovin_sdk_adControlbutton_brightBlueColor, getContext());
79:     }
80: 
81:     /* renamed from: b */
82:     private String m8088b(EnumC3171b enumC3171b) {
83:         return EnumC3171b.LOAD == enumC3171b ? "Load" : EnumC3171b.LOADING == enumC3171b ? "" : "Show";
118:         }
119:         this.f12430d = enumC3171b;
120:     }
121: 
122:     public void setFormat(MaxAdFormat maxAdFormat) {
123:         this.f12431e = maxAdFormat;
124:     }
125: 
126:     public void setOnClickListener(InterfaceC3170a interfaceC3170a) {
127:         this.f12432f = interfaceC3170a;
128:     }
129: 
130:     /* renamed from: a */
131:     private void m8087a() {
132:         this.f12428b.setTextColor(new ColorStateList(new int[][]{new int[]{R.attr.state_pressed}, new int[0]}, new int[]{AbstractC3131m0.m7800a(C3443R.color.applovin_sdk_highlightTextColor, getContext()), -1}));
133:     }
134: 
135:     public AdControlButton(Context context, AttributeSet attributeSet) {
136:         this(context, attributeSet, 0);
137:     }
138: 
139:     public AdControlButton(Context context) {
140:         this(context, null, 0);
141:     }
142: }
```

## work/decompiled/sources/com/applovin/impl/sdk/nativeAd/AppLovinMediaView.java

Símbolos: setOnClickListener

```java
37:         if (mainImageUri == null && uriMo8596l0 == null) {
38:             C23626l0.m56472x("AppLovin native ad missing image AND video resources");
39:             throw null;
40:         }
41:         StrictMode.ThreadPolicy threadPolicyAllowThreadDiskReads = StrictMode.allowThreadDiskReads();
42:         if (((Boolean) c3303k.m9512a(C3393x4.f13977F2)).booleanValue()) {
43:             setOnTouchListener(new AppLovinTouchToClickListener(c3303k, C3393x4.f14195g0, context, appLovinNativeAdImpl));
44:         } else {
45:             setOnClickListener(appLovinNativeAdImpl);
46:         }
47:         ImageView imageView = (ImageView) findViewById(C3443R.id.image_view);
48:         this.imageView = imageView;
49:         if (mainImageUri != null) {
50:             ImageViewUtils.setAndDownscaleImageUri(imageView, mainImageUri);
51:         }
52:         StrictMode.setThreadPolicy(threadPolicyAllowThreadDiskReads);
53:     }
54: 
55:     public void destroy() {
56:         setOnClickListener(null);
57:         setOnTouchListener(null);
58:         removeAllViews();
59:     }
60: }
```

## work/decompiled/sources/com/applovin/impl/sdk/nativeAd/AppLovinNativeAdImpl.java

Símbolos: setOnClickListener

```java
372:     public static /* synthetic */ List lambda$getOpenMeasurementVerificationScriptResources$11(InterfaceC21909a interfaceC21909a, C3076h5 c3076h5) {
373:         return (List) interfaceC21909a.apply(c3076h5.m7417a("omid_verification_script_resources", (JSONArray) null));
374:     }
375: 
376:     /* JADX INFO: Access modifiers changed from: private */
377:     public /* synthetic */ void lambda$unregisterViewsForInteraction$0() {
378:         for (View view : this.registeredViews) {
379:             view.setOnTouchListener(null);
380:             view.setOnClickListener(null);
381:         }
382:         this.sdk.m9493O();
383:         if (C3325o.m9888a()) {
384:             this.sdk.m9493O().m9899a(this.tag, "Unregistered views: " + this.registeredViews);
385:         }
386:         this.registeredViews.clear();
387:         C3067g8 c3067g8 = this.viewableMRC50Tracker;
388:         if (c3067g8 != null) {
389:             c3067g8.m7355b();
390:         }
391:         C3067g8 c3067g82 = this.viewableMRC100Tracker;
392:         if (c3067g82 != null) {
393:             c3067g82.m7355b();
394:         }
395:         C3067g8 c3067g83 = this.viewableVideoMRC50Tracker;
396:         if (c3067g83 != null) {
397:             c3067g83.m7355b();
803:                 c3303k.m9493O();
804:                 if (C3325o.m9888a()) {
805:                     this.sdk.m9493O().m9899a(this.tag, "Registering click for view: " + view);
806:                 }
807:             }
808:             if (((Boolean) this.sdk.m9512a(C3393x4.f13977F2)).booleanValue()) {
809:                 view.setOnTouchListener(new AppLovinTouchToClickListener(this.sdk, C3393x4.f14195g0, viewGroup.getContext(), this));
810:             } else {
811:                 view.setOnClickListener(this);
812:             }
813:             this.registeredViews.add(view);
814:         }
815:         this.sdk.m9493O();
816:         if (C3325o.m9888a()) {
817:             this.sdk.m9493O().m9899a(this.tag, "Registered views: " + this.registeredViews);
818:         }
819:     }
820: 
821:     public void setEventListener(AppLovinNativeAdEventListener appLovinNativeAdEventListener) {
822:         this.eventListener = appLovinNativeAdEventListener;
823:     }
824: 
825:     public void setIconUri(Uri uri) {
826:         this.iconUri = uri;
827:     }
828: 
```

## work/decompiled/sources/com/applovin/impl/sdk/nativeAd/AppLovinOptionsView.java

Símbolos: setOnClickListener

```java
26:         imageView.setLayoutParams(new FrameLayout.LayoutParams(-1, -1));
27:         Uri privacyIconUri = appLovinNativeAdImpl.getPrivacyIconUri();
28:         if (privacyIconUri != null) {
29:             ImageViewUtils.setImageUri(imageView, privacyIconUri, c3303k);
30:         } else {
31:             imageView.setImageResource(C3443R.drawable.applovin_ic_privacy_icon_layered_list);
32:         }
33:         addView(imageView);
34:         setOnClickListener(this);
35:     }
36: 
37:     public void destroy() {
38:         setOnClickListener(null);
39:         removeAllViews();
40:     }
41: 
42:     @Override // android.view.View.OnClickListener
43:     public void onClick(View view) {
44:         if (this.nativeAd.isCustomTabsEnabled()) {
45:             this.sdk.m9579z().m7206a(this.privacyDestinationUri, this.nativeAd, this.sdk.m9570u0());
46:         } else {
47:             AbstractC3114k7.m7644a(this.privacyDestinationUri, C3303k.m9471o(), this.sdk);
48:         }
49:     }
50: }
```

## work/decompiled/sources/com/applovin/impl/sdk/nativeAd/AppLovinVastMediaView.java

Símbolos: setOnClickListener

```java
170:         this.isVideoStream = zMo8584C0;
171:         if (zMo8584C0) {
172:             AppLovinCommunicator.getInstance(context).subscribe(this, "video_caching_failed");
173:         }
174:         if (vastAd.m8602r1()) {
175:             this.industryIconImageView = C3360u7.m10204a(vastAd.m8597l1().m10210e(), context, c3303k);
176:             int iDpToPx = AppLovinSdkUtils.dpToPx(context, ((Integer) c3303k.m9512a(C3393x4.f14115W4)).intValue());
177:             this.industryIconImageView.setLayoutParams(new FrameLayout.LayoutParams(iDpToPx, iDpToPx, ((Integer) c3303k.m9512a(C3393x4.f14131Y4)).intValue()));
178:             this.industryIconImageView.setOnClickListener(new ViewOnClickListenerC3312c(this, c3310a));
179:             addView(this.industryIconImageView);
180:         }
181:         if (((Boolean) c3303k.m9512a(C3393x4.f14173d5)).booleanValue()) {
182:             LinearLayout linearLayout = new LinearLayout(context);
183:             this.videoWidgetLinearLayout = linearLayout;
184:             int iDpToPx2 = 0;
185:             linearLayout.setOrientation(0);
186:             this.videoWidgetLinearLayout.setBackgroundResource(C3443R.drawable.applovin_rounded_black_background);
187:             this.videoWidgetLinearLayout.setAlpha(((Float) c3303k.m9512a(C3393x4.f14164c5)).floatValue());
188:             ImageView imageView = new ImageView(context);
189:             this.playPauseButtonImageView = imageView;
190:             imageView.setClickable(true);
191:             ViewOnClickListenerC3315f viewOnClickListenerC3315f = new ViewOnClickListenerC3315f(this, c3310a);
192:             this.playPauseButtonImageView.setOnClickListener(viewOnClickListenerC3315f);
193:             int iDpToPx3 = AppLovinSdkUtils.dpToPx(context, ((Integer) c3303k.m9512a(C3393x4.f14147a5)).intValue());
194:             this.playPauseButtonImageView.setLayoutParams(new FrameLayout.LayoutParams(iDpToPx3, iDpToPx3));
195:             populatePlayPauseImage(false);
196:             this.videoWidgetLinearLayout.addView(this.playPauseButtonImageView);
197:             this.muteButtonImageView = new ImageView(context);
198:             if (populateMuteImage(this.isVideoMuted)) {
199:                 iDpToPx2 = AppLovinSdkUtils.dpToPx(context, ((Integer) c3303k.m9512a(C3393x4.f14139Z4)).intValue());
200:                 this.muteButtonImageView.setClickable(true);
201:                 this.muteButtonImageView.setOnClickListener(viewOnClickListenerC3315f);
202:                 this.muteButtonImageView.setLayoutParams(new FrameLayout.LayoutParams(iDpToPx2, iDpToPx2));
203:                 this.videoWidgetLinearLayout.addView(this.muteButtonImageView);
204:             }
205:             int iDpToPx4 = AppLovinSdkUtils.dpToPx(context, ((Integer) c3303k.m9512a(C3393x4.f14155b5)).intValue());
206:             this.videoWidgetLinearLayout.setPadding(iDpToPx4, iDpToPx4, iDpToPx4, iDpToPx4);
207:             int i8 = iDpToPx4 * 2;
208:             this.videoWidgetLinearLayout.setLayoutParams(new FrameLayout.LayoutParams(iDpToPx3 + iDpToPx2 + i8, Math.max(iDpToPx3, iDpToPx2) + i8, 8388691));
209:             addView(this.videoWidgetLinearLayout);
210:         }
211:         if (((Boolean) c3303k.m9512a(C3393x4.f14182e5)).booleanValue()) {
212:             FrameLayout frameLayout = new FrameLayout(getContext());
213:             this.replayIconContainer = frameLayout;
214:             frameLayout.setBackgroundColor(-16777216);
215:             this.replayIconContainer.setLayoutParams(new FrameLayout.LayoutParams(-1, -1));
216:             this.replayIconContainer.setVisibility(4);
217:             this.replayIconContainer.setOnClickListener(new ViewOnClickListenerC3315f(this, c3310a));
218:             ImageView imageView2 = new ImageView(getContext());
219:             int iDpToPx5 = AppLovinSdkUtils.dpToPx(context, ((Integer) c3303k.m9512a(C3393x4.f14191f5)).intValue());
220:             imageView2.setLayoutParams(new FrameLayout.LayoutParams(iDpToPx5, iDpToPx5, 17));
221:             imageView2.setImageResource(C3443R.drawable.applovin_ic_replay_icon);
222:             imageView2.setAdjustViewBounds(true);
223:             imageView2.setMaxHeight(this.replayIconContainer.getHeight());
224:             imageView2.setMaxWidth(this.replayIconContainer.getWidth());
225:             this.replayIconContainer.addView(imageView2);
226:             addView(this.replayIconContainer);
227:         }
228:         AppLovinVideoView appLovinVideoView = new AppLovinVideoView(getContext());
229:         this.videoView = appLovinVideoView;
230:         appLovinVideoView.setOnPreparedListener(c3314e);
231:         appLovinVideoView.setOnCompletionListener(c3314e);
232:         appLovinVideoView.setOnErrorListener(c3314e);
233:         appLovinVideoView.setOnTouchListener(new AppLovinTouchToClickListener(c3303k, C3393x4.f14186f0, getContext(), new C3313d(this, c3310a)));
234:         addView(appLovinVideoView);
432:         }
433:     }
434: 
435:     @Override // com.applovin.impl.sdk.nativeAd.AppLovinMediaView
436:     public void destroy() {
437:         finishVideo();
438:         ImageView imageView = this.industryIconImageView;
439:         if (imageView != null) {
440:             imageView.setOnClickListener(null);
441:         }
442:         ImageView imageView2 = this.playPauseButtonImageView;
443:         if (imageView2 != null) {
444:             imageView2.setOnClickListener(null);
445:         }
446:         ImageView imageView3 = this.muteButtonImageView;
447:         if (imageView3 != null) {
448:             imageView3.setOnClickListener(null);
449:         }
450:         FrameLayout frameLayout = this.replayIconContainer;
451:         if (frameLayout != null) {
452:             frameLayout.setOnClickListener(null);
453:         }
454:         AppLovinVideoView appLovinVideoView = this.videoView;
455:         if (appLovinVideoView != null) {
456:             appLovinVideoView.pause();
457:             this.videoView.stopPlayback();
458:         }
459:         this.videoView.setOnTouchListener(null);
460:         this.viewActivity = null;
461:         MediaPlayer mediaPlayer = this.mediaPlayer;
462:         if (mediaPlayer != null) {
463:             mediaPlayer.release();
464:         }
465:         this.vastAd.getAdEventTracker().m7241f();
466:         this.countdownManager.m6693a();
467:         this.countdownHandler.removeCallbacksAndMessages(null);
468:         if (this.isVideoStream) {
469:             AppLovinCommunicator.getInstance(getContext()).unsubscribe(this, "video_caching_failed");
```

## work/decompiled/sources/com/applovin/mediation/nativeAds/MaxNativeAdView.java

Símbolos: setOnClickListener

```java
393:         }
394:         if (isHardwareAccelerated()) {
395:             return;
396:         }
397:         C3325o.m9897j("MaxNativeAdView", "Attached to non-hardware accelerated window: some native ad views require hardware accelerated Activities to render properly.");
398:     }
399: 
400:     public void recycle() {
401:         setOnClickListener(null);
402:         C3161b c3161b = this.f14598m;
403:         if (c3161b != null) {
404:             c3161b.m8044a();
405:             this.f14598m = null;
406:         }
407:         View view = this.f14586a;
408:         if (view == null || view.getParent() == this) {
409:             return;
410:         }
411:         ViewGroup viewGroup = (ViewGroup) this.f14586a.getParent();
412:         if (viewGroup != null) {
413:             viewGroup.removeAllViews();
414:             removeView(viewGroup);
415:         }
416:         addView(this.f14586a);
417:     }
418: 
422:             this.f14598m = new C3161b(c3026d3, this, aVar, c3303k);
423:         }
424:         MaxNativeAd nativeAd = c3026d3.getNativeAd();
425:         if (c3026d3.m6960w0() && nativeAd.isContainerClickable()) {
426:             c3303k.m9493O();
427:             if (C3325o.m9888a()) {
428:                 c3303k.m9493O().m9899a("MaxNativeAdView", "Enabling container click");
429:             }
430:             setOnClickListener(new ViewOnClickListenerC2347c(nativeAd, 1));
431:         }
432:         c3303k.m9493O();
433:         if (C3325o.m9888a()) {
434:             c3303k.m9493O().m9899a("MaxNativeAdView", "Rendering custom ad view");
435:         }
436:         m10691a(nativeAd);
437:     }
438: 
439:     @Deprecated
440:     public MaxNativeAdView(MaxNativeAd maxNativeAd, String str, Activity activity) {
441:         this(maxNativeAd, str, activity.getApplicationContext());
442:     }
443: 
444:     public MaxNativeAdView(MaxNativeAd maxNativeAd, String str, Context context) {
445:         this(maxNativeAd, new MaxNativeAdViewBinder.Builder(-1).setTemplateType(str).setTitleTextViewId(C3443R.id.applovin_native_title_text_view).setAdvertiserTextViewId(C3443R.id.applovin_native_advertiser_text_view).setBodyTextViewId(C3443R.id.applovin_native_body_text_view).setCallToActionButtonId(C3443R.id.applovin_native_cta_button).setIconImageViewId(C3443R.id.applovin_native_icon_image_view).setIconContentViewId(C3443R.id.applovin_native_icon_view).setOptionsContentViewGroupId(C3443R.id.applovin_native_options_view).setOptionsContentFrameLayoutId(C3443R.id.applovin_native_options_view).setStarRatingContentViewGroupId(C3443R.id.applovin_native_star_rating_view).setMediaContentViewGroupId(C3443R.id.applovin_native_media_content_view).setMediaContentFrameLayoutId(C3443R.id.applovin_native_media_content_view).build(), context);
446:     }
447: 
```

## work/decompiled/sources/com/atlasv/android/basead3/p078ui/family/CustomFamilyAdActivity.java

Símbolos: setOnClickListener

```java
465:                     m10762k().setTextColor(iM10758r2);
466:                     TextView textViewM10762k = m10762k();
467:                     C18295f c18295f4 = this.f14725g;
468:                     if (c18295f4 == null) {
469:                         AbstractC18360m.m50128j("creative");
470:                         throw null;
471:                     }
472:                     textViewM10762k.setText(c18295f4.f67001e);
473:                     m10762k().setOnClickListener(new ViewOnClickListenerC26734a(this, 0));
474:                     C18295f c18295f5 = this.f14725g;
475:                     if (c18295f5 == null) {
476:                         AbstractC18360m.m50128j("creative");
477:                         throw null;
478:                     }
479:                     int i14 = 2;
480:                     if (c18295f5.f66999c != EnumC18293d.f66994H5) {
481:                         m10763l().setOnClickListener(new ViewOnClickListenerC26734a(this, 2));
482:                     }
483:                     ((ImageView) this.f14720L.getValue()).setOnClickListener(new ViewOnClickListenerC26734a(this, 3));
484:                     getOnBackPressedDispatcher().m42748a(this, new C0200c(this, 10));
485:                     this.f14729k = true;
486:                     AbstractC25223h abstractC25223h = C14798b.f55730d;
487:                     if (abstractC25223h != null && (copyOnWriteArraySet = abstractC25223h.f88371k) != null) {
488:                         copyOnWriteArraySet.add(EnumC17792h.Family);
489:                     }
490:                     AbstractC25223h abstractC25223h2 = C14798b.f55730d;
491:                     C24592a c24592aM58602e = abstractC25223h2 != null ? abstractC25223h2.m58602e() : null;
492:                     if (c24592aM58602e != null) {
493:                         c24592aM58602e.mo51754d(m10757n(), EnumC17792h.Family, m10761j(), "", m10764m(), m10760i());
494:                     }
495:                     C18295f c18295f6 = this.f14725g;
496:                     if (c18295f6 == null) {
497:                         AbstractC18360m.m50128j("creative");
498:                         throw null;
499:                     }
500:                     if (c18295f6.f67006j > 0) {
846:         if (string.length() != 0 && (interfaceC23455j1 = (InterfaceC23455j1) C18303n.f67040d.remove("vid:".concat(string))) != null) {
847:             interfaceC23455j1.cancel(null);
848:         }
849:         View viewInflate = getLayoutInflater().inflate(R.layout.view_family_ad_player, (ViewGroup) m10763l(), false);
850:         viewInflate.getClass();
851:         PlayerView playerView = (PlayerView) viewInflate;
852:         playerView.setAlpha(0.0f);
853:         this.f14743y = playerView;
854:         playerView.setOnClickListener(new ViewOnClickListenerC26734a(this, 1));
855:         m10763l().addView(playerView);
856:         C15247i.m45259a(AppKeyManager.NATIVE_EXPRESS_HEIGHT, 0, "bufferForPlaybackMs", "0");
857:         C15247i.m45259a(500, 0, "bufferForPlaybackAfterRebufferMs", "0");
858:         C15247i.m45259a(1000, AppKeyManager.NATIVE_EXPRESS_HEIGHT, "minBufferMs", "bufferForPlaybackMs");
859:         C15247i.m45259a(1000, 500, "minBufferMs", "bufferForPlaybackAfterRebufferMs");
860:         C15247i.m45259a(8000, 1000, "maxBufferMs", "minBufferMs");
861:         C15247i c15247i = new C15247i(new C25004c(), 1000, 8000, AppKeyManager.NATIVE_EXPRESS_HEIGHT, 500, true);
862:         C24916d c24916d = new C24916d(3);
863:         C15262n c15262n = new C15262n(this);
864:         AbstractC0227b.m621l(!c15262n.f57389x);
865:         c15262n.f57376k = c24916d;
866:         c15262n.f57377l = true;
867:         AbstractC0227b.m621l(!c15262n.f57389x);
868:         c15262n.f57371f = new C15259m(c15247i, 1);
869:         C13228t c13228tM50025c = c18303n.m50025c(this);
870:         C13210b c13210b = new C13210b();
871:         c13210b.f51361a = c13228tM50025c;
```

## work/decompiled/sources/com/atlasv/android/mediasaver/ParserItem.java

Símbolos: downloadUrl

```java
6: import kotlin.jvm.internal.AbstractC18354g;
7: import kotlin.jvm.internal.AbstractC18360m;
8: import p006a4.AbstractC0186e;
9: import p1053y.AbstractC25323h0;
10: import p517dg.AbstractC12797g;
11: import p942u3.AbstractC23310a;
12: 
13: /* compiled from: r8-map-id-861751c5f80e8ec6d9dbb734131bd5b0e4376fce1934f3571fef7c4ec00f9b61 */
14: @Metadata(m50085d1 = {"\u0000(\n\u0002\u0018\u0002\n\u0002\u0010\u0000\n\u0000\n\u0002\u0010\u000e\n\u0000\n\u0002\u0010\b\n\u0002\b\u0004\n\u0002\u0010\u000b\n\u0002\b\u0002\n\u0002\u0018\u0002\n\u0002\b/\b\u0087\b\u0018\u00002\u00020\u0001Bc\u0012\u0006\u0010\u0002\u001a\u00020\u0003\u0012\b\b\u0002\u0010\u0004\u001a\u00020\u0005\u0012\b\b\u0002\u0010\u0006\u001a\u00020\u0005\u0012\b\b\u0002\u0010\u0007\u001a\u00020\u0005\u0012\u0006\u0010\b\u001a\u00020\u0003\u0012\b\b\u0002\u0010\t\u001a\u00020\n\u0012\n\b\u0002\u0010\u000b\u001a\u0004\u0018\u00010\u0003\u0012\n\b\u0002\u0010\f\u001a\u0004\u0018\u00010\r\u0012\n\b\u0002\u0010\u000e\u001a\u0004\u0018\u00010\n¢\u0006\u0004\b\u000f\u0010\u0010J\t\u0010-\u001a\u00020\u0003HÆ\u0003J\t\u0010.\u001a\u00020\u0005HÆ\u0003J\t\u0010/\u001a\u00020\u0005HÆ\u0003J\t\u00100\u001a\u00020\u0005HÆ\u0003J\t\u00101\u001a\u00020\u0003HÆ\u0003J\t\u00102\u001a\u00020\nHÆ\u0003J\u000b\u00103\u001a\u0004\u0018\u00010\u0003HÆ\u0003J\u000b\u00104\u001a\u0004\u0018\u00010\rHÆ\u0003J\u0010\u00105\u001a\u0004\u0018\u00010\nHÆ\u0003¢\u0006\u0002\u0010)Jn\u00106\u001a\u00020\u00002\b\b\u0002\u0010\u0002\u001a\u00020\u00032\b\b\u0002\u0010\u0004\u001a\u00020\u00052\b\b\u0002\u0010\u0006\u001a\u00020\u00052\b\b\u0002\u0010\u0007\u001a\u00020\u00052\b\b\u0002\u0010\b\u001a\u00020\u00032\b\b\u0002\u0010\t\u001a\u00020\n2\n\b\u0002\u0010\u000b\u001a\u0004\u0018\u00010\u00032\n\b\u0002\u0010\f\u001a\u0004\u0018\u00010\r2\n\b\u0002\u0010\u000e\u001a\u0004\u0018\u00010\nHÆ\u0001¢\u0006\u0002\u00107J\u0013\u00108\u001a\u00020\n2\b\u00109\u001a\u0004\u0018\u00010\u0001HÖ\u0003J\t\u0010:\u001a\u00020\u0005HÖ\u0001J\t\u0010;\u001a\u00020\u0003HÖ\u0001R\u001a\u0010\u0002\u001a\u00020\u0003X\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b\u0011\u0010\u0012\"\u0004\b\u0013\u0010\u0014R\u001a\u0010\u0004\u001a\u00020\u0005X\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b\u0015\u0010\u0016\"\u0004\b\u0017\u0010\u0018R\u001a\u0010\u0006\u001a\u00020\u0005X\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b\u0019\u0010\u0016\"\u0004\b\u001a\u0010\u0018R\u001a\u0010\u0007\u001a\u00020\u0005X\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b\u001b\u0010\u0016\"\u0004\b\u001c\u0010\u0018R\u001a\u0010\b\u001a\u00020\u0003X\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b\u001d\u0010\u0012\"\u0004\b\u001e\u0010\u0014R\u001a\u0010\t\u001a\u00020\nX\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b\t\u0010\u001f\"\u0004\b \u0010!R\u001c\u0010\u000b\u001a\u0004\u0018\u00010\u0003X\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b\"\u0010\u0012\"\u0004\b#\u0010\u0014R\u001c\u0010\f\u001a\u0004\u0018\u00010\rX\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b$\u0010%\"\u0004\b&\u0010'R\u001e\u0010\u000e\u001a\u0004\u0018\u00010\nX\u0086\u000e¢\u0006\u0010\n\u0002\u0010,\u001a\u0004\b(\u0010)\"\u0004\b*\u0010+¨\u0006<"}, m50086d2 = {"Lcom/atlasv/android/mediasaver/ParserItem;", "", "name", "", "weight", "", "timeout", "priority", "supportType", "isPrimary", "", "uri", C9728nv.vw.f38095wn, "Lcom/atlasv/android/ump/js_runner/js/JsCode;", "supportProxyDownloadUrl", "<init>", "(Ljava/lang/String;IIILjava/lang/String;ZLjava/lang/String;Lcom/atlasv/android/ump/js_runner/js/JsCode;Ljava/lang/Boolean;)V", "getName", "()Ljava/lang/String;", "setName", "(Ljava/lang/String;)V", "getWeight", "()I", "setWeight", "(I)V", "getTimeout", "setTimeout", "getPriority", "setPriority", "getSupportType", "setSupportType", "()Z", "setPrimary", "(Z)V", "getUri", "setUri", "getCode", "()Lcom/atlasv/android/ump/js_runner/js/JsCode;", "setCode", "(Lcom/atlasv/android/ump/js_runner/js/JsCode;)V", "getSupportProxyDownloadUrl", "()Ljava/lang/Boolean;", "setSupportProxyDownloadUrl", "(Ljava/lang/Boolean;)V", "Ljava/lang/Boolean;", "component1", "component2", "component3", "component4", "component5", "component6", "component7", "component8", "component9", "copy", "(Ljava/lang/String;IIILjava/lang/String;ZLjava/lang/String;Lcom/atlasv/android/ump/js_runner/js/JsCode;Ljava/lang/Boolean;)Lcom/atlasv/android/mediasaver/ParserItem;", "equals", "other", "hashCode", "toString", "mediasaver_release"}, m50087k = 1, m50088mv = {2, 1, 0}, m50090xi = 48)
15: /* loaded from: classes3.dex */
16: public final /* data */ class ParserItem {
17:     private JsCode code;
18:     private boolean isPrimary;
19:     private String name;
20:     private int priority;
21:     private Boolean supportProxyDownloadUrl;
22:     private String supportType;
23:     private int timeout;
24:     private String uri;
25:     private int weight;
26: 
27:     public /* synthetic */ ParserItem(String str, int i8, int i11, int i12, String str2, boolean z4, String str3, JsCode jsCode, Boolean bool, int i13, AbstractC18354g abstractC18354g) {
28:         this(str, (i13 & 2) != 0 ? 1 : i8, (i13 & 4) != 0 ? 10 : i11, (i13 & 8) != 0 ? 1 : i12, str2, (i13 & 32) != 0 ? false : z4, (i13 & 64) != 0 ? null : str3, (i13 & 128) != 0 ? null : jsCode, (i13 & 256) != 0 ? null : bool);
29:     }
30: 
31:     public static /* synthetic */ ParserItem copy$default(ParserItem parserItem, String str, int i8, int i11, int i12, String str2, boolean z4, String str3, JsCode jsCode, Boolean bool, int i13, Object obj) {
32:         if ((i13 & 1) != 0) {
33:             str = parserItem.name;
34:         }
35:         if ((i13 & 2) != 0) {
36:             i8 = parserItem.weight;
37:         }
38:         if ((i13 & 4) != 0) {
49:         }
50:         if ((i13 & 64) != 0) {
51:             str3 = parserItem.uri;
52:         }
53:         if ((i13 & 128) != 0) {
54:             jsCode = parserItem.code;
55:         }
56:         if ((i13 & 256) != 0) {
57:             bool = parserItem.supportProxyDownloadUrl;
58:         }
59:         JsCode jsCode2 = jsCode;
60:         Boolean bool2 = bool;
61:         boolean z11 = z4;
62:         String str4 = str3;
63:         String str5 = str2;
64:         int i14 = i11;
65:         return parserItem.copy(str, i8, i14, i12, str5, z11, str4, jsCode2, bool2);
66:     }
67: 
68:     /* renamed from: component1, reason: from getter */
69:     public final String getName() {
70:         return this.name;
71:     }
72: 
73:     /* renamed from: component2, reason: from getter */
74:     public final int getWeight() {
101:     }
102: 
103:     /* renamed from: component8, reason: from getter */
104:     public final JsCode getCode() {
105:         return this.code;
106:     }
107: 
108:     /* renamed from: component9, reason: from getter */
109:     public final Boolean getSupportProxyDownloadUrl() {
110:         return this.supportProxyDownloadUrl;
111:     }
112: 
113:     public final ParserItem copy(String name, int weight, int timeout, int priority, String supportType, boolean isPrimary, String uri, JsCode code, Boolean supportProxyDownloadUrl) {
114:         name.getClass();
115:         supportType.getClass();
116:         return new ParserItem(name, weight, timeout, priority, supportType, isPrimary, uri, code, supportProxyDownloadUrl);
117:     }
118: 
119:     public boolean equals(Object other) {
120:         if (this == other) {
121:             return true;
122:         }
123:         if (!(other instanceof ParserItem)) {
124:             return false;
125:         }
126:         ParserItem parserItem = (ParserItem) other;
127:         return AbstractC18360m.m50122d(this.name, parserItem.name) && this.weight == parserItem.weight && this.timeout == parserItem.timeout && this.priority == parserItem.priority && AbstractC18360m.m50122d(this.supportType, parserItem.supportType) && this.isPrimary == parserItem.isPrimary && AbstractC18360m.m50122d(this.uri, parserItem.uri) && AbstractC18360m.m50122d(this.code, parserItem.code) && AbstractC18360m.m50122d(this.supportProxyDownloadUrl, parserItem.supportProxyDownloadUrl);
128:     }
129: 
130:     public final JsCode getCode() {
131:         return this.code;
132:     }
133: 
134:     public final String getName() {
135:         return this.name;
136:     }
137: 
138:     public final int getPriority() {
139:         return this.priority;
140:     }
141: 
142:     public final Boolean getSupportProxyDownloadUrl() {
143:         return this.supportProxyDownloadUrl;
144:     }
145: 
146:     public final String getSupportType() {
147:         return this.supportType;
148:     }
149: 
150:     public final int getTimeout() {
151:         return this.timeout;
152:     }
153: 
154:     public final String getUri() {
155:         return this.uri;
156:     }
157: 
158:     public final int getWeight() {
159:         return this.weight;
160:     }
161: 
162:     public int hashCode() {
163:         int iM58751b = AbstractC25323h0.m58751b(AbstractC23310a.m56022b(AbstractC23310a.m56021a(this.priority, AbstractC23310a.m56021a(this.timeout, AbstractC23310a.m56021a(this.weight, this.name.hashCode() * 31, 31), 31), 31), 31, this.supportType), 31, this.isPrimary);
164:         String str = this.uri;
165:         int iHashCode = (iM58751b + (str == null ? 0 : str.hashCode())) * 31;
166:         JsCode jsCode = this.code;
167:         int iHashCode2 = (iHashCode + (jsCode == null ? 0 : jsCode.hashCode())) * 31;
168:         Boolean bool = this.supportProxyDownloadUrl;
169:         return iHashCode2 + (bool != null ? bool.hashCode() : 0);
170:     }
171: 
172:     public final boolean isPrimary() {
173:         return this.isPrimary;
174:     }
175: 
176:     public final void setCode(JsCode jsCode) {
177:         this.code = jsCode;
178:     }
179: 
180:     public final void setName(String str) {
181:         str.getClass();
182:         this.name = str;
183:     }
184: 
185:     public final void setPrimary(boolean z4) {
186:         this.isPrimary = z4;
187:     }
188: 
189:     public final void setPriority(int i8) {
190:         this.priority = i8;
191:     }
192: 
193:     public final void setSupportProxyDownloadUrl(Boolean bool) {
194:         this.supportProxyDownloadUrl = bool;
195:     }
196: 
197:     public final void setSupportType(String str) {
198:         str.getClass();
199:         this.supportType = str;
200:     }
201: 
202:     public final void setTimeout(int i8) {
203:         this.timeout = i8;
204:     }
205: 
206:     public final void setUri(String str) {
207:         this.uri = str;
208:     }
209: 
210:     public final void setWeight(int i8) {
211:         this.weight = i8;
215:         String str = this.name;
216:         int i8 = this.weight;
217:         int i11 = this.timeout;
218:         int i12 = this.priority;
219:         String str2 = this.supportType;
220:         boolean z4 = this.isPrimary;
221:         String str3 = this.uri;
222:         JsCode jsCode = this.code;
223:         Boolean bool = this.supportProxyDownloadUrl;
224:         StringBuilder sbM498r = AbstractC0186e.m498r(i8, "ParserItem(name=", str, ", weight=", ", timeout=");
225:         AbstractC12797g.m41886p(i11, i12, ", priority=", ", supportType=", sbM498r);
226:         sbM498r.append(str2);
227:         sbM498r.append(", isPrimary=");
228:         sbM498r.append(z4);
229:         sbM498r.append(", uri=");
230:         sbM498r.append(str3);
231:         sbM498r.append(", code=");
232:         sbM498r.append(jsCode);
233:         sbM498r.append(", supportProxyDownloadUrl=");
234:         sbM498r.append(bool);
235:         sbM498r.append(")");
236:         return sbM498r.toString();
237:     }
238: 
239:     public ParserItem(String str, int i8, int i11, int i12, String str2, boolean z4, String str3, JsCode jsCode, Boolean bool) {
240:         str.getClass();
241:         str2.getClass();
242:         this.name = str;
243:         this.weight = i8;
244:         this.timeout = i11;
245:         this.priority = i12;
246:         this.supportType = str2;
247:         this.isPrimary = z4;
248:         this.uri = str3;
249:         this.code = jsCode;
250:         this.supportProxyDownloadUrl = bool;
251:     }
252: }
```

## work/decompiled/sources/com/atlasv/android/ump/p082fb/data/MediaData.java

Símbolos: downloadUrl

```java
5: import kotlin.jvm.internal.AbstractC18354g;
6: import kotlin.jvm.internal.AbstractC18360m;
7: import p517dg.AbstractC12797g;
8: import p635i7.AbstractC15284v;
9: import p879r1.AbstractC22014a;
10: import p942u3.AbstractC23310a;
11: 
12: /* compiled from: r8-map-id-861751c5f80e8ec6d9dbb734131bd5b0e4376fce1934f3571fef7c4ec00f9b61 */
13: @Metadata(m50085d1 = {"\u00002\n\u0002\u0018\u0002\n\u0002\u0010\u000f\n\u0000\n\u0002\u0018\u0002\n\u0000\n\u0002\u0010\b\n\u0000\n\u0002\u0010\u000e\n\u0002\b\u0006\n\u0002\u0010\t\n\u0002\b$\n\u0002\u0010\u000b\n\u0002\u0010\u0000\n\u0002\b\u000f\b\u0086\b\u0018\u0000 B2\b\u0012\u0004\u0012\u00020\u00000\u0001:\u0001BBy\u0012\u0006\u0010\u0002\u001a\u00020\u0003\u0012\b\b\u0002\u0010\u0004\u001a\u00020\u0005\u0012\b\b\u0002\u0010\u0006\u001a\u00020\u0007\u0012\b\b\u0002\u0010\b\u001a\u00020\u0005\u0012\b\b\u0002\u0010\t\u001a\u00020\u0005\u0012\b\b\u0002\u0010\n\u001a\u00020\u0005\u0012\n\b\u0002\u0010\u000b\u001a\u0004\u0018\u00010\u0007\u0012\n\b\u0002\u0010\f\u001a\u0004\u0018\u00010\u0007\u0012\b\b\u0002\u0010\r\u001a\u00020\u000e\u0012\b\b\u0002\u0010\u000f\u001a\u00020\u000e\u0012\n\b\u0002\u0010\u0010\u001a\u0004\u0018\u00010\u0007¢\u0006\u0004\b\u0011\u0010\u0012J\u0011\u0010/\u001a\u00020\u00052\u0006\u00100\u001a\u00020\u0000H\u0096\u0002J\b\u00101\u001a\u00020\u0007H\u0016J\u0013\u00102\u001a\u0002032\b\u00100\u001a\u0004\u0018\u000104H\u0096\u0002J\b\u00105\u001a\u00020\u0005H\u0016J\t\u00106\u001a\u00020\u0003HÆ\u0003J\t\u00107\u001a\u00020\u0005HÆ\u0003J\t\u00108\u001a\u00020\u0007HÆ\u0003J\t\u00109\u001a\u00020\u0005HÆ\u0003J\t\u0010:\u001a\u00020\u0005HÆ\u0003J\t\u0010;\u001a\u00020\u0005HÆ\u0003J\u000b\u0010<\u001a\u0004\u0018\u00010\u0007HÆ\u0003J\u000b\u0010=\u001a\u0004\u0018\u00010\u0007HÆ\u0003J\t\u0010>\u001a\u00020\u000eHÆ\u0003J\t\u0010?\u001a\u00020\u000eHÆ\u0003J\u000b\u0010@\u001a\u0004\u0018\u00010\u0007HÆ\u0003J}\u0010A\u001a\u00020\u00002\b\b\u0002\u0010\u0002\u001a\u00020\u00032\b\b\u0002\u0010\u0004\u001a\u00020\u00052\b\b\u0002\u0010\u0006\u001a\u00020\u00072\b\b\u0002\u0010\b\u001a\u00020\u00052\b\b\u0002\u0010\t\u001a\u00020\u00052\b\b\u0002\u0010\n\u001a\u00020\u00052\n\b\u0002\u0010\u000b\u001a\u0004\u0018\u00010\u00072\n\b\u0002\u0010\f\u001a\u0004\u0018\u00010\u00072\b\b\u0002\u0010\r\u001a\u00020\u000e2\b\b\u0002\u0010\u000f\u001a\u00020\u000e2\n\b\u0002\u0010\u0010\u001a\u0004\u0018\u00010\u0007HÆ\u0001R\u0011\u0010\u0002\u001a\u00020\u0003¢\u0006\b\n\u0000\u001a\u0004\b\u0013\u0010\u0014R\u001a\u0010\u0004\u001a\u00020\u0005X\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b\u0015\u0010\u0016\"\u0004\b\u0017\u0010\u0018R\u001a\u0010\u0006\u001a\u00020\u0007X\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b\u0019\u0010\u001a\"\u0004\b\u001b\u0010\u001cR\u001a\u0010\b\u001a\u00020\u0005X\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b\u001d\u0010\u0016\"\u0004\b\u001e\u0010\u0018R\u001a\u0010\t\u001a\u00020\u0005X\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b\u001f\u0010\u0016\"\u0004\b \u0010\u0018R\u001a\u0010\n\u001a\u00020\u0005X\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b!\u0010\u0016\"\u0004\b\"\u0010\u0018R\u001c\u0010\u000b\u001a\u0004\u0018\u00010\u0007X\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b#\u0010\u001a\"\u0004\b$\u0010\u001cR\u001c\u0010\f\u001a\u0004\u0018\u00010\u0007X\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b%\u0010\u001a\"\u0004\b&\u0010\u001cR\u001a\u0010\r\u001a\u00020\u000eX\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b'\u0010(\"\u0004\b)\u0010*R\u001a\u0010\u000f\u001a\u00020\u000eX\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b+\u0010(\"\u0004\b,\u0010*R\u001c\u0010\u0010\u001a\u0004\u0018\u00010\u0007X\u0086\u000e¢\u0006\u000e\n\u0000\u001a\u0004\b-\u0010\u001a\"\u0004\b.\u0010\u001c¨\u0006C"}, m50086d2 = {"Lcom/atlasv/android/ump/fb/data/MediaData;", "", "type", "Lcom/atlasv/android/ump/fb/data/MediaType;", "qualityLevel", "", "qualityLabel", "", "qualityValue", DataKeys.AD_WIDTH_SIZE, DataKeys.AD_HEIGHT_SIZE, "downloadUrl", "audioUrl", "size", "", "duration", "codec", "<init>", "(Lcom/atlasv/android/ump/fb/data/MediaType;ILjava/lang/String;IIILjava/lang/String;Ljava/lang/String;JJLjava/lang/String;)V", "getType", "()Lcom/atlasv/android/ump/fb/data/MediaType;", "getQualityLevel", "()I", "setQualityLevel", "(I)V", "getQualityLabel", "()Ljava/lang/String;", "setQualityLabel", "(Ljava/lang/String;)V", "getQualityValue", "setQualityValue", "getWidth", "setWidth", "getHeight", "setHeight", "getDownloadUrl", "setDownloadUrl", "getAudioUrl", "setAudioUrl", "getSize", "()J", "setSize", "(J)V", "getDuration", "setDuration", "getCodec", "setCodec", "compareTo", "other", "toString", "equals", "", "", "hashCode", "component1", "component2", "component3", "component4", "component5", "component6", "component7", "component8", "component9", "component10", "component11", "copy", "Companion", "fb_release"}, m50087k = 1, m50088mv = {2, 1, 0}, m50090xi = 48)
14: /* loaded from: classes3.dex */
15: public final /* data */ class MediaData implements Comparable<MediaData> {
16:     public static final String AUDIO_LABEL = "Audio";
17:     public static final int AUDIO_RESOLUTION = 0;
18:     public static final int HD_1080_RESOLUTION = 3;
19:     public static final int HD_2K_RESOLUTION = 4;
20:     public static final String HD_LABEL = "720P";
21:     public static final int HD_RESOLUTION = 2;
22:     public static final String SD_LABEL = "360P";
23:     public static final int SD_RESOLUTION = 1;
24:     private String audioUrl;
25:     private String codec;
26:     private String downloadUrl;
27:     private long duration;
28:     private int height;
29:     private String qualityLabel;
30:     private int qualityLevel;
31:     private int qualityValue;
32:     private long size;
33:     private final MediaType type;
34:     private int width;
35: 
36:     public /* synthetic */ MediaData(MediaType mediaType, int i8, String str, int i11, int i12, int i13, String str2, String str3, long j3, long j11, String str4, int i14, AbstractC18354g abstractC18354g) {
37:         this(mediaType, (i14 & 2) != 0 ? -1 : i8, (i14 & 4) != 0 ? "" : str, (i14 & 8) == 0 ? i11 : -1, (i14 & 16) != 0 ? 0 : i12, (i14 & 32) == 0 ? i13 : 0, (i14 & 64) != 0 ? null : str2, (i14 & 128) == 0 ? str3 : null, (i14 & 256) != 0 ? 0L : j3, (i14 & 512) == 0 ? j11 : 0L, (i14 & 1024) != 0 ? "" : str4);
38:     }
39: 
40:     public static /* synthetic */ MediaData copy$default(MediaData mediaData, MediaType mediaType, int i8, String str, int i11, int i12, int i13, String str2, String str3, long j3, long j11, String str4, int i14, Object obj) {
41:         if ((i14 & 1) != 0) {
42:             mediaType = mediaData.type;
43:         }
44:         return mediaData.copy(mediaType, (i14 & 2) != 0 ? mediaData.qualityLevel : i8, (i14 & 4) != 0 ? mediaData.qualityLabel : str, (i14 & 8) != 0 ? mediaData.qualityValue : i11, (i14 & 16) != 0 ? mediaData.width : i12, (i14 & 32) != 0 ? mediaData.height : i13, (i14 & 64) != 0 ? mediaData.downloadUrl : str2, (i14 & 128) != 0 ? mediaData.audioUrl : str3, (i14 & 256) != 0 ? mediaData.size : j3, (i14 & 512) != 0 ? mediaData.duration : j11, (i14 & 1024) != 0 ? mediaData.codec : str4);
45:     }
46: 
47:     @Override // java.lang.Comparable
48:     public int compareTo(MediaData other) {
49:         other.getClass();
50:         return other.qualityValue - this.qualityValue;
51:     }
52: 
53:     /* renamed from: component1, reason: from getter */
54:     public final MediaType getType() {
55:         return this.type;
56:     }
57: 
58:     /* renamed from: component10, reason: from getter */
59:     public final long getDuration() {
60:         return this.duration;
61:     }
86:     }
87: 
88:     /* renamed from: component6, reason: from getter */
89:     public final int getHeight() {
90:         return this.height;
91:     }
92: 
93:     /* renamed from: component7, reason: from getter */
94:     public final String getDownloadUrl() {
95:         return this.downloadUrl;
96:     }
97: 
98:     /* renamed from: component8, reason: from getter */
99:     public final String getAudioUrl() {
100:         return this.audioUrl;
101:     }
102: 
103:     /* renamed from: component9, reason: from getter */
104:     public final long getSize() {
105:         return this.size;
106:     }
107: 
108:     public final MediaData copy(MediaType type, int qualityLevel, String qualityLabel, int qualityValue, int width, int height, String downloadUrl, String audioUrl, long size, long duration, String codec) {
109:         type.getClass();
110:         qualityLabel.getClass();
111:         return new MediaData(type, qualityLevel, qualityLabel, qualityValue, width, height, downloadUrl, audioUrl, size, duration, codec);
112:     }
113: 
114:     public boolean equals(Object other) {
115:         if (this == other) {
116:             return true;
117:         }
118:         if (!MediaData.class.equals(other != null ? other.getClass() : null)) {
119:             return false;
120:         }
121:         other.getClass();
122:         MediaData mediaData = (MediaData) other;
123:         return this.type == mediaData.type && this.qualityLevel == mediaData.qualityLevel && AbstractC18360m.m50122d(this.qualityLabel, mediaData.qualityLabel) && this.qualityValue == mediaData.qualityValue && this.width == mediaData.width && this.height == mediaData.height && AbstractC18360m.m50122d(this.downloadUrl, mediaData.downloadUrl) && AbstractC18360m.m50122d(this.audioUrl, mediaData.audioUrl) && this.size == mediaData.size && this.duration == mediaData.duration;
124:     }
125: 
126:     public final String getAudioUrl() {
127:         return this.audioUrl;
128:     }
129: 
130:     public final String getCodec() {
131:         return this.codec;
132:     }
133: 
134:     public final String getDownloadUrl() {
135:         return this.downloadUrl;
136:     }
137: 
138:     public final long getDuration() {
139:         return this.duration;
140:     }
141: 
142:     public final int getHeight() {
143:         return this.height;
144:     }
145: 
146:     public final String getQualityLabel() {
147:         return this.qualityLabel;
148:     }
149: 
150:     public final int getQualityLevel() {
151:         return this.qualityLevel;
152:     }
164:     }
165: 
166:     public final int getWidth() {
167:         return this.width;
168:     }
169: 
170:     public int hashCode() {
171:         int iM56022b = (((((AbstractC23310a.m56022b(((this.type.hashCode() * 31) + this.qualityLevel) * 31, 31, this.qualityLabel) + this.qualityValue) * 31) + this.width) * 31) + this.height) * 31;
172:         String str = this.downloadUrl;
173:         int iHashCode = (iM56022b + (str != null ? str.hashCode() : 0)) * 31;
174:         String str2 = this.audioUrl;
175:         return Long.hashCode(this.duration) + AbstractC22014a.m54564e((iHashCode + (str2 != null ? str2.hashCode() : 0)) * 31, 31, this.size);
176:     }
177: 
178:     public final void setAudioUrl(String str) {
179:         this.audioUrl = str;
180:     }
181: 
182:     public final void setCodec(String str) {
183:         this.codec = str;
184:     }
185: 
186:     public final void setDownloadUrl(String str) {
187:         this.downloadUrl = str;
188:     }
189: 
190:     public final void setDuration(long j3) {
191:         this.duration = j3;
192:     }
193: 
194:     public final void setHeight(int i8) {
195:         this.height = i8;
196:     }
197: 
198:     public final void setQualityLabel(String str) {
199:         str.getClass();
200:         this.qualityLabel = str;
201:     }
202: 
203:     public final void setQualityLevel(int i8) {
204:         this.qualityLevel = i8;
216:         this.width = i8;
217:     }
218: 
219:     public String toString() {
220:         MediaType mediaType = this.type;
221:         String str = this.codec;
222:         String str2 = this.qualityLabel;
223:         int i8 = this.qualityValue;
224:         String str3 = this.downloadUrl;
225:         long j3 = this.size;
226:         long j11 = this.duration;
227:         StringBuilder sb2 = new StringBuilder("\nMediaData(type=");
228:         sb2.append(mediaType);
229:         sb2.append(", codec = ");
230:         sb2.append(str);
231:         sb2.append(" ,qualityLabel=");
232:         AbstractC23310a.m56045y(i8, str2, ",qualityValue=", ", downloadUrl=", sb2);
233:         AbstractC12797g.m41889s(j3, str3, ", size=", sb2);
234:         return AbstractC15284v.m45422i(j11, ", duration=", ")", sb2);
235:     }
236: 
237:     public MediaData(MediaType mediaType, int i8, String str, int i11, int i12, int i13, String str2, String str3, long j3, long j11, String str4) {
238:         mediaType.getClass();
239:         str.getClass();
240:         this.type = mediaType;
241:         this.qualityLevel = i8;
242:         this.qualityLabel = str;
243:         this.qualityValue = i11;
244:         this.width = i12;
245:         this.height = i13;
246:         this.downloadUrl = str2;
247:         this.audioUrl = str3;
248:         this.size = j3;
249:         this.duration = j11;
250:         this.codec = str4;
251:     }
252: }
```

## work/decompiled/sources/com/atlasv/android/ump/tiktok/model/ParseVideo.java

Símbolos: downloadUrl

```java
9: import p1053y.AbstractC25323h0;
10: import p517dg.AbstractC12797g;
11: import p635i7.AbstractC15284v;
12: import p690jn.C17805a;
13: import p879r1.AbstractC22014a;
14: import p942u3.AbstractC23310a;
15: 
16: /* compiled from: r8-map-id-861751c5f80e8ec6d9dbb734131bd5b0e4376fce1934f3571fef7c4ec00f9b61 */
17: @Metadata(m50085d1 = {"\u0000&\n\u0002\u0018\u0002\n\u0002\u0010\u0000\n\u0002\u0010\u000e\n\u0000\n\u0002\u0010\b\n\u0002\b\u0002\n\u0002\u0010\u000b\n\u0002\b\u0002\n\u0002\u0010\t\n\u0002\b)\b\u0087\b\u0018\u0000 12\u00020\u0001:\u00012B_\u0012\u0006\u0010\u0003\u001a\u00020\u0002\u0012\u0006\u0010\u0005\u001a\u00020\u0004\u0012\u0006\u0010\u0006\u001a\u00020\u0004\u0012\b\b\u0002\u0010\b\u001a\u00020\u0007\u0012\b\b\u0002\u0010\t\u001a\u00020\u0002\u0012\b\b\u0002\u0010\u000b\u001a\u00020\n\u0012\b\b\u0002\u0010\f\u001a\u00020\u0002\u0012\n\b\u0002\u0010\r\u001a\u0004\u0018\u00010\u0002\u0012\n\b\u0002\u0010\u000e\u001a\u0004\u0018\u00010\u0002¢\u0006\u0004\b\u000f\u0010\u0010J\u0010\u0010\u0011\u001a\u00020\u0002HÆ\u0003¢\u0006\u0004\b\u0011\u0010\u0012J\u0010\u0010\u0013\u001a\u00020\u0004HÆ\u0003¢\u0006\u0004\b\u0013\u0010\u0014J\u0010\u0010\u0015\u001a\u00020\u0004HÆ\u0003¢\u0006\u0004\b\u0015\u0010\u0014J\u0010\u0010\u0016\u001a\u00020\u0007HÆ\u0003¢\u0006\u0004\b\u0016\u0010\u0017J\u0010\u0010\u0018\u001a\u00020\u0002HÆ\u0003¢\u0006\u0004\b\u0018\u0010\u0012J\u0010\u0010\u0019\u001a\u00020\nHÆ\u0003¢\u0006\u0004\b\u0019\u0010\u001aJ\u0010\u0010\u001b\u001a\u00020\u0002HÆ\u0003¢\u0006\u0004\b\u001b\u0010\u0012J\u0012\u0010\u001c\u001a\u0004\u0018\u00010\u0002HÆ\u0003¢\u0006\u0004\b\u001c\u0010\u0012J\u0012\u0010\u001d\u001a\u0004\u0018\u00010\u0002HÆ\u0003¢\u0006\u0004\b\u001d\u0010\u0012Jn\u0010\u001e\u001a\u00020\u00002\b\b\u0002\u0010\u0003\u001a\u00020\u00022\b\b\u0002\u0010\u0005\u001a\u00020\u00042\b\b\u0002\u0010\u0006\u001a\u00020\u00042\b\b\u0002\u0010\b\u001a\u00020\u00072\b\b\u0002\u0010\t\u001a\u00020\u00022\b\b\u0002\u0010\u000b\u001a\u00020\n2\b\b\u0002\u0010\f\u001a\u00020\u00022\n\b\u0002\u0010\r\u001a\u0004\u0018\u00010\u00022\n\b\u0002\u0010\u000e\u001a\u0004\u0018\u00010\u0002HÆ\u0001¢\u0006\u0004\b\u001e\u0010\u001fJ\u0010\u0010 \u001a\u00020\u0002HÖ\u0001¢\u0006\u0004\b \u0010\u0012J\u0010\u0010!\u001a\u00020\u0004HÖ\u0001¢\u0006\u0004\b!\u0010\u0014J\u001a\u0010#\u001a\u00020\u00072\b\u0010\"\u001a\u0004\u0018\u00010\u0001HÖ\u0003¢\u0006\u0004\b#\u0010$R\u0017\u0010\u0003\u001a\u00020\u00028\u0006¢\u0006\f\n\u0004\b\u0003\u0010%\u001a\u0004\b&\u0010\u0012R\u0017\u0010\u0005\u001a\u00020\u00048\u0006¢\u0006\f\n\u0004\b\u0005\u0010'\u001a\u0004\b(\u0010\u0014R\u0017\u0010\u0006\u001a\u00020\u00048\u0006¢\u0006\f\n\u0004\b\u0006\u0010'\u001a\u0004\b)\u0010\u0014R\u0017\u0010\b\u001a\u00020\u00078\u0006¢\u0006\f\n\u0004\b\b\u0010*\u001a\u0004\b\b\u0010\u0017R\u0017\u0010\t\u001a\u00020\u00028\u0006¢\u0006\f\n\u0004\b\t\u0010%\u001a\u0004\b+\u0010\u0012R\u0017\u0010\u000b\u001a\u00020\n8\u0006¢\u0006\f\n\u0004\b\u000b\u0010,\u001a\u0004\b-\u0010\u001aR\u0017\u0010\f\u001a\u00020\u00028\u0006¢\u0006\f\n\u0004\b\f\u0010%\u001a\u0004\b.\u0010\u0012R\u0019\u0010\r\u001a\u0004\u0018\u00010\u00028\u0006¢\u0006\f\n\u0004\b\r\u0010%\u001a\u0004\b/\u0010\u0012R\u0019\u0010\u000e\u001a\u0004\u0018\u00010\u00028\u0006¢\u0006\f\n\u0004\b\u000e\u0010%\u001a\u0004\b0\u0010\u0012¨\u00063"}, m50086d2 = {"Lcom/atlasv/android/ump/tiktok/model/ParseVideo;", "", "", "downloadUrl", "", DataKeys.AD_WIDTH_SIZE, DataKeys.AD_HEIGHT_SIZE, "", "isFHD", "videoDefinition", "", MRAIDPresenter.VIDEO_LENGTH, "codecType", "backupDownloadUrl", "audioUrl", "<init>", "(Ljava/lang/String;IIZLjava/lang/String;JLjava/lang/String;Ljava/lang/String;Ljava/lang/String;)V", "component1", "()Ljava/lang/String;", "component2", "()I", "component3", "component4", "()Z", "component5", "component6", "()J", "component7", "component8", "component9", "copy", "(Ljava/lang/String;IIZLjava/lang/String;JLjava/lang/String;Ljava/lang/String;Ljava/lang/String;)Lcom/atlasv/android/ump/tiktok/model/ParseVideo;", "toString", "hashCode", "other", "equals", "(Ljava/lang/Object;)Z", "Ljava/lang/String;", "getDownloadUrl", "I", "getWidth", "getHeight", "Z", "getVideoDefinition", "J", "getVideoLength", "getCodecType", "getBackupDownloadUrl", "getAudioUrl", "Companion", "jn/a", "tiktok_release"}, m50087k = 1, m50088mv = {2, 1, 0}, m50090xi = 48)
18: /* loaded from: classes3.dex */
19: public final /* data */ class ParseVideo {
20:     public static final String CODEC_H264 = "h264";
21:     public static final String CODEC_H265 = "h265_hvc1";
22:     public static final C17805a Companion = new C17805a();
23:     private final String audioUrl;
24:     private final String backupDownloadUrl;
25:     private final String codecType;
26:     private final String downloadUrl;
27:     private final int height;
28:     private final boolean isFHD;
29:     private final String videoDefinition;
30:     private final long videoLength;
31:     private final int width;
32: 
33:     /*  JADX ERROR: NullPointerException in pass: InitCodeVariables
34:         java.lang.NullPointerException
35:         */
36:     public /* synthetic */ ParseVideo(java.lang.String r14, int r15, int r16, boolean r17, java.lang.String r18, long r19, java.lang.String r21, java.lang.String r22, java.lang.String r23, int r24, kotlin.jvm.internal.AbstractC18354g r25) {
37:         /*
38:             r13 = this;
39:             r0 = r24
40:             r1 = r0 & 8
41:             if (r1 == 0) goto L9
42:             r1 = 0
43:             r6 = r1
94:             r2.<init>(r3, r4, r5, r6, r7, r8, r10, r11, r12)
95:             return
96:         */
97:         throw new UnsupportedOperationException("Method not decompiled: com.atlasv.android.ump.tiktok.model.ParseVideo.<init>(java.lang.String, int, int, boolean, java.lang.String, long, java.lang.String, java.lang.String, java.lang.String, int, kotlin.jvm.internal.g):void");
98:     }
99: 
100:     public static /* synthetic */ ParseVideo copy$default(ParseVideo parseVideo, String str, int i8, int i11, boolean z4, String str2, long j3, String str3, String str4, String str5, int i12, Object obj) {
101:         if ((i12 & 1) != 0) {
102:             str = parseVideo.downloadUrl;
103:         }
104:         if ((i12 & 2) != 0) {
105:             i8 = parseVideo.width;
106:         }
107:         if ((i12 & 4) != 0) {
108:             i11 = parseVideo.height;
109:         }
110:         if ((i12 & 8) != 0) {
111:             z4 = parseVideo.isFHD;
112:         }
113:         if ((i12 & 16) != 0) {
114:             str2 = parseVideo.videoDefinition;
115:         }
116:         if ((i12 & 32) != 0) {
117:             j3 = parseVideo.videoLength;
118:         }
119:         if ((i12 & 64) != 0) {
120:             str3 = parseVideo.codecType;
121:         }
122:         if ((i12 & 128) != 0) {
123:             str4 = parseVideo.backupDownloadUrl;
124:         }
125:         if ((i12 & 256) != 0) {
126:             str5 = parseVideo.audioUrl;
127:         }
128:         String str6 = str5;
129:         String str7 = str3;
130:         long j11 = j3;
131:         boolean z11 = z4;
132:         String str8 = str2;
133:         int i13 = i11;
134:         return parseVideo.copy(str, i8, i13, z11, str8, j11, str7, str4, str6);
135:     }
136: 
137:     /* renamed from: component1, reason: from getter */
138:     public final String getDownloadUrl() {
139:         return this.downloadUrl;
140:     }
141: 
142:     /* renamed from: component2, reason: from getter */
143:     public final int getWidth() {
144:         return this.width;
145:     }
146: 
147:     /* renamed from: component3, reason: from getter */
148:     public final int getHeight() {
149:         return this.height;
150:     }
151: 
152:     /* renamed from: component4, reason: from getter */
153:     public final boolean getIsFHD() {
154:         return this.isFHD;
155:     }
156: 
165:     }
166: 
167:     /* renamed from: component7, reason: from getter */
168:     public final String getCodecType() {
169:         return this.codecType;
170:     }
171: 
172:     /* renamed from: component8, reason: from getter */
173:     public final String getBackupDownloadUrl() {
174:         return this.backupDownloadUrl;
175:     }
176: 
177:     /* renamed from: component9, reason: from getter */
178:     public final String getAudioUrl() {
179:         return this.audioUrl;
180:     }
181: 
182:     public final ParseVideo copy(String downloadUrl, int width, int height, boolean isFHD, String videoDefinition, long videoLength, String codecType, String backupDownloadUrl, String audioUrl) {
183:         downloadUrl.getClass();
184:         videoDefinition.getClass();
185:         codecType.getClass();
186:         return new ParseVideo(downloadUrl, width, height, isFHD, videoDefinition, videoLength, codecType, backupDownloadUrl, audioUrl);
187:     }
188: 
189:     public boolean equals(Object other) {
190:         if (this == other) {
191:             return true;
192:         }
193:         if (!(other instanceof ParseVideo)) {
194:             return false;
195:         }
196:         ParseVideo parseVideo = (ParseVideo) other;
197:         return AbstractC18360m.m50122d(this.downloadUrl, parseVideo.downloadUrl) && this.width == parseVideo.width && this.height == parseVideo.height && this.isFHD == parseVideo.isFHD && AbstractC18360m.m50122d(this.videoDefinition, parseVideo.videoDefinition) && this.videoLength == parseVideo.videoLength && AbstractC18360m.m50122d(this.codecType, parseVideo.codecType) && AbstractC18360m.m50122d(this.backupDownloadUrl, parseVideo.backupDownloadUrl) && AbstractC18360m.m50122d(this.audioUrl, parseVideo.audioUrl);
198:     }
199: 
200:     public final String getAudioUrl() {
201:         return this.audioUrl;
202:     }
203: 
204:     public final String getBackupDownloadUrl() {
205:         return this.backupDownloadUrl;
206:     }
207: 
208:     public final String getCodecType() {
209:         return this.codecType;
210:     }
211: 
212:     public final String getDownloadUrl() {
213:         return this.downloadUrl;
214:     }
215: 
216:     public final int getHeight() {
217:         return this.height;
218:     }
219: 
220:     public final String getVideoDefinition() {
221:         return this.videoDefinition;
222:     }
223: 
224:     public final long getVideoLength() {
225:         return this.videoLength;
226:     }
227: 
228:     public final int getWidth() {
229:         return this.width;
230:     }
231: 
232:     public int hashCode() {
233:         int iM56022b = AbstractC23310a.m56022b(AbstractC22014a.m54564e(AbstractC23310a.m56022b(AbstractC25323h0.m58751b(AbstractC23310a.m56021a(this.height, AbstractC23310a.m56021a(this.width, this.downloadUrl.hashCode() * 31, 31), 31), 31, this.isFHD), 31, this.videoDefinition), 31, this.videoLength), 31, this.codecType);
234:         String str = this.backupDownloadUrl;
235:         int iHashCode = (iM56022b + (str == null ? 0 : str.hashCode())) * 31;
236:         String str2 = this.audioUrl;
237:         return iHashCode + (str2 != null ? str2.hashCode() : 0);
238:     }
239: 
240:     public final boolean isFHD() {
241:         return this.isFHD;
242:     }
243: 
244:     public String toString() {
245:         String str = this.downloadUrl;
246:         int i8 = this.width;
247:         int i11 = this.height;
248:         boolean z4 = this.isFHD;
249:         String str2 = this.videoDefinition;
250:         long j3 = this.videoLength;
251:         String str3 = this.codecType;
252:         String str4 = this.backupDownloadUrl;
253:         String str5 = this.audioUrl;
254:         StringBuilder sbM498r = AbstractC0186e.m498r(i8, "ParseVideo(downloadUrl=", str, ", width=", ", height=");
255:         sbM498r.append(i11);
256:         sbM498r.append(", isFHD=");
257:         sbM498r.append(z4);
258:         sbM498r.append(", videoDefinition=");
259:         AbstractC12797g.m41889s(j3, str2, ", videoLength=", sbM498r);
260:         AbstractC0186e.m477A(sbM498r, ", codecType=", str3, ", backupDownloadUrl=", str4);
261:         return AbstractC15284v.m45431r(sbM498r, ", audioUrl=", str5, ")");
262:     }
263: 
264:     public ParseVideo(String str, int i8, int i11, boolean z4, String str2, long j3, String str3, String str4, String str5) {
265:         AbstractC3534s.m10863D(str, str2, str3);
266:         this.downloadUrl = str;
267:         this.width = i8;
268:         this.height = i11;
269:         this.isFHD = z4;
270:         this.videoDefinition = str2;
271:         this.videoLength = j3;
272:         this.codecType = str3;
273:         this.backupDownloadUrl = str4;
274:         this.audioUrl = str5;
275:     }
276: }
```

## work/decompiled/sources/com/atlasv/android/ump/tiktok/model/TikTokPostData.java

Símbolos: downloadUrl

```java
10: import p006a4.AbstractC0186e;
11: import p517dg.AbstractC12797g;
12: import p942u3.AbstractC23310a;
13: import ta0.AbstractC23015c;
14: import ta0.AbstractC23016d;
15: import ta0.C23014b;
16: 
17: /* compiled from: r8-map-id-861751c5f80e8ec6d9dbb734131bd5b0e4376fce1934f3571fef7c4ec00f9b61 */
18: @Metadata(m50085d1 = {"\u0000D\n\u0002\u0018\u0002\n\u0002\u0010\u0000\n\u0002\b\u0002\n\u0002\u0018\u0002\n\u0002\b\u0003\n\u0002\u0018\u0002\n\u0002\b\u0002\n\u0002\u0010\u000e\n\u0002\b\u0002\n\u0002\u0010\u000b\n\u0002\b;\n\u0002\u0010\b\n\u0002\b\f\n\u0002\u0010\t\n\u0002\b\b\n\u0002\u0010 \n\u0002\b%\b\u0007\u0018\u00002\u00020\u0001B\u0007¢\u0006\u0004\b\u0002\u0010\u0003J\u000f\u0010\u0005\u001a\u0004\u0018\u00010\u0004¢\u0006\u0004\b\u0005\u0010\u0006J\u0017\u0010\t\u001a\u00020\b2\b\u0010\u0007\u001a\u0004\u0018\u00010\u0000¢\u0006\u0004\b\t\u0010\nJ\r\u0010\f\u001a\u00020\u000b¢\u0006\u0004\b\f\u0010\rJ\r\u0010\u000f\u001a\u00020\u000e¢\u0006\u0004\b\u000f\u0010\u0010J\r\u0010\u0011\u001a\u00020\u000b¢\u0006\u0004\b\u0011\u0010\rJ\u000f\u0010\u0012\u001a\u00020\u000bH\u0016¢\u0006\u0004\b\u0012\u0010\rR*\u0010\u0013\u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0087\u000e¢\u0006\u0018\n\u0004\b\u0013\u0010\u0014\u0012\u0004\b\u0018\u0010\u0003\u001a\u0004\b\u0015\u0010\r\"\u0004\b\u0016\u0010\u0017R\"\u0010\u0019\u001a\u00020\u000e8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\b\u0019\u0010\u001a\u001a\u0004\b\u0019\u0010\u0010\"\u0004\b\u001b\u0010\u001cR$\u0010\u001d\u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\b\u001d\u0010\u0014\u001a\u0004\b\u001e\u0010\r\"\u0004\b\u001f\u0010\u0017R$\u0010 \u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\b \u0010\u0014\u001a\u0004\b!\u0010\r\"\u0004\b\"\u0010\u0017R$\u0010#\u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\b#\u0010\u0014\u001a\u0004\b$\u0010\r\"\u0004\b%\u0010\u0017R$\u0010&\u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\b&\u0010\u0014\u001a\u0004\b'\u0010\r\"\u0004\b(\u0010\u0017R$\u0010)\u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\b)\u0010\u0014\u001a\u0004\b*\u0010\r\"\u0004\b+\u0010\u0017R$\u0010,\u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\b,\u0010\u0014\u001a\u0004\b-\u0010\r\"\u0004\b.\u0010\u0017R$\u0010/\u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\b/\u0010\u0014\u001a\u0004\b0\u0010\r\"\u0004\b1\u0010\u0017R$\u00102\u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\b2\u0010\u0014\u001a\u0004\b3\u0010\r\"\u0004\b4\u0010\u0017R$\u00105\u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\b5\u0010\u0014\u001a\u0004\b6\u0010\r\"\u0004\b7\u0010\u0017R$\u00108\u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\b8\u0010\u0014\u001a\u0004\b9\u0010\r\"\u0004\b:\u0010\u0017R$\u0010;\u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\b;\u0010\u0014\u001a\u0004\b<\u0010\r\"\u0004\b=\u0010\u0017R$\u0010>\u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\b>\u0010\u0014\u001a\u0004\b?\u0010\r\"\u0004\b@\u0010\u0017R$\u0010A\u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\bA\u0010\u0014\u001a\u0004\bB\u0010\r\"\u0004\bC\u0010\u0017R$\u0010D\u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\bD\u0010\u0014\u001a\u0004\bE\u0010\r\"\u0004\bF\u0010\u0017R$\u0010G\u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\bG\u0010\u0014\u001a\u0004\bH\u0010\r\"\u0004\bI\u0010\u0017R$\u0010K\u001a\u0004\u0018\u00010J8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\bK\u0010L\u001a\u0004\bM\u0010N\"\u0004\bO\u0010PR\"\u0010Q\u001a\u00020J8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\bQ\u0010R\u001a\u0004\bS\u0010T\"\u0004\bU\u0010VR\"\u0010X\u001a\u00020W8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\bX\u0010Y\u001a\u0004\bZ\u0010[\"\u0004\b\\\u0010]R\"\u0010^\u001a\u00020\u000e8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\b^\u0010\u001a\u001a\u0004\b^\u0010\u0010\"\u0004\b_\u0010\u001cR*\u0010a\u001a\n\u0012\u0004\u0012\u00020\u000b\u0018\u00010`8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\ba\u0010b\u001a\u0004\bc\u0010d\"\u0004\be\u0010fR$\u0010g\u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\bg\u0010\u0014\u001a\u0004\bh\u0010\r\"\u0004\bi\u0010\u0017R\"\u0010j\u001a\u00020\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\bj\u0010\u0014\u001a\u0004\bk\u0010\r\"\u0004\bl\u0010\u0017R\"\u0010m\u001a\u00020J8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\bm\u0010R\u001a\u0004\bn\u0010T\"\u0004\bo\u0010VR\"\u0010p\u001a\u00020J8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\bp\u0010R\u001a\u0004\bq\u0010T\"\u0004\br\u0010VR\"\u0010s\u001a\u00020\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\bs\u0010\u0014\u001a\u0004\bt\u0010\r\"\u0004\bu\u0010\u0017R$\u0010v\u001a\u0004\u0018\u00010W8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\bv\u0010w\u001a\u0004\bx\u0010y\"\u0004\bz\u0010{R*\u0010|\u001a\n\u0012\u0004\u0012\u00020\u000b\u0018\u00010`8\u0006@\u0006X\u0086\u000e¢\u0006\u0012\n\u0004\b|\u0010b\u001a\u0004\b}\u0010d\"\u0004\b~\u0010fR&\u0010\u007f\u001a\u0004\u0018\u00010\u000b8\u0006@\u0006X\u0086\u000e¢\u0006\u0014\n\u0004\b\u007f\u0010\u0014\u001a\u0005\b\u0080\u0001\u0010\r\"\u0005\b\u0081\u0001\u0010\u0017R.\u0010\u0082\u0001\u001a\n\u0012\u0004\u0012\u00020\u0004\u0018\u00010`8\u0006@\u0006X\u0086\u000e¢\u0006\u0015\n\u0005\b\u0082\u0001\u0010b\u001a\u0005\b\u0083\u0001\u0010d\"\u0005\b\u0084\u0001\u0010f¨\u0006\u0085\u0001"}, m50086d2 = {"Lcom/atlasv/android/ump/tiktok/model/TikTokPostData;", "", "<init>", "()V", "Lcom/atlasv/android/ump/tiktok/model/ParseVideo;", "findFHDParseVideo", "()Lcom/atlasv/android/ump/tiktok/model/ParseVideo;", "tempData", "Ll50/a0;", "fillBasicInfoIfEmpty", "(Lcom/atlasv/android/ump/tiktok/model/TikTokPostData;)V", "", "toSimpleString", "()Ljava/lang/String;", "", "isMediaValid", "()Z", "getMediaDetail", "toString", "mediaType", "Ljava/lang/String;", "getMediaType", "setMediaType", "(Ljava/lang/String;)V", "getMediaType$annotations", "isPrivate", "Z", "setPrivate", "(Z)V", "videoId", "getVideoId", "setVideoId", "waterMarkVideoUrl", "getWaterMarkVideoUrl", "setWaterMarkVideoUrl", "noWaterMarkerVideoUrl", "getNoWaterMarkerVideoUrl", "setNoWaterMarkerVideoUrl", "musicUrl", "getMusicUrl", "setMusicUrl", "musicName", "getMusicName", "setMusicName", "musicAuthor", "getMusicAuthor", "setMusicAuthor", "musicCover", "getMusicCover", "setMusicCover", "coverUrl", "getCoverUrl", "setCoverUrl", "authorUId", "getAuthorUId", "setAuthorUId", "identityId", "getIdentityId", "setIdentityId", "authorCoverUrl", "getAuthorCoverUrl", "setAuthorCoverUrl", MimeTypes.BASE_TYPE_TEXT, "getText", "setText", "authorNickName", "getAuthorNickName", "setAuthorNickName", "parseSource", "getParseSource", "setParseSource", "spiderSource", "getSpiderSource", "setSpiderSource", "", "duration", "Ljava/lang/Integer;", "getDuration", "()Ljava/lang/Integer;", "setDuration", "(Ljava/lang/Integer;)V", "parseDuration", "I", "getParseDuration", "()I", "setParseDuration", "(I)V", "", "parseSize", "J", "getParseSize", "()J", "setParseSize", "(J)V", "isWaterMedia", "setWaterMedia", "", "images", "Ljava/util/List;", "getImages", "()Ljava/util/List;", "setImages", "(Ljava/util/List;)V", "websiteBodyStr", "getWebsiteBodyStr", "setWebsiteBodyStr", "videoHeader", "getVideoHeader", "setVideoHeader", DataKeys.AD_WIDTH_SIZE, "getWidth", "setWidth", DataKeys.AD_HEIGHT_SIZE, "getHeight", "setHeight", "audioHeader", "getAudioHeader", "setAudioHeader", "diggCount", "Ljava/lang/Long;", "getDiggCount", "()Ljava/lang/Long;", "setDiggCount", "(Ljava/lang/Long;)V", "hashTagList", "getHashTagList", "setHashTagList", "backupDownloadUrl", "getBackupDownloadUrl", "setBackupDownloadUrl", "downloadVideoList", "getDownloadVideoList", "setDownloadVideoList", "tiktok_release"}, m50087k = 1, m50088mv = {2, 1, 0}, m50090xi = 48)
19: /* loaded from: classes3.dex */
20: public final class TikTokPostData {
21:     private String authorCoverUrl;
22:     private String authorNickName;
23:     private String authorUId;
24:     private String backupDownloadUrl;
25:     private String coverUrl;
26:     private List<ParseVideo> downloadVideoList;
27:     private List<String> hashTagList;
28:     private int height;
29:     private String identityId;
30:     private List<String> images;
31:     private boolean isPrivate;
32:     private boolean isWaterMedia;
33:     private String mediaType;
34:     private String musicAuthor;
35:     private String musicCover;
36:     private String musicName;
37:     private String musicUrl;
38:     private String noWaterMarkerVideoUrl;
39:     private int parseDuration;
40:     private long parseSize;
41:     private String spiderSource;
154:     public final String getAuthorNickName() {
155:         return this.authorNickName;
156:     }
157: 
158:     public final String getAuthorUId() {
159:         return this.authorUId;
160:     }
161: 
162:     public final String getBackupDownloadUrl() {
163:         return this.backupDownloadUrl;
164:     }
165: 
166:     public final String getCoverUrl() {
167:         return this.coverUrl;
168:     }
169: 
170:     public final Long getDiggCount() {
171:         return this.diggCount;
172:     }
173: 
174:     public final List<ParseVideo> getDownloadVideoList() {
175:         return this.downloadVideoList;
176:     }
177: 
178:     public final Integer getDuration() {
179:         return this.duration;
180:     }
307:     public final void setAuthorNickName(String str) {
308:         this.authorNickName = str;
309:     }
310: 
311:     public final void setAuthorUId(String str) {
312:         this.authorUId = str;
313:     }
314: 
315:     public final void setBackupDownloadUrl(String str) {
316:         this.backupDownloadUrl = str;
317:     }
318: 
319:     public final void setCoverUrl(String str) {
320:         this.coverUrl = str;
321:     }
322: 
323:     public final void setDiggCount(Long l) {
324:         this.diggCount = l;
325:     }
326: 
327:     public final void setDownloadVideoList(List<ParseVideo> list) {
328:         this.downloadVideoList = list;
329:     }
330: 
331:     public final void setDuration(Integer num) {
332:         this.duration = num;
333:     }
466:         List<String> list = this.images;
467:         String str17 = this.websiteBodyStr;
468:         int i11 = this.width;
469:         int i12 = this.height;
470:         String str18 = this.videoHeader;
471:         String str19 = this.audioHeader;
472:         Long l = this.diggCount;
473:         List<String> list2 = this.hashTagList;
474:         String str20 = this.backupDownloadUrl;
475:         List<ParseVideo> list3 = this.downloadVideoList;
476:         StringBuilder sb2 = new StringBuilder("TikTokPostData(\nmediaType=");
477:         sb2.append(str);
478:         sb2.append(", \nisPrivate=");
479:         sb2.append(z4);
480:         sb2.append(", \nvideoId=");
481:         AbstractC0186e.m477A(sb2, str2, ", \nwaterMarkVideoUrl=", str3, ", \nnoWaterMarkerVideoUrl=");
482:         AbstractC0186e.m477A(sb2, str4, ", \nmusicUrl=", str5, ", \nmusicName=");
483:         AbstractC0186e.m477A(sb2, str6, ", \nmusicAuthor=", str7, ", \nmusicCover=");
484:         AbstractC0186e.m477A(sb2, str8, ", \ncoverUrl=", str9, ", \nauthorUId=");
485:         AbstractC0186e.m477A(sb2, str10, ", \nidentityId=", str11, ", \nauthorCoverUrl=");
486:         AbstractC0186e.m477A(sb2, str12, ", \ntext=", str13, ", \nauthorNickName=");
487:         AbstractC0186e.m477A(sb2, str14, ", \nparseSource=", str15, ", \nspiderSource=");
488:         sb2.append(str16);
489:         sb2.append(", \nduration=");
490:         sb2.append(num);
491:         sb2.append(", \nparseDuration=");
502:         sb2.append(i11);
503:         AbstractC12797g.m41887q(i12, ", \nheight=", ", \nvideoHeader='", str18, sb2);
504:         sb2.append("', \naudioHeader='");
505:         sb2.append(str19);
506:         sb2.append("', \ndiggCount=");
507:         sb2.append(l);
508:         sb2.append(", \nhashTagList=");
509:         sb2.append(list2);
510:         sb2.append(", \nbackupDownloadUrl=");
511:         sb2.append(str20);
512:         sb2.append(", \ndownloadVideoList=");
513:         sb2.append(list3);
514:         sb2.append("\n)");
515:         return sb2.toString();
516:     }
517: 
518:     public static /* synthetic */ void getMediaType$annotations() {
519:     }
520: }
```

## work/decompiled/sources/com/bykv/p086vk/openvk/preload/geckox/statistic/C3653c.java

Símbolos: downloadUrl

```java
43:                     packageStatisticModel.statsType = 100;
44:                     packageStatisticModel.groupName = c3654a.f15230b;
45:                     packageStatisticModel.accessKey = c3654a.f15229a;
46:                     packageStatisticModel.channel = c3654a.f15231c;
47:                     packageStatisticModel.f15223ac = c3654a.f15242n;
48:                     packageStatisticModel.f15224id = c3654a.f15244p;
49:                     packageStatisticModel.patchId = c3654a.f15243o;
50:                     packageStatisticModel.downloadRetryTimes = m11344a(c3654a.f15233e);
51:                     packageStatisticModel.downloadUrl = c3654a.f15232d;
52:                     packageStatisticModel.downloadFailRecords = m11348b(c3654a.f15233e);
53:                     packageStatisticModel.downloadDuration = Long.valueOf(c3654a.f15235g - c3654a.f15234f);
54:                     if (!c3654a.f15238j) {
55:                         StatisticModel.PackageStatisticModel packageStatisticModel2 = new StatisticModel.PackageStatisticModel();
56:                         arrayList.add(packageStatisticModel2);
57:                         packageStatisticModel2.statsType = 100;
58:                         packageStatisticModel2.channel = c3654a.f15231c;
59:                         packageStatisticModel2.errCode = "403";
60:                         packageStatisticModel2.errMsg = c3654a.f15246r;
61:                         packageStatisticModel2.f15223ac = c3654a.f15242n;
62:                         packageStatisticModel2.patchId = c3654a.f15243o;
63:                         packageStatisticModel2.f15224id = c3654a.f15244p;
64:                         packageStatisticModel2.downloadRetryTimes = m11344a(c3654a.f15233e);
65:                         packageStatisticModel2.downloadUrl = c3654a.f15232d;
66:                         packageStatisticModel2.downloadFailRecords = m11348b(c3654a.f15233e);
67:                     } else if (c3654a.f15239k) {
68:                         StatisticModel.PackageStatisticModel packageStatisticModel3 = new StatisticModel.PackageStatisticModel();
69:                         arrayList.add(packageStatisticModel3);
70:                         packageStatisticModel3.accessKey = c3654a.f15229a;
71:                         packageStatisticModel3.groupName = c3654a.f15230b;
72:                         packageStatisticModel3.statsType = 102;
73:                         packageStatisticModel3.patchId = c3654a.f15243o;
74:                         packageStatisticModel3.f15224id = c3654a.f15244p;
75:                         packageStatisticModel3.channel = c3654a.f15231c;
76:                         packageStatisticModel3.activeCheckDuration = Long.valueOf(c3654a.f15240l - c3654a.f15235g);
77:                         packageStatisticModel3.applyDuration = Long.valueOf(c3654a.f15241m - c3654a.f15240l);
78:                     } else {
79:                         StatisticModel.PackageStatisticModel packageStatisticModel4 = new StatisticModel.PackageStatisticModel();
80:                         arrayList.add(packageStatisticModel4);
81:                         packageStatisticModel4.accessKey = c3654a.f15229a;
82:                         packageStatisticModel4.groupName = c3654a.f15230b;
94:                     packageStatisticModel5.statsType = 101;
95:                     packageStatisticModel5.accessKey = c3654a.f15229a;
96:                     packageStatisticModel5.groupName = c3654a.f15230b;
97:                     packageStatisticModel5.channel = c3654a.f15231c;
98:                     packageStatisticModel5.f15223ac = c3654a.f15242n;
99:                     packageStatisticModel5.patchId = c3654a.f15243o;
100:                     packageStatisticModel5.f15224id = c3654a.f15244p;
101:                     packageStatisticModel5.downloadRetryTimes = m11344a(c3654a.f15233e);
102:                     packageStatisticModel5.downloadUrl = c3654a.f15232d;
103:                     packageStatisticModel5.downloadFailRecords = m11348b(c3654a.f15233e);
104:                     if (!c3654a.f15236h) {
105:                         packageStatisticModel5.errCode = TPError.EC_MTRELOAD_SUCCESS;
106:                         List<StatisticModel.PackageStatisticModel.DownloadFailRecords> list = c3654a.f15233e;
107:                         if (list != null && !list.isEmpty()) {
108:                             packageStatisticModel5.errMsg = c3654a.f15233e.get(0).reason;
109:                         }
110:                     } else if (!c3654a.f15237i) {
111:                         packageStatisticModel5.errCode = "402";
112:                         packageStatisticModel5.errMsg = c3654a.f15245q;
113:                     }
114:                     m11347a(c3654a, arrayList);
115:                 }
116:             }
117:             m11347a(c3654a, arrayList);
118:         }
119:         Context contextM11212a = c3601b.m11212a();
156:                     jSONObject.put("app_version", common2.appVersion);
157:                     jSONObject.put("device_model", common2.deviceModel);
158:                     jSONObject.put("channel", packageStatisticModel6.channel);
159:                     Long l11 = packageStatisticModel6.f15224id;
160:                     jSONObject.put("id", l11 == null ? 0L : l11.longValue());
161:                     jSONObject.put(CampaignEx.KEY_ACTIVITY_PATH_AND_NAME, common2.f15207ac);
162:                     Integer num = packageStatisticModel6.downloadRetryTimes;
163:                     jSONObject.put("download_retry_times", num == null ? 0 : num.intValue());
164:                     String str = packageStatisticModel6.downloadUrl;
165:                     Object obj = "";
166:                     if (str == null) {
167:                         str = "";
168:                     }
169:                     jSONObject.put(DownloadModel.DOWNLOAD_URL, str);
170:                     jSONObject.put("download_duration", packageStatisticModel6.downloadDuration);
171:                     List<StatisticModel.PackageStatisticModel.DownloadFailRecords> list2 = packageStatisticModel6.downloadFailRecords;
172:                     if (list2 != null) {
173:                         obj = list2;
174:                     }
175:                     jSONObject.put("download_fail_records", obj);
176:                     jSONObject.put("log_id", packageStatisticModel6.logId);
177:                     Long l12 = packageStatisticModel6.activeCheckDuration;
178:                     jSONObject.put("active_check_duration", l12 == null ? 0L : l12.longValue());
179:                     Long l13 = packageStatisticModel6.applyDuration;
180:                     jSONObject.put("apply_duration", l13 == null ? 0L : l13.longValue());
181:                     iStatisticMonitorM11227q.upload("geckosdk_update_stats", jSONObject);
238:             list.add(packageStatisticModel);
239:             packageStatisticModel.statsType = 0;
240:             packageStatisticModel.accessKey = c3654a.f15229a;
241:             packageStatisticModel.groupName = c3654a.f15230b;
242:             packageStatisticModel.channel = c3654a.f15231c;
243:             packageStatisticModel.f15223ac = c3654a.f15242n;
244:             packageStatisticModel.f15224id = c3654a.f15244p;
245:             packageStatisticModel.downloadRetryTimes = m11344a(c3654a.f15249u);
246:             packageStatisticModel.downloadUrl = c3654a.f15248t;
247:             packageStatisticModel.downloadFailRecords = m11348b(c3654a.f15249u);
248:             packageStatisticModel.downloadDuration = Long.valueOf(c3654a.f15251w - c3654a.f15250v);
249:             if (c3654a.f15226B) {
250:                 StatisticModel.PackageStatisticModel packageStatisticModel2 = new StatisticModel.PackageStatisticModel();
251:                 list.add(packageStatisticModel2);
252:                 packageStatisticModel2.accessKey = c3654a.f15229a;
253:                 packageStatisticModel2.groupName = c3654a.f15230b;
254:                 packageStatisticModel2.statsType = 2;
255:                 packageStatisticModel2.f15224id = c3654a.f15244p;
256:                 packageStatisticModel2.channel = c3654a.f15231c;
257:                 packageStatisticModel2.activeCheckDuration = Long.valueOf(c3654a.f15252x - c3654a.f15251w);
258:                 packageStatisticModel2.applyDuration = Long.valueOf(c3654a.f15253y - c3654a.f15252x);
259:                 return;
260:             }
261:             StatisticModel.PackageStatisticModel packageStatisticModel3 = new StatisticModel.PackageStatisticModel();
262:             list.add(packageStatisticModel3);
263:             packageStatisticModel3.statsType = 3;
273:         list.add(packageStatisticModel4);
274:         packageStatisticModel4.statsType = 1;
275:         packageStatisticModel4.accessKey = c3654a.f15229a;
276:         packageStatisticModel4.groupName = c3654a.f15230b;
277:         packageStatisticModel4.channel = c3654a.f15231c;
278:         packageStatisticModel4.f15223ac = c3654a.f15242n;
279:         packageStatisticModel4.f15224id = c3654a.f15244p;
280:         packageStatisticModel4.downloadRetryTimes = m11344a(c3654a.f15249u);
281:         packageStatisticModel4.downloadUrl = c3654a.f15248t;
282:         packageStatisticModel4.downloadFailRecords = m11348b(c3654a.f15249u);
283:         if (!c3654a.f15254z) {
284:             packageStatisticModel4.errCode = TPError.EC_MTRELOAD_FAILED;
285:             List<StatisticModel.PackageStatisticModel.DownloadFailRecords> list2 = c3654a.f15249u;
286:             if (list2 == null || list2.isEmpty()) {
287:                 return;
288:             }
289:             packageStatisticModel4.errMsg = c3654a.f15249u.get(0).reason;
290:             return;
291:         }
292:         if (c3654a.f15225A) {
293:             return;
294:         }
295:         packageStatisticModel4.errCode = "450";
296:         packageStatisticModel4.errMsg = c3654a.f15227C;
297:     }
298: 
```

## work/decompiled/sources/com/bykv/p086vk/openvk/preload/geckox/statistic/model/StatisticModel.java

Símbolos: downloadUrl

```java
26:         public Long applyDuration;
27:         public String channel;
28:         public Long cleanDuration;
29:         public Integer cleanStrategy;
30:         public Integer cleanType;
31:         public Long downloadDuration;
32:         public List<DownloadFailRecords> downloadFailRecords;
33:         public Integer downloadRetryTimes;
34:         public String downloadUrl;
35:         public String errCode;
36:         public String errMsg;
37:         public String groupName;
38: 
39:         /* renamed from: id */
40:         public Long f15224id;
41:         public String logId;
42:         public Long patchId;
43:         public Integer statsType;
44: 
45:         /* compiled from: r8-map-id-861751c5f80e8ec6d9dbb734131bd5b0e4376fce1934f3571fef7c4ec00f9b61 */
46:         public static class DownloadFailRecords {
47:             public String domain;
48:             public String reason;
49: 
50:             public DownloadFailRecords(String str, String str2) {
51:                 this.domain = str;
72:                 jSONObject.put("patch_id", this.patchId);
73:                 jSONObject.put("err_code", this.errCode);
74:                 jSONObject.put("err_msg", this.errMsg);
75:                 jSONObject.put("channel", this.channel);
76:                 jSONObject.put("access_key", this.accessKey);
77:                 jSONObject.put("group_name", this.groupName);
78:                 jSONObject.put(CampaignEx.KEY_ACTIVITY_PATH_AND_NAME, this.f15223ac);
79:                 jSONObject.put("download_retry_times", this.downloadRetryTimes);
80:                 jSONObject.put(DownloadModel.DOWNLOAD_URL, this.downloadUrl);
81:                 List<DownloadFailRecords> list = this.downloadFailRecords;
82:                 if (list != null && !list.isEmpty()) {
83:                     JSONArray jSONArray = new JSONArray();
84:                     Iterator<DownloadFailRecords> it = this.downloadFailRecords.iterator();
85:                     while (it.hasNext()) {
86:                         jSONArray.put(it.next().toJson());
87:                     }
88:                     jSONObject.put("download_fail_records", jSONArray);
89:                 }
90:                 jSONObject.put("log_id", this.logId);
91:                 jSONObject.put("download_duration", this.downloadDuration);
92:                 jSONObject.put("active_check_duration", this.activeCheckDuration);
93:                 jSONObject.put("apply_duration", this.applyDuration);
94:                 jSONObject.put("clean_type", this.cleanType);
95:                 jSONObject.put("clean_strategy", this.cleanStrategy);
96:                 jSONObject.put("clean_duration", this.cleanDuration);
97:                 return jSONObject;
```

## work/decompiled/sources/com/bytedance/adsdk/ugeno/p134oq/bob.java

Símbolos: setOnClickListener

```java
349:         com.bytedance.adsdk.ugeno.core.p126oq.fou fouVarFou;
350:         this.csi.setVisibility(this.f15871xk);
351:         float f5 = this.jhy;
352:         if (f5 != 0.0f) {
353:             this.csi.setRotation(f5);
354:         }
355:         rjo.C3811kq c3811kq = this.syt;
356:         if (c3811kq != null && TextUtils.isEmpty(c3811kq.m12091oq())) {
357:             this.csi.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.adsdk.ugeno.oq.bob.1
358:                 @Override // android.view.View.OnClickListener
359:                 public void onClick(View view) {
360:                     bob bobVar = bob.this;
361:                     if (bobVar.vho != null) {
362:                         boolean unused = bobVar.jvy;
363:                     }
364:                 }
365:             });
366:         } else if (m12421oq(1) && !this.f15861tk) {
367:             this.csi.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.adsdk.ugeno.oq.bob.2
368:                 @Override // android.view.View.OnClickListener
369:                 public void onClick(View view) {
370:                     Log.d("GesThrough_UGenWidget", "UGenWidget onClick handling");
371:                     bob bobVar = bob.this;
372:                     if (bobVar.f15858pw == null || !bobVar.jvy) {
373:                         return;
374:                     }
375:                     bob bobVar2 = bob.this;
376:                     nze nzeVar = bobVar2.f15858pw;
377:                     wki wkiVar = bobVar2.clh.get(1);
378:                     bob bobVar3 = bob.this;
379:                     nzeVar.mo12049kq(wkiVar, bobVar3, bobVar3);
380:                 }
381:             });
382:         }
383:         if (this.f15858pw != null && m12421oq(4)) {
384:             if (m12421oq(1)) {
```

## work/decompiled/sources/com/bytedance/sdk/component/adexpress/dynamic/bob/C3911gm.java

Símbolos: setOnClickListener

```java
42:             new JSONObject().put("convertActionType", 2);
43:         } catch (Throwable unused) {
44:         }
45:         if ("18".equals(this.csi)) {
46:             Context context = this.f16039oq;
47:             ebt ebtVar = new ebt(context, C3895kq.dgq(context), this.rhi);
48:             this.f16038kq = ebtVar;
49:             if (ebtVar.getWriggleLayout() != null) {
50:                 this.f16038kq.getWriggleLayout().setOnClickListener((View.OnClickListener) dynamicClickListener);
51:             }
52:             if (this.f16038kq.getTopTextView() != null) {
53:                 boolean zIsEmpty = TextUtils.isEmpty(this.fou.m12906wj());
54:                 ebt ebtVar2 = this.f16038kq;
55:                 if (zIsEmpty) {
56:                     ebtVar2.getTopTextView().setText(uml.m14340oq(this.f16039oq, "tt_splash_wriggle_top_text_style_17"));
57:                 } else {
58:                     ebtVar2.getTopTextView().setText(this.fou.m12906wj());
59:                 }
60:             }
61:         } else {
62:             Context context2 = this.f16039oq;
63:             this.f16038kq = new ebt(context2, C3895kq.dgq(context2), this.rhi);
64:         }
65:         FrameLayout.LayoutParams layoutParams = new FrameLayout.LayoutParams(-2, -2);
66:         layoutParams.gravity = 81;
67:         this.f16038kq.setTranslationY(-((int) com.bytedance.sdk.component.adexpress.fou.rjo.m12964kq(this.f16039oq, iM12903rz)));
```

## work/decompiled/sources/com/bytedance/sdk/component/adexpress/dynamic/bob/dgq.java

Símbolos: setOnClickListener

```java
45:         this.ubx = c3962nn;
46:         this.vvw = wkiVar;
47:         rjo();
48:     }
49: 
50:     /* JADX INFO: Access modifiers changed from: private */
51:     public void dgq() {
52:         if (this.syt != null) {
53:             setOnClickListener((View.OnClickListener) this.f16034oq.getDynamicClickListener());
54:             performClick();
55:             if (this.bob.rao()) {
56:                 return;
57:             }
58:             setVisibility(8);
59:         }
60:     }
61: 
62:     /* JADX WARN: Can't fix incorrect switch cases order, some code will duplicate */
63:     /* JADX WARN: Failed to restore switch over string. Please report as a decompilation issue */
64:     /* JADX WARN: Removed duplicated region for block: B:7:0x001b  */
65:     /* renamed from: kq */
66:     /*
67:         Code decompiled incorrectly, please refer to instructions dump.
68:     */
69:     private void m12672kq(ViewGroup viewGroup) {
70:         char c5 = 2;
315:                 break;
316:         }
317:         View.OnTouchListener onTouchListener = this.syt;
318:         if (onTouchListener != null) {
319:             setOnTouchListener(onTouchListener);
320:         }
321:         if (syt()) {
322:             this.fou.setTag(2);
323:             setOnClickListener((View.OnClickListener) this.f16034oq.getDynamicClickListener());
324:         }
325:     }
326: 
327:     private void rjo() {
328:         setBackgroundColor(0);
329:         setClipChildren(false);
330:         setClipToPadding(false);
331:         this.rhi = this.bob.tvh();
332:         this.dgq = this.bob.m12895ls();
333:         this.f16033nn = this.bob.m12886ea();
334:         rjo rjoVarM12682kq = C3916nn.m12682kq(this.f16032kq, this.f16034oq, this.bob, this.ubx, this.vvw);
335:         this.csi = rjoVarM12682kq;
336:         if (rjoVarM12682kq != null) {
337:             this.fou = rjoVarM12682kq.bob();
338:             if (this.bob.wbn()) {
339:                 setBackgroundColor(Color.parseColor("#50000000"));
340:             }
420:         }
421:         return super.onInterceptTouchEvent(motionEvent);
422:     }
423: 
424:     @Override // com.bytedance.sdk.component.adexpress.dynamic.bob.syt
425:     /* renamed from: oq */
426:     public void mo12676oq() {
427:         if (syt()) {
428:             setOnClickListener((View.OnClickListener) this.f16034oq.getDynamicClickListener());
429:             performClick();
430:             if (this.bob.rao()) {
431:                 return;
432:             }
433:             setVisibility(8);
434:         }
435:     }
436: 
437:     public void rhi() {
438:         if (this.fou != null && TextUtils.equals(this.rhi, "2")) {
439:             View view = this.fou;
440:             if (view instanceof com.bytedance.sdk.component.adexpress.rhi.bob) {
441:                 ((com.bytedance.sdk.component.adexpress.rhi.bob) view).fou();
442:             }
443:         }
444:     }
445: 
```

## work/decompiled/sources/com/bytedance/sdk/component/adexpress/dynamic/bob/mxq.java

Símbolos: setOnClickListener

```java
29:         this.f16066kq = new C4000mq(this.f16067oq);
30:         FrameLayout.LayoutParams layoutParams = new FrameLayout.LayoutParams(-2, (int) com.bytedance.sdk.component.adexpress.fou.rjo.m12964kq(this.f16067oq, 120.0f));
31:         layoutParams.gravity = 17;
32:         this.f16066kq.setLayoutParams(layoutParams);
33:         this.f16066kq.setClipChildren(false);
34:         this.f16066kq.setGuideText(this.fou.m12891jq());
35:         com.bytedance.sdk.component.adexpress.dynamic.dynamicview.csi csiVar = this.bob;
36:         if (csiVar != null) {
37:             this.f16066kq.setOnClickListener((View.OnClickListener) csiVar.getDynamicClickListener());
38:         }
39:     }
40: 
41:     @Override // com.bytedance.sdk.component.adexpress.dynamic.bob.rjo
42:     public ViewGroup bob() {
43:         return this.f16066kq;
44:     }
45: 
46:     @Override // com.bytedance.sdk.component.adexpress.dynamic.bob.rjo
47:     /* renamed from: kq */
48:     public void mo12668kq() {
49:         C4000mq c4000mq = this.f16066kq;
50:         if (c4000mq != null) {
51:             c4000mq.m13201kq();
52:         }
53:     }
54: 
```

## work/decompiled/sources/com/bytedance/sdk/component/adexpress/dynamic/bob/nze.java

Símbolos: setOnClickListener

```java
43:             new JSONObject().put("convertActionType", 1);
44:         } catch (Throwable unused) {
45:         }
46:         if ("16".equals(this.csi)) {
47:             Context context = this.f16069oq;
48:             C3996gm c3996gm = new C3996gm(context, C3895kq.syt(context), this.rhi, this.rjo, this.syt, this.dgq);
49:             this.f16068kq = c3996gm;
50:             if (c3996gm.getShakeLayout() != null) {
51:                 this.f16068kq.getShakeLayout().setOnClickListener((View.OnClickListener) dynamicClickListener);
52:             }
53:         } else {
54:             Context context2 = this.f16069oq;
55:             this.f16068kq = new C3996gm(context2, C3895kq.rjo(context2), this.rhi, this.rjo, this.syt, this.dgq);
56:         }
57:         FrameLayout.LayoutParams layoutParams = new FrameLayout.LayoutParams(-1, -1);
58:         this.f16068kq.setGravity(17);
59:         layoutParams.gravity = 17;
60:         this.f16068kq.setLayoutParams(layoutParams);
61:         this.f16068kq.setTranslationY(com.bytedance.sdk.component.adexpress.fou.rjo.m12964kq(this.f16069oq, this.fou.qdf()));
62:         this.f16068kq.setShakeText(this.fou.m12891jq());
63:         this.f16068kq.setClipChildren(false);
64:         this.f16068kq.setOnShakeViewListener(new C3996gm.kq() { // from class: com.bytedance.sdk.component.adexpress.dynamic.bob.nze.1
65:         });
66:     }
67: 
68:     @Override // com.bytedance.sdk.component.adexpress.dynamic.bob.rjo
```

## work/decompiled/sources/com/bytedance/sdk/component/adexpress/dynamic/bob/rhi.java

Símbolos: setOnClickListener

```java
30:         this.f16075kq.setSlideText(this.fou.m12891jq());
31:         jhe jheVar = this.f16075kq;
32:         if (jheVar instanceof com.bytedance.sdk.component.adexpress.rhi.rhi) {
33:             ((com.bytedance.sdk.component.adexpress.rhi.rhi) jheVar).setShakeText(this.fou.m12909xp());
34:             final fax shakeView = ((com.bytedance.sdk.component.adexpress.rhi.rhi) this.f16075kq).getShakeView();
35:             if (shakeView != null) {
36:                 shakeView.setOnShakeViewListener(new C3996gm.kq() { // from class: com.bytedance.sdk.component.adexpress.dynamic.bob.rhi.1
37:                 });
38:                 shakeView.setOnClickListener((View.OnClickListener) this.bob.getDynamicClickListener());
39:             }
40:         }
41:     }
42: 
43:     @Override // com.bytedance.sdk.component.adexpress.dynamic.bob.sns
44:     public void fou() {
45:     }
46: }
```

## work/decompiled/sources/com/bytedance/sdk/component/adexpress/dynamic/dynamicview/csi.java

Símbolos: setOnClickListener

```java
149:             onTouchListener = (View.OnTouchListener) getDynamicClickListener();
150:             onClickListener = (View.OnClickListener) getDynamicClickListener();
151:         } else {
152:             onTouchListener = jhe;
153:             onClickListener = uml;
154:         }
155:         if (onTouchListener != null && onClickListener != null) {
156:             view.setOnTouchListener(onTouchListener);
157:             view.setOnClickListener(onClickListener);
158:             int iM12943kq = C3968kq.m12943kq(this.vvw);
159:             if (iM12943kq == 2 || iM12943kq == 3) {
160:                 view.setOnClickListener(uml);
161:             } else {
162:                 view.setOnClickListener(onClickListener);
163:             }
164:         }
165:         m12757kq(view);
166:         m12758oq(view);
167:         return true;
168:     }
169: 
170:     public Drawable getBackgroundDrawable() {
171:         return m12752kq(false, "");
172:     }
173: 
174:     public boolean getBeginInvisibleAndShow() {
175:         return this.mxq;
176:     }
177: 
178:     public int getClickArea() {
179:         return this.vvw.ibd();
```

## work/decompiled/sources/com/bytedance/sdk/component/adexpress/dynamic/dynamicview/sns.java

Símbolos: setOnClickListener

```java
70:         this.f16168kq.setTextColor(-1);
71:         this.f16168kq.setTextSize(12.0f);
72:         return false;
73:     }
74: 
75:     @Override // com.bytedance.sdk.component.adexpress.dynamic.dynamicview.csi
76:     public boolean fou() {
77:         this.f16168kq.setOnTouchListener((View.OnTouchListener) getDynamicClickListener());
78:         this.f16168kq.setOnClickListener((View.OnClickListener) getDynamicClickListener());
79:         this.f16170oq.setOnTouchListener((View.OnTouchListener) getDynamicClickListener());
80:         this.f16170oq.setOnClickListener((View.OnClickListener) getDynamicClickListener());
81:         this.fax.setOnTouchListener((View.OnTouchListener) getDynamicClickListener());
82:         this.fax.setOnClickListener((View.OnClickListener) getDynamicClickListener());
83:         return true;
84:     }
85: 
86:     @Override // com.bytedance.sdk.component.adexpress.dynamic.dynamicview.rhi
87:     public FrameLayout.LayoutParams getWidgetLayoutParams() {
88:         return new FrameLayout.LayoutParams(this.rjo, this.syt);
89:     }
90: }
```

## work/decompiled/sources/com/bytedance/sdk/component/dgq/csi.java

Símbolos: setOnClickListener

```java
113:         super.goForward();
114:     }
115: 
116:     /* renamed from: kq */
117:     public void m13500kq() {
118:         if (this.bob) {
119:             return;
120:         }
121:         setOnClickListener(null);
122:         setOnTouchListener(null);
123:         setOnScrollChangeListener(null);
124:         Iterator<String> it = this.f16598oq.iterator();
125:         while (it.hasNext()) {
126:             super.removeJavascriptInterface(it.next());
127:         }
128:         this.f16598oq.clear();
129:     }
130: 
131:     @Override // android.webkit.WebView
132:     public void loadDataWithBaseURL(String str, String str2, String str3, String str4, String str5) {
133:         if (this.bob || this.csi) {
134:             return;
135:         }
136:         super.loadDataWithBaseURL(str, str2, str3, str4, str5);
137:     }
138: 
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/activity/TTCeilingLandingPageActivity.java

Símbolos: setOnClickListener

```java
77:             fouVar.setBackground(com.bytedance.sdk.openadsdk.core.widget.fou.m17291kq());
78:             fouVar.setImageDrawable(com.bytedance.sdk.component.utils.uml.bob(context, "tt_white_lefterbackicon_titlebar"));
79:             frameLayout.addView(fouVar, layoutParams2);
80:         } else {
81:             fouVar = null;
82:         }
83:         jhe.m18667kq(this.vvw, this.rjo);
84:         final WebView webView = this.vvw.getWebView();
85:         viewM17364oq.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTCeilingLandingPageActivity.1
86:             @Override // android.view.View.OnClickListener
87:             public void onClick(View view) {
88:                 TTCeilingLandingPageActivity.this.finish();
89:             }
90:         });
91:         wki wkiVar = new wki(this.f17056oq, webView, true);
92:         this.syt = wkiVar;
93:         wkiVar.m17971kq("landingpage_split_ceiling");
94:         final rhi.InterfaceC4906kq interfaceC4906kq = this.syt.f19542kq;
95:         if (fouVar != null) {
96:             fouVar.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTCeilingLandingPageActivity.2
97:                 @Override // android.view.View.OnClickListener
98:                 public void onClick(View view) {
99:                     int i8 = iRjo;
100:                     if (i8 == 1) {
101:                         TTCeilingLandingPageActivity.this.finish();
102:                     } else if (i8 != 2) {
103:                         return;
104:                     }
105:                     WebView webView2 = webView;
106:                     if (webView2 == null || !webView2.canGoBack()) {
107:                         TTCeilingLandingPageActivity.this.finish();
108:                         return;
109:                     }
110:                     webView.goBack();
111:                     rhi.InterfaceC4906kq interfaceC4906kq2 = interfaceC4906kq;
112:                     if (interfaceC4906kq2 != null) {
113:                         interfaceC4906kq2.mo17348kq();
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/activity/TTFullScreenVideoActivity.java

Símbolos: setOnClickListener

```java
266:                         }
267:                     }
268:                     TTFullScreenVideoActivity.this.f17048oq.fgm.m15242mq();
269:                     TTFullScreenVideoActivity.this.f17048oq.zfx.ubx();
270:                     TTFullScreenVideoActivity.this.f17048oq.ebt.rhi();
271:                     TTFullScreenVideoActivity.this.finish();
272:                 }
273:             };
274:             viewMo15602nn.setOnClickListener(onClickListener);
275:             viewMo15602nn.setTag(viewMo15602nn.getId(), onClickListener);
276:         }
277:         this.f17048oq.ktb.m15383kq(new InterfaceC4546oq() { // from class: com.bytedance.sdk.openadsdk.activity.TTFullScreenVideoActivity.4
278:             @Override // com.bytedance.sdk.openadsdk.component.reward.top.InterfaceC4546oq
279:             public void bob(View view) {
280:                 View view2 = viewMo15602nn;
281:                 if (view2 != null) {
282:                     view2.performClick();
283:                 }
284:             }
285: 
286:             /* JADX WARN: Removed duplicated region for block: B:25:0x00f1  */
287:             @Override // com.bytedance.sdk.openadsdk.component.reward.top.InterfaceC4546oq
288:             /* renamed from: kq */
289:             /*
290:                 Code decompiled incorrectly, please refer to instructions dump.
291:             */
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/activity/TTLandingPageActivity.java

Símbolos: setOnClickListener

```java
232:         this.wki = button;
233:         if (button != null) {
234:             m14476oq(rhi());
235:             if (this.f17081mq == null) {
236:                 this.f17081mq = com.bytedance.sdk.openadsdk.fax.p205kq.p206kq.fou.m17671kq(this, TextUtils.isEmpty(this.f17077gm) ? wol.m18786oq(this.wcx) : this.f17077gm);
237:             }
238:             C4600kq c4600kq = new C4600kq(this, this.fax, this.f17077gm, this.wcx);
239:             c4600kq.m15710kq(false);
240:             this.wki.setOnClickListener(c4600kq);
241:             this.wki.setOnTouchListener(c4600kq);
242:             c4600kq.bob(true);
243:             c4600kq.m15725kq(this.f17081mq);
244:         }
245:     }
246: 
247:     private void dgq() throws JSONException {
248:         if (m14474nn() && !this.uml.getAndSet(true)) {
249:             ubx();
250:             m14472kq(0);
251:         } else {
252:             try {
253:                 super.onBackPressed();
254:             } catch (Throwable th2) {
255:                 fax.bob("TTAD.LandingPageAct", "onBackPressed: ", th2.getMessage());
256:             }
257:         }
425:         }
426:         if (this.syw) {
427:             this.bss = (ImageView) findViewById(mxq.noa);
428:         } else {
429:             this.bss = (ImageView) findViewById(520093720);
430:         }
431:         ImageView imageView = this.bss;
432:         if (imageView != null) {
433:             imageView.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTLandingPageActivity.4
434:                 @Override // android.view.View.OnClickListener
435:                 public void onClick(View view) {
436:                     if (TTLandingPageActivity.this.rhi != null) {
437:                         if (TTLandingPageActivity.this.f17088wf != null) {
438:                             TTLandingPageActivity.this.f17088wf.mo17348kq();
439:                         }
440:                         boolean zDgq = TTLandingPageActivity.this.rhi.dgq();
441:                         TTLandingPageActivity tTLandingPageActivity = TTLandingPageActivity.this;
442:                         if (!zDgq) {
443:                             if (tTLandingPageActivity.syw) {
444:                                 return;
445:                             }
446:                             TTLandingPageActivity.this.finish();
447:                         } else {
448:                             tTLandingPageActivity.rhi.m13548nn();
449:                             if (!TTLandingPageActivity.this.syw || TTLandingPageActivity.this.wbn == null) {
450:                                 return;
453:                         }
454:                     }
455:                 }
456:             });
457:         }
458:         ImageView imageView2 = (ImageView) findViewById(mxq.rao);
459:         this.wee = imageView2;
460:         if (imageView2 != null) {
461:             imageView2.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTLandingPageActivity.5
462:                 @Override // android.view.View.OnClickListener
463:                 public void onClick(View view) {
464:                     if (TTLandingPageActivity.this.rhi == null || !TTLandingPageActivity.this.rhi.ubx()) {
465:                         return;
466:                     }
467:                     TTLandingPageActivity.this.rhi.vvw();
468:                     if (!TTLandingPageActivity.this.syw || TTLandingPageActivity.this.wbn == null) {
469:                         return;
470:                     }
471:                     TTLandingPageActivity.this.wbn.m14997kq(TTLandingPageActivity.this.rhi.getWebView(), TTLandingPageActivity.this.f17088wf);
472:                 }
473:             });
474:         }
475:         ImageView imageView3 = (ImageView) findViewById(520093716);
476:         this.rjo = imageView3;
477:         if (imageView3 != null) {
478:             imageView3.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTLandingPageActivity.6
479:                 @Override // android.view.View.OnClickListener
480:                 public void onClick(View view) {
481:                     TTLandingPageActivity.this.finish();
482:                 }
483:             });
484:         }
485:         this.syt = (TextView) findViewById(mxq.rul);
486:         com.bytedance.sdk.openadsdk.core.rhi.rhi rhiVar2 = (com.bytedance.sdk.openadsdk.core.rhi.rhi) findViewById(mxq.hlh);
487:         this.suf = rhiVar2;
488:         if (rhiVar2 != null) {
489:             rhiVar2.setVisibility(0);
490:         }
491:         this.tvh = (ImageView) findViewById(520093740);
492:         if (this.syw) {
493:             final com.bytedance.sdk.openadsdk.common.fax faxVar = new com.bytedance.sdk.openadsdk.common.fax(this, false);
494:             ImageView imageView4 = this.tvh;
495:             if (imageView4 != null) {
496:                 imageView4.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTLandingPageActivity.7
497:                     @Override // android.view.View.OnClickListener
498:                     public void onClick(View view) {
499:                         faxVar.setOnMenuItemClickListener(new fax.InterfaceC4399kq() { // from class: com.bytedance.sdk.openadsdk.activity.TTLandingPageActivity.7.1
500:                             @Override // com.bytedance.sdk.openadsdk.common.fax.InterfaceC4399kq
501:                             public void bob() {
502:                                 if (TTLandingPageActivity.this.rhi != null) {
503:                                     Intent intent = new Intent("android.intent.action.VIEW");
504:                                     String url = TTLandingPageActivity.this.rhi.getUrl();
505:                                     if (!TextUtils.isEmpty(url)) {
506:                                         intent.setData(Uri.parse(url));
507:                                         C4191oq.m14308kq(TTLandingPageActivity.this, intent, null);
508:                                     }
509:                                     faxVar.m14888kq();
510:                                 }
511:                             }
512: 
513:                             @Override // com.bytedance.sdk.openadsdk.common.fax.InterfaceC4399kq
546:                         });
547:                         faxVar.m14889kq(view);
548:                     }
549:                 });
550:             }
551:         }
552:         View viewFindViewById = findViewById(mxq.jhy);
553:         if (viewFindViewById != null) {
554:             viewFindViewById.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTLandingPageActivity.8
555:                 @Override // android.view.View.OnClickListener
556:                 public void onClick(View view) {
557:                     TTLandingPageActivity.this.bob();
558:                 }
559:             });
560:         }
561:     }
562: 
563:     /* JADX INFO: Access modifiers changed from: private */
564:     public void suf() {
565:         TTAdDislikeToast tTAdDislikeToast;
566:         if (isFinishing() || (tTAdDislikeToast = this.bob) == null) {
567:             return;
568:         }
569:         tTAdDislikeToast.show(TTAdDislikeToast.getDislikeSendTip());
570:     }
571: 
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/activity/TTPlayableLandingPageActivity.java

Símbolos: setOnClickListener

```java
307:         if (tTAdDislikeToast != null) {
308:             tTAdDislikeToast.show(TTAdDislikeToast.getDislikeTip());
309:         }
310:     }
311: 
312:     private void wki() {
313:         com.bytedance.sdk.openadsdk.core.rhi.fou fouVar = this.vvw;
314:         if (fouVar != null) {
315:             fouVar.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTPlayableLandingPageActivity.2
316:                 @Override // android.view.View.OnClickListener
317:                 public void onClick(View view) {
318:                     if (TTPlayableLandingPageActivity.this.bss != null) {
319:                         TTPlayableLandingPageActivity.this.bss.syt();
320:                     }
321:                     TTPlayableLandingPageActivity.this.ebt.sendMessage(TTPlayableLandingPageActivity.this.m14485kq(4, 0));
322:                     TTPlayableLandingPageActivity.this.m14489kq("playable_close");
323:                     TTPlayableLandingPageActivity.this.finish();
324:                 }
325:             });
326:         }
327:         com.bytedance.sdk.openadsdk.core.rhi.fou fouVar2 = this.wki;
328:         if (fouVar2 != null) {
329:             fouVar2.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTPlayableLandingPageActivity.3
330:                 @Override // android.view.View.OnClickListener
331:                 public void onClick(View view) {
332:                     TTPlayableLandingPageActivity.this.bob();
333:                 }
334:             });
335:         }
336:         com.bytedance.sdk.openadsdk.core.rhi.fou fouVar3 = this.suf;
337:         if (fouVar3 != null) {
338:             fouVar3.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTPlayableLandingPageActivity.4
339:                 @Override // android.view.View.OnClickListener
340:                 public void onClick(View view) {
341:                     TTPlayableLandingPageActivity.this.wol = !r2.wol;
342:                     TTPlayableLandingPageActivity tTPlayableLandingPageActivity = TTPlayableLandingPageActivity.this;
343:                     tTPlayableLandingPageActivity.rhi(tTPlayableLandingPageActivity.wol);
344:                     if (TTPlayableLandingPageActivity.this.f17124nz != null) {
345:                         TTPlayableLandingPageActivity.this.f17124nz.m18166kq(TTPlayableLandingPageActivity.this.wol);
346:                     }
347:                 }
348:             });
349:         }
350:     }
351: 
352:     public void bob() {
353:         if (this.f17126ou == null || isFinishing()) {
354:             return;
355:         }
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/activity/TTRewardVideoActivity.java

Símbolos: setOnClickListener

```java
526:                     TTRewardVideoActivity tTRewardVideoActivity = TTRewardVideoActivity.this;
527:                     if (zFou) {
528:                         tTRewardVideoActivity.bob(true, true);
529:                     } else {
530:                         tTRewardVideoActivity.finish();
531:                     }
532:                 }
533:             };
534:             viewMo15602nn.setOnClickListener(onClickListener);
535:             viewMo15602nn.setTag(viewMo15602nn.getId(), onClickListener);
536:         }
537:         this.f17048oq.ktb.m15383kq(new InterfaceC4546oq() { // from class: com.bytedance.sdk.openadsdk.activity.TTRewardVideoActivity.6
538:             @Override // com.bytedance.sdk.openadsdk.component.reward.top.InterfaceC4546oq
539:             public void bob(View view) {
540:                 View view2 = viewMo15602nn;
541:                 if (view2 != null) {
542:                     view2.performClick();
543:                 }
544:             }
545: 
546:             @Override // com.bytedance.sdk.openadsdk.component.reward.top.InterfaceC4546oq
547:             /* renamed from: kq */
548:             public void mo14466kq(View view, String str) {
549:                 com.bytedance.sdk.openadsdk.core.model.fou fouVarOvs;
550:                 com.bytedance.sdk.openadsdk.core.vvw.fou fouVarM16119kq;
551:                 TTRewardVideoActivity.this.f17048oq.syw = !r3.syw;
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/activity/TTVideoLandingPageActivity.java

Símbolos: setOnClickListener

```java
287:         if (umlVar == null || umlVar.wqw() != 4) {
288:             return;
289:         }
290:         this.ibd.setVisibility(0);
291:         Button button = (Button) findViewById(mxq.f20147mz);
292:         this.f17171rs = button;
293:         if (button != null) {
294:             m14518kq(fou());
295:             this.f17171rs.setOnClickListener(this.f17172rz);
296:             this.f17171rs.setOnTouchListener(this.f17172rz);
297:         }
298:     }
299: 
300:     private void wcx() {
301:         if (this.suf == null || m14515gm()) {
302:             return;
303:         }
304:         this.suf.suf();
305:     }
306: 
307:     public abstract View bob();
308: 
309:     public void csi() {
310:         this.ibd = (nze) findViewById(mxq.qip);
311:         this.f17164kq = (com.bytedance.sdk.component.dgq.rhi) findViewById(mxq.f20160rz);
312:         ImageView imageView = (ImageView) findViewById(520093720);
313:         this.f17169oq = imageView;
314:         if (imageView != null) {
315:             imageView.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTVideoLandingPageActivity.8
316:                 @Override // android.view.View.OnClickListener
317:                 public void onClick(View view) throws JSONException {
318:                     JSONObject jSONObjectM18765kq;
319:                     TTVideoLandingPageActivity tTVideoLandingPageActivity = TTVideoLandingPageActivity.this;
320:                     if (tTVideoLandingPageActivity.f17164kq != null) {
321:                         rhi.InterfaceC4906kq interfaceC4906kq = tTVideoLandingPageActivity.syw;
322:                         if (interfaceC4906kq != null) {
323:                             interfaceC4906kq.mo17348kq();
324:                         }
325:                         boolean zDgq = TTVideoLandingPageActivity.this.f17164kq.dgq();
326:                         TTVideoLandingPageActivity tTVideoLandingPageActivity2 = TTVideoLandingPageActivity.this;
327:                         if (zDgq) {
328:                             tTVideoLandingPageActivity2.f17164kq.m13548nn();
329:                             return;
330:                         }
331:                         boolean zFax = tTVideoLandingPageActivity2.fax();
332:                         TTVideoLandingPageActivity tTVideoLandingPageActivity3 = TTVideoLandingPageActivity.this;
351:         }
352:         com.bytedance.sdk.openadsdk.core.wki.p204oq.rhi rhiVar = this.suf;
353:         if (rhiVar != null) {
354:             rhiVar.setIsAutoPlay(this.f17174xn);
355:         }
356:         ImageView imageView2 = (ImageView) findViewById(mxq.bss);
357:         this.bob = imageView2;
358:         if (imageView2 != null) {
359:             imageView2.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTVideoLandingPageActivity.9
360:                 @Override // android.view.View.OnClickListener
361:                 public void onClick(View view) throws JSONException {
362:                     JSONObject jSONObjectM18765kq;
363:                     com.bytedance.sdk.openadsdk.core.wki.p204oq.rhi rhiVar2 = TTVideoLandingPageActivity.this.suf;
364:                     if (rhiVar2 != null) {
365:                         if (rhiVar2.getNativeVideoController() != null) {
366:                             TTVideoLandingPageActivity tTVideoLandingPageActivity = TTVideoLandingPageActivity.this;
367:                             jSONObjectM18765kq = wol.m18765kq(tTVideoLandingPageActivity.mxq, tTVideoLandingPageActivity.suf.getNativeVideoController().rjo(), TTVideoLandingPageActivity.this.suf.getNativeVideoController().ubx());
368:                         } else {
369:                             jSONObjectM18765kq = null;
370:                         }
371:                         JSONObject jSONObject = jSONObjectM18765kq;
372:                         TTVideoLandingPageActivity tTVideoLandingPageActivity2 = TTVideoLandingPageActivity.this;
373:                         com.bytedance.sdk.openadsdk.fou.bob.m17729kq(tTVideoLandingPageActivity2.mxq, "embeded_ad", "detail_skip", tTVideoLandingPageActivity2.syt(), TTVideoLandingPageActivity.this.dgq(), jSONObject, (com.bytedance.sdk.openadsdk.fou.rjo) null);
374:                     }
375:                     TTVideoLandingPageActivity.this.finish();
376:                 }
779:                     }
780: 
781:                     @Override // com.bytedance.sdk.component.csi.mxq
782:                     /* renamed from: kq */
783:                     public void mo12779kq(int i8, String str, Throwable th2) {
784:                     }
785:                 }), 4);
786:                 this.suf.findViewById(520093726).setOnTouchListener(null);
787:                 this.suf.findViewById(520093726).setOnClickListener(null);
788:             } catch (Exception e11) {
789:                 fax.bob("TTVideoLandingPage", e11.getMessage());
790:                 if (this.suf == null) {
791:                     ApmHelper.reportCustomError("mNativeVideoTsView is null", "FUNCTION EXCEPTION", e11);
792:                 }
793:             }
794:             if (this.yyl == 0) {
795:                 try {
796:                     Toast.makeText(this, com.bytedance.sdk.component.utils.uml.m14337kq(this, "tt_no_network"), 0).show();
797:                 } catch (Throwable unused) {
798:                 }
799:             }
800:         }
801:     }
802: 
803:     public abstract boolean rjo();
804: 
814:         if (this.mxq == null) {
815:             return;
816:         }
817:         this.f17162ha = com.bytedance.sdk.openadsdk.fax.p205kq.p206kq.fou.m17671kq(this, this.zfx);
818:         C4600kq c4600kq = new C4600kq(this, this.mxq, this.zfx, this.ubx);
819:         this.f17172rz = c4600kq;
820:         c4600kq.m15710kq(false);
821:         this.f17172rz.bob(true);
822:         this.ebt.setOnClickListener(this.f17172rz);
823:         this.ebt.setOnTouchListener(this.f17172rz);
824:         this.f17172rz.m15725kq(this.f17162ha);
825:     }
826: 
827:     public void vvw() {
828:         ibd.m14277kq(this.qip, this.csi);
829:     }
830: 
831:     public void wki() {
832:         try {
833:             ibd.m14276kq(this.qip);
834:         } catch (Exception unused) {
835:         }
836:     }
837: 
838:     /* compiled from: r8-map-id-861751c5f80e8ec6d9dbb734131bd5b0e4376fce1934f3571fef7c4ec00f9b61 */
839:     /* renamed from: com.bytedance.sdk.openadsdk.activity.TTVideoLandingPageActivity$kq */
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/activity/TTVideoLandingPageLink2Activity.java

Símbolos: setOnClickListener

```java
320:     }
321: 
322:     @Override // com.bytedance.sdk.openadsdk.activity.TTVideoLandingPageActivity
323:     public void csi() {
324:         super.csi();
325:         TextView textView = (TextView) findViewById(520093713);
326:         if (textView != null) {
327:             textView.setText(uml.m14337kq(com.bytedance.sdk.openadsdk.core.sns.m16749kq(), "tt_reward_feedback"));
328:             textView.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTVideoLandingPageLink2Activity.9
329:                 @Override // android.view.View.OnClickListener
330:                 public void onClick(View view) {
331:                     TTVideoLandingPageLink2Activity.this.suf();
332:                 }
333:             });
334:         }
335:         this.ysx = (TextView) findViewById(520093714);
336:         this.pms = (vvw) findViewById(mxq.oxe);
337:         this.f17199xp = findViewById(mxq.pfu);
338:         this.f17194ea = findViewById(mxq.yyl);
339:         TextView textView2 = (TextView) findViewById(mxq.f20140jq);
340:         TextView textView3 = (TextView) findViewById(mxq.pms);
341:         com.bytedance.sdk.openadsdk.core.widget.sns snsVar = (com.bytedance.sdk.openadsdk.core.widget.sns) findViewById(mxq.f20179ye);
342:         this.f17198xk = (TextView) findViewById(mxq.f20178xp);
343:         if (this.mxq.qvq() != null && !TextUtils.isEmpty(this.mxq.qvq().m16454kq())) {
344:             C5046oq.m17991oq().m17994kq(this.mxq.qvq(), snsVar, this.mxq);
345:         }
346:         textView2.setText(this.mxq.fsp());
347:         textView3.setText(this.mxq.m16267be());
348:         View viewFindViewById = findViewById(mxq.f20132ea);
349:         viewFindViewById.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTVideoLandingPageLink2Activity.10
350:             @Override // android.view.View.OnClickListener
351:             public void onClick(View view) {
352:                 TTVideoLandingPageLink2Activity tTVideoLandingPageLink2Activity = TTVideoLandingPageLink2Activity.this;
353:                 TTWebsiteActivity.m14541kq(tTVideoLandingPageLink2Activity.csi, tTVideoLandingPageLink2Activity.mxq, tTVideoLandingPageLink2Activity.zfx);
354:             }
355:         });
356:         if (viewFindViewById instanceof PAGLogoView) {
357:             ((PAGLogoView) viewFindViewById).initData(this.mxq);
358:         }
359:         com.bytedance.sdk.component.dgq.rhi rhiVar = ((TTVideoLandingPageActivity) this).f17164kq;
360:         if (rhiVar != null && rhiVar.getWebView() != null) {
361:             wol.m18767kq(this.mxq, ((TTVideoLandingPageActivity) this).f17164kq);
362:         }
363:         if (((TTVideoLandingPageActivity) this).f17164kq.getWebView() != null) {
364:             ((TTVideoLandingPageActivity) this).f17164kq.getWebView().setOnTouchListener(new View.OnTouchListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTVideoLandingPageLink2Activity.11
365:                 @Override // android.view.View.OnTouchListener
366:                 public boolean onTouch(View view, MotionEvent motionEvent) {
493:             try {
494:                 ImageView imageView = new ImageView(this);
495:                 imageView.setLayoutParams(new ViewGroup.LayoutParams(-1, -1));
496:                 imageView.setScaleType(ImageView.ScaleType.FIT_CENTER);
497:                 C5046oq.m17991oq().m17994kq(this.mxq.kiq().get(0), imageView, this.mxq);
498:                 this.vvw.setVisibility(0);
499:                 this.vvw.removeAllViews();
500:                 this.vvw.addView(imageView);
501:                 imageView.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTVideoLandingPageLink2Activity.3
502:                     @Override // android.view.View.OnClickListener
503:                     public void onClick(View view) {
504:                         com.bytedance.sdk.openadsdk.fou.bob.m17751oq(TTVideoLandingPageLink2Activity.this.mxq, "landingpage_split_screen");
505:                     }
506:                 });
507:                 return;
508:             } catch (Exception unused) {
509:                 return;
510:             }
511:         }
512:         super.rhi();
513:         com.bytedance.sdk.openadsdk.core.wki.p204oq.rhi rhiVar = this.suf;
514:         if (rhiVar != null) {
515:             if (rhiVar.getNativeVideoController() != null) {
516:                 this.suf.getNativeVideoController().m17512kq(false);
517:                 this.suf.getNativeVideoController().rhi(false);
518:                 this.vvw.setClickable(true);
587:         com.bytedance.sdk.openadsdk.core.model.uml umlVar = this.mxq;
588:         if (umlVar != null) {
589:             umlVar.vvw(true);
590:         }
591:         TextView textView = this.f17198xk;
592:         if (textView != null) {
593:             textView.setText(fou());
594:             this.f17198xk.setClickable(true);
595:             this.f17198xk.setOnClickListener(this.f17172rz);
596:             this.f17198xk.setOnTouchListener(this.f17172rz);
597:         }
598:     }
599: }
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/activity/TTWebsiteActivity.java

Símbolos: setOnClickListener

```java
167:             rjoVar.addView(rhiVar2);
168:             rjoVar.addView(view);
169:             csiVar.addView(rjoVar);
170:             try {
171:                 com.bytedance.sdk.component.dgq.rhi rhiVar3 = new com.bytedance.sdk.component.dgq.rhi(this, rhi.bob.PRIVACY);
172:                 this.fou = rhiVar3;
173:                 rhiVar3.setBackgroundColor(-1);
174:                 csiVar.addView(this.fou, new ViewGroup.LayoutParams(-1, -1));
175:                 fouVar.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTWebsiteActivity.1
176:                     @Override // android.view.View.OnClickListener
177:                     public void onClick(View view2) {
178:                         boolean zDgq = TTWebsiteActivity.this.fou.dgq();
179:                         TTWebsiteActivity tTWebsiteActivity = TTWebsiteActivity.this;
180:                         if (zDgq) {
181:                             tTWebsiteActivity.fou.m13548nn();
182:                         } else {
183:                             tTWebsiteActivity.finish();
184:                         }
185:                     }
186:                 });
187:                 fouVar2.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTWebsiteActivity.4
188:                     @Override // android.view.View.OnClickListener
189:                     public void onClick(View view2) {
190:                         TTWebsiteActivity.this.finish();
191:                     }
192:                 });
193:                 fouVar2.setVisibility(4);
194:                 fouVar2.setClickable(false);
195:                 if (!TextUtils.isEmpty(str4)) {
196:                     sytVar.setText(str4);
197:                 }
198:                 fouVar3.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTWebsiteActivity.5
199:                     @Override // android.view.View.OnClickListener
200:                     public void onClick(View view2) {
201:                         Intent intent = new Intent("android.intent.action.VIEW");
202:                         String url = TTWebsiteActivity.this.fou.getUrl();
203:                         if (TextUtils.isEmpty(url)) {
204:                             return;
205:                         }
206:                         intent.setData(Uri.parse(url));
207:                         C4191oq.m14308kq(TTWebsiteActivity.this, intent, null);
208:                     }
209:                 });
210:                 fouVar4.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTWebsiteActivity.6
211:                     @Override // android.view.View.OnClickListener
212:                     public void onClick(View view2) {
213:                         if (TTWebsiteActivity.this.bob == null) {
214:                             TTWebsiteActivity.this.bob = new DialogC4401gm(TTWebsiteActivity.this);
215:                             TTWebsiteActivity.this.bob.m14899kq(str, umlVar);
216:                             TTWebsiteActivity.this.bob.setCanceledOnTouchOutside(false);
217:                         }
218:                         TTWebsiteActivity.this.bob.show();
219:                     }
220:                 });
221:                 this.f17214oq = str3;
222:                 if (!TextUtils.isEmpty(str2)) {
223:                     String strEncode = URLEncoder.encode(str2);
224:                     boolean zContains = this.f17214oq.contains("?");
225:                     String str5 = this.f17214oq;
226:                     if (zContains) {
227:                         this.f17214oq = AbstractC15284v.m45427n(str5, "&gdid_encrypted=", strEncode);
362:             final com.bytedance.sdk.openadsdk.core.rhi.rhi rhiVar2 = (com.bytedance.sdk.openadsdk.core.rhi.rhi) findViewById(520093743);
363:             if (rhiVar2 != null) {
364:                 rhiVar2.setProgress(0);
365:                 rhiVar2.setMax(100);
366:             }
367:             ImageView imageView = (ImageView) findViewById(mxq.noa);
368:             this.nze = imageView;
369:             if (imageView != null) {
370:                 imageView.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.TTWebsiteActivity.9
371:                     @Override // android.view.View.OnClickListener
372:                     public void onClick(View view) {
373:                         if (TTWebsiteActivity.this.fou != null) {
374:                             if (TTWebsiteActivity.this.rjo != null) {
375:                                 TTWebsiteActivity.this.rjo.mo17348kq();
376:                             }
377:                             boolean zDgq = TTWebsiteActivity.this.fou.dgq();
378:                             TTWebsiteActivity tTWebsiteActivity = TTWebsiteActivity.this;
379:                             if (zDgq) {
380:                                 tTWebsiteActivity.fou.m13548nn();
381:                             } else {
382:                                 tTWebsiteActivity.finish();
383:                             }
384:                         }
385:                     }
386:                 });
387:             }
388:             ImageView imageView2 = (ImageView) findViewById(mxq.rao);
389:             this.mxq = imageView2;
390:             if (imageView2 != null) {
391:                 imageView2.setOnClickListener(new ViewOnClickListenerC2347c(this, 2));
392:             }
393:             ImageView imageView3 = (ImageView) viewFou.findViewById(520093740);
394:             this.sns = imageView3;
395:             if (imageView3 != null) {
396:                 imageView3.setOnClickListener(new ViewOnClickListenerC3008bb(this, rhiVar2, str, umlVar, 1));
397:             }
398:             try {
399:                 com.bytedance.sdk.component.dgq.rhi rhiVarBob = this.f17213kq.bob();
400:                 this.fou = rhiVarBob;
401:                 this.rjo = new com.bytedance.sdk.openadsdk.core.widget.p202kq.rhi(rhiVarBob.getWebView(), umlVar, this, false).bob();
402:                 this.f17213kq.m14999kq(true);
403:                 if (this.fou.getParent() instanceof ViewGroup) {
404:                     ((ViewGroup) this.fou.getParent()).removeView(this.fou);
405:                 }
406:                 csiVar.addView(this.fou, new ViewGroup.LayoutParams(-1, -1));
407:                 this.f17214oq = str3;
408:                 if (!TextUtils.isEmpty(str2)) {
409:                     String strEncode = URLEncoder.encode(str2);
410:                     boolean zContains = this.f17214oq.contains("?");
411:                     String str5 = this.f17214oq;
412:                     if (zContains) {
413:                         this.f17214oq = AbstractC15284v.m45427n(str5, "&gdid_encrypted=", strEncode);
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/activity/csi.java

Símbolos: setOnClickListener

```java
161:                     csi.this.dgq.zfx.ubx();
162:                     csi.this.dgq.ebt.rhi();
163:                     if (C4701ha.fou(csi.this.dgq.f17708oq) && csi.this.m14574kq(true, true, (Runnable) null)) {
164:                         return;
165:                     }
166:                     csi.this.syw();
167:                 }
168:             };
169:             viewMo15602nn.setOnClickListener(onClickListener);
170:             viewMo15602nn.setTag(viewMo15602nn.getId(), onClickListener);
171:         }
172:         this.dgq.ktb.m15383kq(new InterfaceC4546oq() { // from class: com.bytedance.sdk.openadsdk.activity.csi.2
173:             @Override // com.bytedance.sdk.openadsdk.component.reward.top.InterfaceC4546oq
174:             public void bob(View view) {
175:                 View view2 = viewMo15602nn;
176:                 if (view2 != null) {
177:                     view2.performClick();
178:                 }
179:             }
180: 
181:             @Override // com.bytedance.sdk.openadsdk.component.reward.top.InterfaceC4546oq
182:             public void fou(View view) {
183:                 csi csiVar = csi.this;
184:                 csiVar.m14747oq(csiVar.dgq);
185:             }
186: 
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/activity/fou.java

Símbolos: setOnClickListener

```java
563:             }
564:         });
565:         PAGLogoView pAGLogoViewCreatePAGLogoViewByMaterial = PAGLogoView.createPAGLogoViewByMaterial(activity, umlVar);
566:         this.wcx = pAGLogoViewCreatePAGLogoViewByMaterial;
567:         FrameLayout.LayoutParams layoutParams = new FrameLayout.LayoutParams(-2, -2);
568:         layoutParams.gravity = 83;
569:         layoutParams.leftMargin = bss.m18619oq(activity, 16.0f);
570:         bobVar.addView(pAGLogoViewCreatePAGLogoViewByMaterial, layoutParams);
571:         pAGLogoViewCreatePAGLogoViewByMaterial.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.activity.fou.17
572:             @Override // android.view.View.OnClickListener
573:             public void onClick(View view) {
574:                 Context context = view.getContext();
575:                 uml umlVar2 = umlVar;
576:                 TTWebsiteActivity.m14541kq(context, umlVar2, umlVar2.csi());
577:             }
578:         });
579:         this.fax = C5047kq.m17998kq("draw_feed_item_reuse", 0) == 1;
580:     }
581: 
582:     /* JADX INFO: Access modifiers changed from: private */
583:     public void bob(syt sytVar) {
584:         syt sytVar2 = this.zfx;
585:         if (sytVar != sytVar2) {
586:             return;
587:         }
588:         if (this.yyl) {
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/activity/rhi.java

Símbolos: setOnClickListener

```java
51:                         }
52:                     }
53:                     rhi.this.dgq.fgm.m15242mq();
54:                     rhi.this.dgq.zfx.ubx();
55:                     rhi.this.dgq.ebt.rhi();
56:                     rhi.this.syw();
57:                 }
58:             };
59:             viewMo15602nn.setOnClickListener(onClickListener);
60:             viewMo15602nn.setTag(viewMo15602nn.getId(), onClickListener);
61:         }
62:         this.dgq.ktb.m15383kq(new InterfaceC4546oq() { // from class: com.bytedance.sdk.openadsdk.activity.rhi.2
63:             @Override // com.bytedance.sdk.openadsdk.component.reward.top.InterfaceC4546oq
64:             public void bob(View view) {
65:                 View view2 = viewMo15602nn;
66:                 if (view2 != null) {
67:                     view2.performClick();
68:                 }
69:             }
70: 
71:             @Override // com.bytedance.sdk.openadsdk.component.reward.top.InterfaceC4546oq
72:             public void fou(View view) {
73:                 rhi rhiVar = rhi.this;
74:                 rhiVar.m14747oq(rhiVar.dgq);
75:             }
76: 
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/activity/rjo.java

Símbolos: setOnClickListener

```java
185:                     rjo rjoVar = rjo.this;
186:                     if (zFou) {
187:                         rjoVar.m14733kq(true, true, (Runnable) null);
188:                     } else {
189:                         rjoVar.syw();
190:                     }
191:                 }
192:             };
193:             viewMo15602nn.setOnClickListener(onClickListener);
194:             viewMo15602nn.setTag(viewMo15602nn.getId(), onClickListener);
195:         }
196:         this.dgq.ktb.m15383kq(new InterfaceC4546oq() { // from class: com.bytedance.sdk.openadsdk.activity.rjo.2
197:             @Override // com.bytedance.sdk.openadsdk.component.reward.top.InterfaceC4546oq
198:             public void bob(View view) {
199:                 View view2 = viewMo15602nn;
200:                 if (view2 != null) {
201:                     view2.performClick();
202:                 }
203:             }
204: 
205:             @Override // com.bytedance.sdk.openadsdk.component.reward.top.InterfaceC4546oq
206:             public void fou(View view) {
207:                 rjo rjoVar = rjo.this;
208:                 rjoVar.m14747oq(rjoVar.dgq);
209:             }
210: 
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/api/nativeAd/PAGVideoMediaView.java

Símbolos: setOnClickListener

```java
71:         fou.m18652kq(this, this.fou);
72:     }
73: 
74:     public void setMaterialMeta(uml umlVar) {
75:         this.fou = umlVar;
76:     }
77: 
78:     @Override // android.view.View
79:     public void setOnClickListener(View.OnClickListener onClickListener) {
80:         super.setOnClickListener(onClickListener);
81:         if (onClickListener instanceof C4600kq) {
82:             ((C4600kq) onClickListener).m15709kq((C4600kq.kq) this);
83:         }
84:     }
85: 
86:     @Override // com.bytedance.sdk.openadsdk.api.nativeAd.PAGMediaView
87:     public void setVideoAdListener(final PAGVideoAdListener pAGVideoAdListener) {
88:         C5059kq c5059kq = this.bob;
89:         if (c5059kq == null) {
90:             return;
91:         }
92:         c5059kq.m18034kq(new PAGVideoAdListener() { // from class: com.bytedance.sdk.openadsdk.api.nativeAd.PAGVideoMediaView.1
93:             @Override // com.bytedance.sdk.openadsdk.api.nativeAd.PAGVideoAdListener
94:             public void onVideoAdComplete() {
95:                 PAGVideoAdListener pAGVideoAdListener2 = pAGVideoAdListener;
96:                 if (pAGVideoAdListener2 != null) {
97:                     pAGVideoAdListener2.onVideoAdComplete();
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/bob/csi.java

Símbolos: setOnClickListener

```java
55:             this.rhi.addState(new int[0], gradientDrawable);
56:         }
57:         setBackground(this.rhi);
58:         setSelected(false);
59:         setOrientation(1);
60:         LinearLayout.LayoutParams layoutParams = new LinearLayout.LayoutParams(0, -2);
61:         layoutParams.weight = 1.0f;
62:         setLayoutParams(layoutParams);
63:         setOnClickListener(this);
64:     }
65: 
66:     /* renamed from: oq */
67:     private void m14798oq() {
68:         com.bytedance.sdk.openadsdk.core.rhi.syt sytVar = new com.bytedance.sdk.openadsdk.core.rhi.syt(getContext());
69:         sytVar.setTextSize(this.fou.dgq() ? 40 : 30);
70:         LinearLayout.LayoutParams layoutParams = new LinearLayout.LayoutParams(-2, -2);
71:         layoutParams.gravity = 1;
72:         layoutParams.setMargins(0, bss.m18619oq(getContext(), 12.0f), 0, bss.m18619oq(getContext(), this.fou.dgq() ? 8.0f : 4.0f));
73:         addView(sytVar, layoutParams);
74:         C4381kq c4381kq = new C4381kq(getContext());
75:         c4381kq.setTextSize(this.fou.dgq() ? 17 : 12);
76:         c4381kq.setTextColor(-16777216);
77:         c4381kq.setMaxLines(1);
78:         c4381kq.setSingleLine();
79:         c4381kq.setGravity(17);
80:         LinearLayout.LayoutParams layoutParams2 = new LinearLayout.LayoutParams(-2, -2);
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/bob/dgq.java

Símbolos: setOnClickListener

```java
127:         gradientDrawable.setCornerRadius(iM18619oq3);
128:         gradientDrawable.setColor(Color.parseColor("#F8F8F8"));
129:         this.rhi.setBackground(gradientDrawable);
130:         this.rhi.setText(uml.m14337kq(context, "tt_report_this_ad"));
131:         this.rhi.setTextSize(fou() ? 14 : 12);
132:         Drawable drawableBob = uml.bob(context, "tt_report_ad_arrow");
133:         drawableBob.setBounds(0, 0, iM18619oq2, iM18619oq2);
134:         this.rhi.setCompoundDrawables(null, null, drawableBob, null);
135:         this.rhi.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.bob.dgq.4
136:             @Override // android.view.View.OnClickListener
137:             public void onClick(View view) {
138:                 dgq.this.m14804kq();
139:             }
140:         });
141:         csiVar.addView(this.rhi, layoutParams8);
142:         return csiVar;
143:     }
144: 
145:     private View fou(Context context) {
146:         com.bytedance.sdk.openadsdk.core.rhi.csi csiVar = new com.bytedance.sdk.openadsdk.core.rhi.csi(context);
147:         csiVar.setOrientation(1);
148:         csiVar.setLayoutParams(new LinearLayout.LayoutParams(-1, !fou() ? bss.m18619oq(context, 200.0f) : bss.m18619oq(context, 358.0f)));
149:         TextView textView = new TextView(context);
150:         textView.setText(uml.m14337kq(context, "tt_select_reason"));
151:         textView.setTextSize(fou() ? 23 : 16);
152:         textView.setGravity(1);
171:         this.ubx.setTextColor(Color.rgb(22, 24, 35));
172:         this.ubx.setTextSize(15.0f);
173:         this.ubx.setGravity(8388615);
174:         this.ubx.setVisibility(0);
175:         this.ubx.setPadding(0, bss.m18619oq(context, 15.0f), 0, bss.m18619oq(context, 14.0f));
176:         this.ubx.setEllipsize(TextUtils.TruncateAt.END);
177:         this.ubx.setSingleLine();
178:         this.ubx.setMaxLines(1);
179:         this.ubx.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.bob.dgq.5
180:             @Override // android.view.View.OnClickListener
181:             public void onClick(View view) {
182:                 dgq.this.fou.rhi();
183:             }
184:         });
185:         csiVar.addView(this.ubx, layoutParams2);
186:         csiVar.addView(new ubx(context, Color.argb(128, 0, 0, 0)));
187:         csiVar.setVisibility(8);
188:         return csiVar;
189:     }
190: 
191:     /* renamed from: kq */
192:     private void m14801kq(Context context) {
193:         this.bob = bss.m18619oq(context, 8.0f);
194:         this.f17440oq = bss.m18619oq(context, 20.0f);
195:         int iM18619oq = bss.m18619oq(context, 56.0f);
196:         int iM18619oq2 = bss.m18619oq(context, 30.0f);
213:         setLayoutParams(layoutParams2);
214:         com.bytedance.sdk.openadsdk.core.rhi.fou fouVar = new com.bytedance.sdk.openadsdk.core.rhi.fou(context);
215:         int iM18619oq4 = bss.m18619oq(context, 24.0f);
216:         FrameLayout.LayoutParams layoutParams3 = new FrameLayout.LayoutParams(iM18619oq4, iM18619oq4);
217:         layoutParams3.setMargins(0, iM18619oq3, iM18619oq3, 0);
218:         layoutParams3.gravity = 8388661;
219:         fouVar.setImageDrawable(com.bytedance.sdk.openadsdk.utils.ubx.m18724kq(context, "tt_titlebar_close_seletor"));
220:         addView(fouVar, layoutParams3);
221:         fouVar.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.bob.dgq.1
222:             @Override // android.view.View.OnClickListener
223:             public void onClick(View view2) {
224:                 dgq.this.fou.csi();
225:             }
226:         });
227:         com.bytedance.sdk.openadsdk.core.rhi.fou fouVar2 = new com.bytedance.sdk.openadsdk.core.rhi.fou(context);
228:         this.f17439nn = fouVar2;
229:         fouVar2.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.bob.dgq.2
230:             @Override // android.view.View.OnClickListener
231:             public void onClick(View view2) {
232:                 dgq.this.m14808oq();
233:             }
234:         });
235:         this.f17439nn.setVisibility(8);
236:         FrameLayout.LayoutParams layoutParams4 = new FrameLayout.LayoutParams(iM18619oq4, iM18619oq4);
237:         layoutParams4.setMargins(iM18619oq3, iM18619oq3, 0, 0);
238:         layoutParams4.gravity = 8388659;
239:         Drawable drawableM18724kq = com.bytedance.sdk.openadsdk.utils.ubx.m18724kq(context, "tt_leftbackicon_selector");
240:         drawableM18724kq.setAutoMirrored(true);
241:         this.f17439nn.setImageDrawable(drawableM18724kq);
242:         addView(this.f17439nn, layoutParams4);
243:         com.bytedance.sdk.openadsdk.core.rhi.csi csiVar = new com.bytedance.sdk.openadsdk.core.rhi.csi(context);
244:         FrameLayout.LayoutParams layoutParams5 = new FrameLayout.LayoutParams(-1, -2);
245:         layoutParams5.setMargins(iM18619oq3, iM18619oq, iM18619oq3, iM18619oq3);
246:         csiVar.setOrientation(1);
276:         int i8 = this.bob;
277:         sytVar.setPadding(0, i8, 0, i8);
278:         sytVar.setGravity(17);
279:         sytVar.setBackground(stateListDrawable);
280:         sytVar.setTextColor(-1);
281:         sytVar.setTextSize(16.0f);
282:         sytVar.setText(uml.m14337kq(context, "tt_suggestion_commit"));
283:         sytVar.setEnabled(false);
284:         sytVar.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.bob.dgq.3
285:             @Override // android.view.View.OnClickListener
286:             public void onClick(View view) {
287:                 dgq.this.fou.fou();
288:             }
289:         });
290:         sytVar.setLayoutParams(layoutParams);
291:         return sytVar;
292:     }
293: 
294:     @Override // com.bytedance.sdk.openadsdk.core.rhi.bob, android.view.View
295:     public void setLayoutParams(ViewGroup.LayoutParams layoutParams) {
296:         super.setLayoutParams(layoutParams);
297:         if (layoutParams != null) {
298:             if (this.vvw == 0) {
299:                 bob();
300:             }
301:             layoutParams.width = Math.min(this.vvw, this.wki) - (bss.m18619oq(getContext(), 16.0f) * 2);
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/bob/syt.java

Símbolos: setOnClickListener

```java
146:         int iM18619oq = bss.m18619oq(getContext(), 8.0f);
147:         marginLayoutParams.leftMargin = iM18619oq;
148:         marginLayoutParams.bottomMargin = iM18619oq;
149:         textView.setTextColor(m14842kq());
150:         textView.setText(filterWord.getName());
151:         textView.setPadding(iM18619oq, iM18619oq, iM18619oq, iM18619oq);
152:         textView.setBackground(m14844oq());
153:         textView.setSelected(false);
154:         textView.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.bob.syt.1
155:             @Override // android.view.View.OnClickListener
156:             public void onClick(View view) {
157:                 if (syt.this.f17466kq != null) {
158:                     if (view.isSelected()) {
159:                         syt.this.f17466kq.m14824kq(C4382nn.f17450kq);
160:                         return;
161:                     }
162:                     Object tag = view.getTag();
163:                     if (tag instanceof FilterWord) {
164:                         syt.this.f17466kq.m14824kq((FilterWord) tag);
165:                     }
166:                 }
167:             }
168:         });
169:         textView.setSelected(false);
170:         textView.setLayoutParams(marginLayoutParams);
171:         return textView;
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/bob/vvw.java

Símbolos: setOnClickListener

```java
246:         if (c4382nn != null) {
247:             String strRjo = c4382nn.rjo();
248:             if (!TextUtils.isEmpty(strRjo)) {
249:                 this.bob.setText(strRjo);
250:                 this.fou.setText(String.format(Locale.getDefault(), "%d%s", Integer.valueOf(strRjo.length()), "/200"));
251:             }
252:             this.csi.setEnabled(!TextUtils.isEmpty(strRjo));
253:         }
254:         this.csi.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.bob.vvw.1
255:             @Override // android.view.View.OnClickListener
256:             public void onClick(View view2) {
257:                 String string = vvw.this.bob.getText().toString();
258:                 if (vvw.this.f17470oq != null) {
259:                     vvw.this.f17470oq.mo14791kq(4, C4382nn.f17450kq, string);
260:                 }
261:                 vvw.this.dismiss();
262:             }
263:         });
264:         this.rhi.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.bob.vvw.2
265:             @Override // android.view.View.OnClickListener
266:             public void onClick(View view2) {
267:                 if (vvw.this.f17470oq != null) {
268:                     vvw.this.f17470oq.mo14792oq();
269:                 }
270:                 vvw.this.dismiss();
271:             }
272:         });
273:         this.bob.addTextChangedListener(new TextWatcher() { // from class: com.bytedance.sdk.openadsdk.bob.vvw.3
274:             @Override // android.text.TextWatcher
275:             public void onTextChanged(CharSequence charSequence, int i8, int i11, int i12) {
276:                 com.bytedance.sdk.openadsdk.core.rhi.syt sytVar;
277:                 int iRound = Math.round(charSequence.length());
278:                 vvw.this.fou.setText(AbstractC23310a.m56028h(iRound, "/200"));
279:                 vvw vvwVar = vvw.this;
280:                 boolean z4 = true;
281:                 if (iRound <= 0) {
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/common/C4402kq.java

Símbolos: setOnClickListener

```java
184:                 }
185:                 boolean zM14909oq = C4402kq.m14909oq(mxqVarRhi, c4460kqM14961kq, true, strM14962oq);
186:                 if (!(c4460kqM14961kq.f17694aq instanceof com.bytedance.sdk.openadsdk.activity.csi) || zM14909oq) {
187:                     return;
188:                 }
189:                 sufVar.bob().run();
190:             }
191:         };
192:         viewMo15602nn.setOnClickListener(onClickListener);
193:         viewMo15602nn.setTag(viewMo15602nn.getId(), onClickListener);
194:     }
195: 
196:     /* JADX INFO: Access modifiers changed from: private */
197:     /* renamed from: oq */
198:     public static boolean m14909oq(mxq mxqVar, C4460kq c4460kq, boolean z4, String str) {
199:         if (mxqVar == null) {
200:             return false;
201:         }
202:         if (!mxqVar.m14935kq(C4701ha.bob(c4460kq.f17708oq), z4, null) && (c4460kq.f17694aq instanceof com.bytedance.sdk.openadsdk.activity.csi)) {
203:             return ((com.bytedance.sdk.openadsdk.activity.csi) c4460kq.f17694aq).syt();
204:         }
205:         return true;
206:     }
207: 
208:     /* renamed from: kq */
209:     public static void m14902kq(C4460kq c4460kq, oq oqVar) {
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/common/C4403mq.java

Símbolos: setOnClickListener

```java
162:             this.jhe.setGravity(8388629);
163:             this.uml.setGravity(8388629);
164:             this.ubx.setImageResource(com.bytedance.sdk.component.utils.uml.fou(this.syt, "tt_titlebar_forward"));
165:             this.vvw.setImageResource(com.bytedance.sdk.component.utils.uml.fou(this.syt, "tt_titlebar_backward"));
166:         }
167:         this.f17509nn = (com.bytedance.sdk.openadsdk.core.rhi.rhi) this.rhi.findViewById(com.bytedance.sdk.openadsdk.utils.mxq.hlh);
168:         this.vvw.setVisibility(0);
169:         this.ubx.setVisibility(0);
170:         this.dgq.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.common.mq.1
171:             @Override // android.view.View.OnClickListener
172:             public void onClick(View view) {
173:                 if (C4403mq.this.mxq != null) {
174:                     C4403mq.this.mxq.rjo();
175:                     C4403mq.this.mxq.removeAllViews();
176:                     ViewGroup viewGroup = (ViewGroup) C4403mq.this.mxq.getParent();
177:                     if (viewGroup != null) {
178:                         viewGroup.removeView(C4403mq.this.mxq);
179:                     }
180:                     C4403mq.this.mxq.mxq();
181:                 }
182:                 if (C4403mq.this.syt instanceof Activity) {
183:                     ((Activity) C4403mq.this.syt).finish();
184:                 }
185:             }
186:         });
187:         this.ubx.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.common.mq.3
188:             @Override // android.view.View.OnClickListener
189:             public void onClick(View view) {
190:                 if (C4403mq.this.mxq == null || !C4403mq.this.mxq.dgq()) {
191:                     return;
192:                 }
193:                 if (C4403mq.this.sns != null) {
194:                     C4403mq.this.sns.mo17348kq();
195:                 }
196:                 C4403mq.this.mxq.m13548nn();
197:             }
198:         });
199:         this.vvw.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.common.mq.4
200:             @Override // android.view.View.OnClickListener
201:             public void onClick(View view) {
202:                 if (C4403mq.this.mxq == null || !C4403mq.this.mxq.ubx()) {
203:                     return;
204:                 }
205:                 C4403mq.this.mxq.vvw();
206:             }
207:         });
208:         this.wki.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.common.mq.5
209:             @Override // android.view.View.OnClickListener
210:             public void onClick(View view) {
211:                 C4403mq c4403mq = C4403mq.this;
212:                 c4403mq.m14916kq(c4403mq.csi, view);
213:             }
214:         });
215:         m14926kq(true);
216:         this.ubx.setClickable(false);
217:         this.vvw.setClickable(false);
218:         ImageView imageView = this.ubx;
219:         int color = Color.parseColor("#A8FFFFFF");
220:         PorterDuff.Mode mode = PorterDuff.Mode.ADD;
221:         imageView.setColorFilter(color, mode);
222:         this.vvw.setColorFilter(Color.parseColor("#A8FFFFFF"), mode);
223:         this.fax = this.rhi;
224:     }
225: 
226:     private void syt() {
227:         View view = this.fax;
228:         if (view == null) {
229:             return;
230:         }
231:         view.setOnClickListener(new ViewOnClickListenerC2347c(this, 3));
232:     }
233: 
234:     private boolean ubx() {
235:         return this.syt.getResources().getConfiguration().getLayoutDirection() == 1;
236:     }
237: 
238:     public String bob(String str) {
239:         if (TextUtils.isEmpty(str)) {
240:             return "";
241:         }
242:         try {
243:             String host = Uri.parse(str).getHost();
244:             if (!TextUtils.isEmpty(host)) {
245:                 return host.startsWith("www.") ? host.substring(4) : host;
246:             }
247:         } catch (Exception unused) {
248:         }
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/common/DialogC4401gm.java

Símbolos: setOnClickListener

```java
131:     }
132: 
133:     /* renamed from: oq */
134:     private void m14898oq() {
135:         final String strRhi = wol.rhi();
136:         final String strSyt = wol.syt();
137:         final String str = "Android " + Build.VERSION.RELEASE;
138:         final String str2 = Build.BRAND + " " + Build.MODEL;
139:         this.csi.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.common.gm.1
140:             @Override // android.view.View.OnClickListener
141:             public void onClick(View view) {
142:                 ClipboardManager clipboardManager = (ClipboardManager) DialogC4401gm.this.getContext().getSystemService("clipboard");
143:                 if (clipboardManager != null) {
144:                     StringBuilder sb2 = new StringBuilder();
145:                     String[] strArr = {BuildConfig.VERSION_NAME, strRhi, strSyt, str, str2, DialogC4401gm.this.bob};
146:                     for (int i8 = 0; i8 < DialogC4401gm.f17495oq.length; i8++) {
147:                         sb2.append(DialogC4401gm.f17495oq[i8]);
148:                         sb2.append(": ");
149:                         sb2.append(strArr[i8]);
150:                         sb2.append("\n");
151:                     }
152:                     try {
153:                         clipboardManager.setPrimaryClip(ClipData.newPlainText("pangle sdk build info", sb2));
154:                     } catch (Throwable unused) {
155:                     }
156:                 }
157:             }
158:         });
159:         this.rhi.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.common.gm.2
160:             @Override // android.view.View.OnClickListener
161:             public void onClick(View view) {
162:                 DialogC4401gm.this.fou.setText("loading ...");
163:                 DialogC4401gm.this.cancel();
164:             }
165:         });
166:     }
167: 
168:     @Override // android.app.Dialog
169:     public void onCreate(Bundle bundle) {
170:         super.onCreate(bundle);
171:         setContentView(m14893kq(getContext()), new ViewGroup.LayoutParams(bss.bob(getContext()), (int) (bss.csi(getContext()) * 0.9d)));
172:         m14898oq();
173:         if (getWindow() != null) {
174:             getWindow().setGravity(80);
175:         }
176:     }
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/common/fax.java

Símbolos: setOnClickListener

```java
72:         }
73:     }
74: 
75:     /* renamed from: kq */
76:     private void m14884kq(com.bytedance.sdk.openadsdk.core.rhi.csi csiVar, String str, String str2, View.OnClickListener onClickListener) {
77:         com.bytedance.sdk.openadsdk.core.rhi.csi csiVar2 = new com.bytedance.sdk.openadsdk.core.rhi.csi(this.f17492kq);
78:         csiVar2.setOrientation(0);
79:         csiVar2.setGravity(16);
80:         csiVar2.setOnClickListener(onClickListener);
81:         ImageView imageView = new ImageView(this.f17492kq);
82:         imageView.setImageResource(uml.fou(this.f17492kq, str2));
83:         LinearLayout.LayoutParams layoutParams = new LinearLayout.LayoutParams(m14882kq(20.0f), m14882kq(20.0f));
84:         layoutParams.setMargins(m14882kq(16.0f), m14882kq(0.0f), m14882kq(16.0f), m14882kq(0.0f));
85:         csiVar2.addView(imageView, layoutParams);
86:         com.bytedance.sdk.openadsdk.core.rhi.syt sytVar = new com.bytedance.sdk.openadsdk.core.rhi.syt(this.f17492kq);
87:         sytVar.setText(str);
88:         sytVar.setTextColor(Color.parseColor("#000000"));
89:         sytVar.setTextSize(2, 16.0f);
90:         sytVar.setGravity(8388627);
91:         sytVar.setTypeface(Typeface.defaultFromStyle(0));
92:         csiVar2.addView(sytVar, new LinearLayout.LayoutParams(-2, -2));
93:         ViewGroup.LayoutParams layoutParams2 = new LinearLayout.LayoutParams(-1, m14882kq(52.0f));
94:         if (csiVar.getChildCount() > 0) {
95:             View view = new View(this.f17492kq);
96:             view.setBackgroundColor(Color.parseColor("#1F000000"));
97:             csiVar.addView(view, new LinearLayout.LayoutParams(-1, m14882kq(1.0f)));
128:         sytVar.setTextSize(2, 17.0f);
129:         sytVar.setGravity(17);
130:         sytVar.setTypeface(Typeface.defaultFromStyle(1));
131:         bobVar.addView(sytVar, new FrameLayout.LayoutParams(-1, -1));
132:         ImageView imageView = new ImageView(this.f17492kq);
133:         imageView.setImageResource(uml.fou(this.f17492kq, "tt_titlebar_close_drawable"));
134:         imageView.setPadding(m14882kq(10.0f), m14882kq(10.0f), m14882kq(10.0f), m14882kq(10.0f));
135:         final int i8 = 0;
136:         imageView.setOnClickListener(new View.OnClickListener(this) { // from class: com.bytedance.sdk.openadsdk.common.b
137: 
138:             /* renamed from: c */
139:             public final /* synthetic */ fax f17481c;
140: 
141:             {
142:                 this.f17481c = this;
143:             }
144: 
145:             @Override // android.view.View.OnClickListener
146:             public final void onClick(View view) {
147:                 switch (i8) {
148:                     case 0:
149:                         this.f17481c.rhi(view);
150:                         break;
151:                     case 1:
152:                         this.f17481c.csi(view);
153:                         break;
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/common/sns.java

Símbolos: setOnClickListener

```java
60:     private void fou() {
61:         this.rjo.m14829kq(this.f17536oq.jnr());
62:         this.rjo.m14828kq(this);
63:     }
64: 
65:     /* renamed from: kq */
66:     private void m14958kq(Context context, AttributeSet attributeSet) {
67:         setClickable(true);
68:         setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.common.sns.1
69:             @Override // android.view.View.OnClickListener
70:             public void onClick(View view) {
71:                 C4382nn c4382nn = sns.this.rjo;
72:                 sns snsVar = sns.this;
73:                 if (c4382nn != null) {
74:                     snsVar.rjo.csi();
75:                 } else {
76:                     snsVar.m14960oq();
77:                 }
78:             }
79:         });
80:         setBackgroundColor(Color.parseColor("#80000000"));
81:         this.f17535kq = new com.bytedance.sdk.openadsdk.bob.dgq(context, this.rjo);
82:         FrameLayout.LayoutParams layoutParams = new FrameLayout.LayoutParams(-1, -2);
83:         layoutParams.gravity = 17;
84:         layoutParams.leftMargin = bss.m18619oq(getContext(), 20.0f);
85:         layoutParams.rightMargin = bss.m18619oq(getContext(), 20.0f);
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/component/bob.java

Símbolos: setOnClickListener

```java
292:         window.setBackgroundDrawable(new ColorDrawable(Color.parseColor("#1E1E1E")));
293:     }
294: 
295:     public void rhi() {
296:         View view = this.dgq;
297:         if (view == null || this.f17559nn == null) {
298:             return;
299:         }
300:         view.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.component.bob.4
301:             @Override // android.view.View.OnClickListener
302:             public void onClick(View view2) {
303:                 C4438kq c4438kq = bob.this.csi;
304:                 if (c4438kq != null) {
305:                     c4438kq.mo14413oq(view2);
306:                 }
307:             }
308:         });
309:         this.f17559nn.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.component.bob.5
310:             @Override // android.view.View.OnClickListener
311:             public void onClick(View view2) {
312:                 C4438kq c4438kq = bob.this.csi;
313:                 if (c4438kq != null) {
314:                     c4438kq.mo14410kq(view2);
315:                 }
316:             }
317:         });
318:     }
319: 
320:     public com.bytedance.sdk.openadsdk.component.syt.bob rjo() {
321:         return this.f17558nb;
322:     }
323: 
324:     public void csi() {
325:     }
326: 
361: 
362:     /* renamed from: kq */
363:     public JSONObject mo15006kq(JSONObject jSONObject) {
364:         return null;
365:     }
366: 
367:     /* renamed from: kq */
368:     public void mo15007kq() {
369:         this.nze.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.component.bob.2
370:             @Override // android.view.View.OnClickListener
371:             public void onClick(View view) {
372:                 try {
373:                     bob bobVar = bob.this;
374:                     TTWebsiteActivity.m14541kq(bobVar.f17556kq, bobVar.f17560oq, "open_ad");
375:                 } catch (Throwable th2) {
376:                     fax.bob("AppOpenAdNativeManager", th2.getMessage());
377:                 }
378:             }
379:         });
380:         rhi();
381:         if (this.f17560oq.m16379rn()) {
382:             return;
383:         }
384:         C4439kq c4439kqM15072kq = C4440oq.m15072kq(this.f17560oq, this.f17556kq, this.vvw);
385:         c4439kqM15072kq.m15722kq(new C4601oq.kq() { // from class: com.bytedance.sdk.openadsdk.component.bob.3
386:             @Override // com.bytedance.sdk.openadsdk.core.bob.C4601oq.kq
387:             /* renamed from: kq */
388:             public void mo15016kq(View view, int i8) {
389:                 bob.this.csi.csi();
390:             }
391:         });
392:         c4439kqM15072kq.m15709kq(this.f17558nb);
393:         if (this.f17560oq.m16276ea() == 1) {
394:             this.wki.setOnClickListener(c4439kqM15072kq);
395:             this.wki.setOnTouchListener(c4439kqM15072kq);
396:         }
397:         this.mxq.setOnClickListener(c4439kqM15072kq);
398:         this.mxq.setOnTouchListener(c4439kqM15072kq);
399:     }
400: 
401:     /* renamed from: kq */
402:     public boolean m15013kq(FrameLayout frameLayout) {
403:         com.bytedance.sdk.openadsdk.component.syt.bob bobVar = new com.bytedance.sdk.openadsdk.component.syt.bob(this.f17556kq);
404:         this.f17558nb = bobVar;
405:         return bobVar.m15690kq(frameLayout, this.csi, this.f17560oq);
406:     }
407: 
408:     /* JADX INFO: Access modifiers changed from: private */
409:     /* renamed from: kq */
410:     public void m15003kq(Object obj) {
411:         try {
412:             if (obj instanceof Bitmap) {
413:                 this.sns.setImageDrawable(new BitmapDrawable(com.bytedance.sdk.openadsdk.core.sns.m16749kq().getResources(), (Bitmap) obj));
414:             }
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/component/dgq/syt.java

Símbolos: setOnClickListener

```java
64:                         layoutParams.height = bss.m18619oq(userInfo.getContext(), 107.0f);
65:                     } else {
66:                         layoutParams.height = bss.m18619oq(userInfo.getContext(), 60.0f);
67:                     }
68:                     userInfo.setLayoutParams(layoutParams);
69:                 }
70:             }
71:             if (userInfo != null) {
72:                 userInfo.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.component.dgq.syt.1
73:                     @Override // android.view.View.OnClickListener
74:                     public void onClick(View view) {
75:                     }
76:                 });
77:             }
78:         }
79:     }
80: 
81:     /* renamed from: oq */
82:     public void m15053oq() {
83:         if (f17601kq) {
84:             return;
85:         }
86:         try {
87:             int iDgq = dgq.m15760oq().dgq();
88:             if (iDgq != 0) {
89:                 f17602oq = com.bytedance.sdk.openadsdk.core.sns.m16749kq().getResources().getDrawable(iDgq);
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/component/reward/p184kq/mxq.java

Símbolos: setOnClickListener

```java
591:         umlVar.m16270bz();
592:         if (umlVar.m16270bz() || !wol.syt(C4701ha.m16134kq(umlVar))) {
593:             return;
594:         }
595:         View viewMo15602nn = this.f17723ha.f17717xn.mo15602nn();
596:         View.OnClickListener onClickListener = (View.OnClickListener) viewMo15602nn.getTag(viewMo15602nn.getId());
597:         if (onClickListener != null) {
598:             C4473kq c4473kq = new C4473kq(this.f17723ha, viewMo15602nn, onClickListener);
599:             viewMo15602nn.setOnClickListener(c4473kq);
600:             viewMo15602nn.setOnTouchListener(c4473kq);
601:         }
602:     }
603: 
604:     public void bob(boolean z4) {
605:         m15247oq(this.f17725kq, z4);
606:     }
607: 
608:     public void csi(boolean z4) {
609:         if (this.f17725kq == null || this.f17723ha.yyl.isFinishing()) {
610:             return;
611:         }
612:         try {
613:             JSONObject jSONObject = new JSONObject();
614:             jSONObject.put("endcard_mute", z4);
615:             this.f17725kq.mo17258kq("volumeChange", jSONObject);
616:         } catch (Exception unused) {
1006:         /* renamed from: kq */
1007:         public void mo14495kq(View view, float f5, float f11, float f12, float f13, SparseArray<bob.C4599kq> sparseArray, boolean z4) {
1008:             if (!this.f17760kq.f17708oq.m16270bz()) {
1009:                 super.mo14495kq(view, f5, f11, f12, f13, sparseArray, z4);
1010:                 this.f17760kq.wol.mo14463xn();
1011:             } else {
1012:                 this.bob.onClick(view);
1013:                 this.f17761oq.setOnTouchListener(null);
1014:                 this.f17761oq.setOnClickListener(this.bob);
1015:             }
1016:         }
1017: 
1018:         @Override // com.bytedance.sdk.openadsdk.core.bob.C4601oq.kq
1019:         /* renamed from: kq */
1020:         public void mo15016kq(View view, int i8) {
1021:             this.f17761oq.setOnTouchListener(null);
1022:             this.f17761oq.setOnClickListener(this.bob);
1023:         }
1024:     }
1025: 
1026:     /* renamed from: oq */
1027:     public void m15248oq(boolean z4) {
1028:         m15235kq(this.f17725kq, z4);
1029:     }
1030: 
1031:     /* renamed from: oq */
1032:     public void m15247oq(C4891wf c4891wf, boolean z4) throws JSONException {
1033:         try {
1034:             JSONObject jSONObject = new JSONObject();
1035:             jSONObject.put("viewStatus", z4 ? 1 : 0);
1036:             c4891wf.mo17258kq("viewableChange", jSONObject);
1037:         } catch (Exception unused) {
1038:         }
1039:     }
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/component/reward/p184kq/sns.java

Símbolos: setOnClickListener

```java
291:         } else {
292:             iCsi = (int) Math.ceil(r5 / r4);
293:         }
294:         FrameLayout.LayoutParams layoutParams = (FrameLayout.LayoutParams) this.fou.getLayoutParams();
295:         layoutParams.width = iBob;
296:         layoutParams.height = iCsi;
297:         layoutParams.gravity = 17;
298:         this.fou.setLayoutParams(layoutParams);
299:         this.fou.setOnClickListener(this.rhi);
300:         this.fou.setOnTouchListener(this.rhi);
301:     }
302: 
303:     /* renamed from: kq */
304:     public boolean m15348kq(nze nzeVar) {
305:         bob bobVarBob;
306:         if (!this.csi) {
307:             return false;
308:         }
309:         if (this.fou != null && this.rjo.get()) {
310:             this.fou.setVisibility(0);
311:         } else {
312:             rhi rhiVar = this.bob;
313:             if (rhiVar != null) {
314:                 rhiVar.setVisibility(0);
315:                 if (this.bob.getWebView() != null) {
316:                     this.bob.getWebView().setOnTouchListener(this.rhi);
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/component/reward/p184kq/suf.java

Símbolos: setOnClickListener

```java
48:             if (C4701ha.bob(this.f17811oq)) {
49:                 return;
50:             }
51:             rjo rjoVar = new rjo(this.bob);
52:             this.rhi = rjoVar;
53:             this.f17810kq = rjoVar.getLoadingProgressBar();
54:             com.bytedance.sdk.openadsdk.core.rhi.syt downloadButton = this.rhi.getDownloadButton();
55:             if (downloadButton != null) {
56:                 downloadButton.setOnClickListener(this.csi.ebt.csi());
57:             }
58:             this.rhi.m17365kq(this.f17811oq, this.fou);
59:         } catch (Throwable unused) {
60:         }
61:     }
62: 
63:     /* renamed from: oq */
64:     public void m15351oq() {
65:         ValueAnimator valueAnimatorOfInt = ValueAnimator.ofInt(1, 80);
66:         valueAnimatorOfInt.setDuration(2000L);
67:         valueAnimatorOfInt.addUpdateListener(new ValueAnimator.AnimatorUpdateListener() { // from class: com.bytedance.sdk.openadsdk.component.reward.kq.suf.1
68:             @Override // android.animation.ValueAnimator.AnimatorUpdateListener
69:             public void onAnimationUpdate(ValueAnimator valueAnimator) {
70:                 int iIntValue = ((Integer) valueAnimator.getAnimatedValue()).intValue();
71:                 syt sytVar = suf.this.f17810kq;
72:                 if (sytVar != null) {
73:                     sytVar.setProgress(iIntValue);
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/component/reward/p185oq/rjo.java

Símbolos: setOnClickListener

```java
192:             map.put("click_scence", 1);
193:             c4600kq.m15727kq(map);
194:         }
195:         Activity activity2 = this.f17876kq.yyl;
196:         if (activity2 != null) {
197:             c4600kq.m15719kq(activity2);
198:         }
199:         view.setOnTouchListener(c4600kq);
200:         view.setOnClickListener(c4600kq);
201:     }
202: 
203:     @Override // com.bytedance.sdk.openadsdk.component.reward.p185oq.AbstractC4519oq
204:     /* renamed from: kq */
205:     public void mo15458kq(FrameLayout frameLayout) {
206:         try {
207:             ibd();
208:             m15489oq(this.f17878oq);
209:             frameLayout.addView(this.suf);
210:         } catch (Exception e11) {
211:             Log.e("TTAD.RFTI", "bindAd: ", e11);
212:         }
213:     }
214: 
215:     /* renamed from: kq */
216:     private void m15487kq(ImageView imageView) {
217:         List<wcx> listKiq;
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/component/reward/top/TopLayoutDislike2.java

Símbolos: setOnClickListener

```java
69:         fouVar.setScaleType(ImageView.ScaleType.CENTER);
70:         fouVar.setBackground(com.bytedance.sdk.openadsdk.core.widget.fou.m17291kq());
71:         return fouVar;
72:     }
73: 
74:     private void initListener() {
75:         View view = this.mImgDislike;
76:         if (view != null) {
77:             view.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.component.reward.top.TopLayoutDislike2.1
78:                 @Override // android.view.View.OnClickListener
79:                 public void onClick(View view2) {
80:                     if (TopLayoutDislike2.this.mTopListener != null) {
81:                         TopLayoutDislike2.this.mTopListener.mo14467oq(view2);
82:                     }
83:                 }
84:             });
85:         }
86:         ImageView imageView = this.mImgSound;
87:         if (imageView != null) {
88:             imageView.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.component.reward.top.TopLayoutDislike2.2
89:                 @Override // android.view.View.OnClickListener
90:                 public void onClick(View view2) {
91:                     Drawable drawableM18724kq;
92:                     TopLayoutDislike2.this.mIsSoundMute = !r0.mIsSoundMute;
93:                     ImageView imageView2 = TopLayoutDislike2.this.mSkipIV;
94:                     TopLayoutDislike2 topLayoutDislike2 = TopLayoutDislike2.this;
95:                     if (imageView2 != null) {
96:                         boolean z4 = topLayoutDislike2.mIsSoundMute;
97:                         TopLayoutDislike2 topLayoutDislike22 = TopLayoutDislike2.this;
98:                         drawableM18724kq = z4 ? uml.bob(topLayoutDislike22.getContext(), "tt_reward_full_mute") : uml.bob(topLayoutDislike22.getContext(), "tt_reward_full_unmute");
99:                     } else {
100:                         boolean z11 = topLayoutDislike2.mIsSoundMute;
101:                         TopLayoutDislike2 topLayoutDislike23 = TopLayoutDislike2.this;
102:                         drawableM18724kq = z11 ? ubx.m18724kq(topLayoutDislike23.getContext(), "tt_mute_wrapper") : ubx.m18724kq(topLayoutDislike23.getContext(), "tt_unmute_wrapper");
103:                     }
104:                     TopLayoutDislike2.this.mImgSound.setImageDrawable(drawableM18724kq);
105:                     if (TopLayoutDislike2.this.mImgSound.getDrawable() != null) {
110:                         TopLayoutDislike2.this.mTopListener.mo14466kq(view2, tag instanceof String ? tag.toString() : "nativeClick");
111:                     }
112:                     TopLayoutDislike2.this.mImgSound.setTag(TopLayoutDislike2.this.mImgSound.getId(), null);
113:                 }
114:             });
115:         }
116:         ImageView imageView2 = this.mSkipIV;
117:         if (imageView2 != null) {
118:             imageView2.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.component.reward.top.TopLayoutDislike2.3
119:                 @Override // android.view.View.OnClickListener
120:                 public void onClick(View view2) {
121:                     if (TopLayoutDislike2.this.mTopListener != null) {
122:                         TopLayoutDislike2.this.mTopListener.mo14465kq(view2);
123:                     }
124:                 }
125:             });
126:         } else {
127:             TextView textView = this.mTextViewCountDown;
128:             if (textView != null) {
129:                 textView.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.component.reward.top.TopLayoutDislike2.4
130:                     @Override // android.view.View.OnClickListener
131:                     public void onClick(View view2) {
132:                         if (TopLayoutDislike2.this.mTopListener != null) {
133:                             TopLayoutDislike2.this.mTopListener.mo14465kq(view2);
134:                         }
135:                     }
136:                 });
137:             }
138:         }
139:         fou fouVar = this.mCloseBtn;
140:         if (fouVar != null) {
141:             fouVar.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.component.reward.top.TopLayoutDislike2.5
142:                 @Override // android.view.View.OnClickListener
143:                 public void onClick(View view2) {
144:                     if (TopLayoutDislike2.this.mTopListener != null) {
145:                         TopLayoutDislike2.this.mTopListener.bob(view2);
146:                     }
147:                 }
148:             });
149:         }
150:         csi csiVar = this.mPlayableNextAd;
151:         if (csiVar != null) {
152:             csiVar.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.component.reward.top.TopLayoutDislike2.6
153:                 @Override // android.view.View.OnClickListener
154:                 public void onClick(View view2) {
155:                     if (TopLayoutDislike2.this.mTopListener != null) {
156:                         TopLayoutDislike2.this.mTopListener.fou(view2);
157:                     }
158:                 }
159:             });
160:         }
161:     }
162: 
163:     private void initProgressBar(com.bytedance.sdk.openadsdk.core.model.uml umlVar) {
164:         C4710ou c4710ouVvw;
165:         C4710ou.oq oqVarSns;
166:         if (umlVar == null || umlVar.fou() == null || umlVar.fou().vvw() == null || (c4710ouVvw = umlVar.fou().vvw()) == null || c4710ouVvw.sns() == null || (oqVarSns = c4710ouVvw.sns()) == null) {
167:             return;
168:         }
169:         if (!TextUtils.isEmpty(oqVarSns.m16214oq())) {
441:                 c4814kq.setVisibility(8);
442:                 this.mSkipIV.setVisibility(8);
443:                 return;
444:             }
445:             c4814kq.setVisibility(0);
446:             this.mProgressRing.setAnimationDuration(1000);
447:             this.mProgressRing.setProgress(i8);
448:             this.mProgressRing.setClickable(false);
449:             this.mProgressRing.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.component.reward.top.TopLayoutDislike2.7
450:                 @Override // android.view.View.OnClickListener
451:                 public void onClick(View view) {
452:                 }
453:             });
454:             ImageView imageView = this.mSkipIV;
455:             if (imageView != null) {
456:                 imageView.setVisibility(0);
457:                 return;
458:             }
459:             return;
460:         }
461:         if (i11 == 2) {
462:             this.mTextViewCountDown.setVisibility(8);
463:             C4814kq c4814kq2 = this.mProgressBar;
464:             if (i8 < 0) {
465:                 c4814kq2.setVisibility(8);
466:                 this.mSkipIV.setVisibility(8);
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/component/reward/view/RFEndCardBackUpLayout.java

Símbolos: setOnClickListener

```java
102:             boolean zIsEmpty2 = TextUtils.isEmpty(strM16283gg);
103:             com.bytedance.sdk.openadsdk.core.rhi.syt sytVar2 = this.tvDesc;
104:             if (zIsEmpty2) {
105:                 sytVar2.setVisibility(8);
106:             } else {
107:                 sytVar2.setText(strM16283gg);
108:             }
109:         }
110:         this.adLogo.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.component.reward.view.RFEndCardBackUpLayout.1
111:             @Override // android.view.View.OnClickListener
112:             public void onClick(View view) {
113:                 try {
114:                     TTWebsiteActivity.m14541kq(RFEndCardBackUpLayout.this.adContext.yyl, RFEndCardBackUpLayout.this.adContext.f17708oq, RFEndCardBackUpLayout.this.adContext.csi);
115:                 } catch (Throwable unused) {
116:                 }
117:             }
118:         });
119:     }
120: 
121:     private void initOneSlotMultipleAdsLayout() {
122:         Context context = getContext();
123:         setBackgroundColor(Color.parseColor("#C2FFFFFF"));
124:         com.bytedance.sdk.openadsdk.core.rhi.csi csiVar = new com.bytedance.sdk.openadsdk.core.rhi.csi(context);
125:         csiVar.setOrientation(1);
126:         FrameLayout.LayoutParams layoutParams = new FrameLayout.LayoutParams(-1, -2);
127:         layoutParams.setMargins(bss.m18619oq(context, 16.0f), 0, bss.m18619oq(context, 16.0f), 0);
136:             initOneSlotMultipleAdsLayoutForTwoAdVertical(csiVar);
137:         } else {
138:             initOneSlotMultipleAdsLayoutForThreeAdVertical(csiVar);
139:         }
140:         C4460kq c4460kq = this.adContext;
141:         View viewCreatePAGLogoViewByMaterial = PAGLogoView.createPAGLogoViewByMaterial(c4460kq.yyl, c4460kq.f17708oq);
142:         viewCreatePAGLogoViewByMaterial.setId(520093757);
143:         csiVar.addView(viewCreatePAGLogoViewByMaterial);
144:         viewCreatePAGLogoViewByMaterial.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.component.reward.view.RFEndCardBackUpLayout.2
145:             @Override // android.view.View.OnClickListener
146:             public void onClick(View view) {
147:                 TTWebsiteActivity.m14541kq(RFEndCardBackUpLayout.this.adContext.yyl, RFEndCardBackUpLayout.this.adContext.f17708oq, RFEndCardBackUpLayout.this.adContext.csi);
148:             }
149:         });
150:     }
151: 
152:     private void initOneSlotMultipleAdsLayoutForThreeAdVertical(com.bytedance.sdk.openadsdk.core.rhi.csi csiVar) {
153:         uml umlVar = this.adContext.f17708oq;
154:         if (umlVar != null) {
155:             List<uml> listFou = umlVar.fou().fou();
156:             for (int i8 = 0; i8 < listFou.size() && i8 < 3; i8++) {
157:                 initSingleCardInThreeCardStyle(csiVar, listFou.get(i8), i8);
158:             }
159:         }
160:     }
161: 
499:             try {
500:                 JSONObject jSONObject = new JSONObject();
501:                 jSONObject.put("ad_show_order", i11);
502:                 map.put("pag_json_data", jSONObject.toString());
503:             } catch (Throwable unused) {
504:             }
505:             csiVarM15271kq.m15727kq(map);
506:         }
507:         sytVar.setOnClickListener(csiVarM15271kq);
508:         sytVar.setOnTouchListener(csiVarM15271kq);
509:         CharSequence charSequenceJqv = umlVar.jqv();
510:         if (TextUtils.isEmpty(charSequenceJqv)) {
511:             return;
512:         }
513:         sytVar.setText(charSequenceJqv);
514:     }
515: 
516:     public void init(C4460kq c4460kq) {
517:         this.adContext = c4460kq;
518:         if (c4460kq.f17708oq.bns()) {
519:             initViews();
520:         }
521:     }
522: 
523:     public void setShownAdCount(int i8) {
524:         this.shownAdCount = i8;
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/component/reward/view/fou.java

Símbolos: setOnClickListener

```java
151:             textView3.setText(m15568kq(umlVar));
152:         }
153:         if (this.bob != null) {
154:             String strUml = C4701ha.uml(this.syt.f17708oq);
155:             if (TextUtils.isEmpty(strUml)) {
156:                 strUml = "Play now";
157:             }
158:             this.bob.setText(strUml);
159:             this.bob.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.component.reward.view.fou.2
160:                 @Override // android.view.View.OnClickListener
161:                 public void onClick(View view) {
162:                     if (fou.this.syt != null) {
163:                         C4517oq.m15454kq(fou.this.syt);
164:                     }
165:                 }
166:             });
167:         }
168:         mxq mxqVar = this.f17944kq;
169:         if (mxqVar != null) {
170:             bss.m18609kq((TextView) null, mxqVar, umlVar);
171:         }
172:         if (this.syt.oxe == 2 && umlVar.m16397vd() == 1) {
173:             LinearLayout.LayoutParams layoutParams = (LinearLayout.LayoutParams) this.f17945oq.getLayoutParams();
174:             layoutParams.height = bss.m18619oq(this.syt.bss, 55.0f);
175:             layoutParams.topMargin = bss.m18619oq(this.syt.bss, 20.0f);
176:             this.f17945oq.setLayoutParams(layoutParams);
355:         final uml umlVar = this.syt.f17708oq;
356:         if (umlVar.evn() == null) {
357:             return;
358:         }
359:         if (umlVar.m16397vd() != 5 && this.f17945oq != null) {
360:             boolean z4 = umlVar.evn().csi;
361:             TextView textView = this.f17945oq;
362:             if (z4) {
363:                 textView.setOnClickListener(csiVarCsi);
364:                 this.f17945oq.setOnTouchListener(csiVarCsi);
365:             } else {
366:                 textView.setOnClickListener(c4601oqFou);
367:             }
368:         }
369:         if (umlVar.m16397vd() == 1) {
370:             if (!umlVar.evn().f18393kq) {
371:                 bss.m18605kq((View) this, (View.OnClickListener) c4601oqFou, "TTBaseVideoActivity#mRlDownloadBar");
372:                 this.csi.setOnClickListener(c4601oqFou);
373:                 this.f17944kq.setOnClickListener(c4601oqFou);
374:                 this.fou.setOnClickListener(c4601oqFou);
375:                 return;
376:             }
377:             bss.m18605kq((View) this, (View.OnClickListener) csiVarCsi, "TTBaseVideoActivity#mRlDownloadBar");
378:             bss.m18606kq((View) this, (View.OnTouchListener) csiVarCsi, "TTBaseVideoActivity#mRlDownloadBar");
379:             this.csi.setOnClickListener(csiVarCsi);
380:             this.csi.setOnTouchListener(csiVarCsi);
381:             this.f17944kq.setOnClickListener(csiVarCsi);
382:             this.f17944kq.setOnTouchListener(csiVarCsi);
383:             this.fou.setOnClickListener(csiVarCsi);
384:             this.fou.setOnTouchListener(csiVarCsi);
385:             return;
386:         }
387:         if (umlVar.m16397vd() != 5) {
388:             if (!umlVar.evn().bob) {
389:                 bss.m18605kq((View) this, (View.OnClickListener) c4601oqFou, "TTBaseVideoActivity#mRlDownloadBar");
390:                 return;
391:             } else {
392:                 bss.m18605kq((View) this, (View.OnClickListener) csiVarCsi, "TTBaseVideoActivity#mRlDownloadBar");
393:                 bss.m18606kq((View) this, (View.OnTouchListener) csiVarCsi, "TTBaseVideoActivity#mRlDownloadBar");
394:                 return;
395:             }
396:         }
397:         String str = "VAST_ICON";
398:         if (!umlVar.evn().csi) {
399:             View.OnClickListener onClickListener = new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.component.reward.view.fou.5
400:                 @Override // android.view.View.OnClickListener
412:                             return;
413:                         }
414:                         umlVar.m16291hw().m17103oq().m17033kq(fou.this.syt.f17703mq.vvw());
415:                     }
416:                 }
417:             };
418:             TextView textView2 = this.f17945oq;
419:             if (textView2 != null) {
420:                 textView2.setOnClickListener(onClickListener);
421:             }
422:             TextView textView3 = this.csi;
423:             if (textView3 != null && !TextUtils.isEmpty(textView3.getText())) {
424:                 this.csi.setOnClickListener(onClickListener);
425:             }
426:             sns snsVar = this.fou;
427:             if (snsVar != null) {
428:                 snsVar.setTag(570425345, "VAST_ICON");
429:                 this.fou.setOnClickListener(c4601oqFou);
430:                 return;
431:             }
432:             return;
433:         }
434:         com.bytedance.sdk.openadsdk.core.bob.rjo rjoVar = new com.bytedance.sdk.openadsdk.core.bob.rjo("VAST_ACTION_BUTTON", umlVar.m16291hw(), csiVarCsi) { // from class: com.bytedance.sdk.openadsdk.component.reward.view.fou.3
435:         };
436:         com.bytedance.sdk.openadsdk.core.bob.rjo rjoVar2 = new com.bytedance.sdk.openadsdk.core.bob.rjo(str, umlVar.m16291hw(), csiVarCsi) { // from class: com.bytedance.sdk.openadsdk.component.reward.view.fou.4
437:         };
438:         TextView textView4 = this.f17945oq;
439:         if (textView4 != null) {
440:             textView4.setOnClickListener(rjoVar);
441:             this.f17945oq.setOnTouchListener(rjoVar);
442:         }
443:         sns snsVar2 = this.fou;
444:         if (snsVar2 != null) {
445:             snsVar2.setOnClickListener(rjoVar2);
446:             this.fou.setOnTouchListener(rjoVar2);
447:         }
448:         TextView textView5 = this.csi;
449:         if (textView5 == null || TextUtils.isEmpty(textView5.getText())) {
450:             return;
451:         }
452:         this.csi.setOnClickListener(rjoVar);
453:         this.csi.setOnTouchListener(rjoVar);
454:     }
455: 
456:     @Override // android.view.View
457:     public void setVisibility(int i8) {
458:         super.setVisibility(i8);
459:         if (i8 != 0 || this.rjo) {
460:             return;
461:         }
462:         fou();
463:     }
464: 
465:     /* compiled from: r8-map-id-861751c5f80e8ec6d9dbb734131bd5b0e4376fce1934f3571fef7c4ec00f9b61 */
466:     /* renamed from: com.bytedance.sdk.openadsdk.component.reward.view.fou$kq */
467:     public static class C4558kq implements com.bytedance.sdk.component.csi.mxq {
468:         private final String bob;
469:         private final WeakReference<ImageView> fou;
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/component/reward/view/ubx.java

Símbolos: setOnClickListener

```java
173:             if (this.fou.evn() != null && (view2 = this.rjo) != null) {
174:                 bss.m18603kq(view2, 0);
175:                 RelativeLayout.LayoutParams layoutParams = (RelativeLayout.LayoutParams) this.rjo.getLayoutParams();
176:                 layoutParams.height = this.wki;
177:                 this.rjo.setLayoutParams(layoutParams);
178:                 boolean z4 = this.fou.evn().f18394oq;
179:                 View view3 = this.rjo;
180:                 if (z4) {
181:                     view3.setOnClickListener(bobVar);
182:                     this.rjo.setOnTouchListener(onTouchListener);
183:                 } else {
184:                     view3.setOnClickListener(onClickListener);
185:                 }
186:             }
187:             if (this.fou.evn() != null && (view = this.syt) != null) {
188:                 bss.m18603kq(view, 0);
189:                 RelativeLayout.LayoutParams layoutParams2 = (RelativeLayout.LayoutParams) this.syt.getLayoutParams();
190:                 layoutParams2.height = this.wki;
191:                 this.syt.setLayoutParams(layoutParams2);
192:                 boolean z11 = this.fou.evn().fou;
193:                 View view4 = this.syt;
194:                 if (z11) {
195:                     view4.setOnClickListener(bobVar);
196:                     this.syt.setOnTouchListener(onTouchListener);
197:                 } else {
198:                     view4.setOnClickListener(onClickListener);
199:                 }
200:             }
201:         }
202:         PAGLogoView pAGLogoView = this.dgq;
203:         if (pAGLogoView != null) {
204:             pAGLogoView.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.component.reward.view.ubx.1
205:                 @Override // android.view.View.OnClickListener
206:                 public void onClick(View view5) {
207:                     try {
208:                         ubx ubxVar = ubx.this;
209:                         TTWebsiteActivity.m14541kq(ubxVar.f17974oq, ubxVar.fou, ubxVar.f17970gm);
210:                     } catch (Throwable th2) {
211:                         com.bytedance.sdk.component.utils.fax.bob("TTAD.RFullVideoLayout", th2.getMessage());
212:                     }
213:                 }
214:             });
215:         }
216:         ImageView imageView = this.f17973nn;
217:         if (imageView != null) {
218:             imageView.setClickable(true);
219:             C5046oq.m17991oq().m17993kq((int) bss.m18594kq(sns.m16749kq(), 14.0f, true), this.f17973nn, this.bob.f17708oq);
220:         }
221:     }
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/core/dgq/AbstractC4622kq.java

Símbolos: setOnClickListener

```java
121:             c4601oq = new C4600kq(context, umlVar, str, wol.m18756kq(str));
122:         } else {
123:             Context context2 = this.f18146oq;
124:             com.bytedance.sdk.openadsdk.core.model.uml umlVar2 = this.bob;
125:             String str2 = this.rhi;
126:             c4601oq = new C4601oq(context2, umlVar2, str2, wol.m18756kq(str2));
127:         }
128:         view.setOnTouchListener(c4601oq);
129:         view.setOnClickListener(c4601oq);
130:         c4601oq.m15723kq(new InterfaceC4629oq() { // from class: com.bytedance.sdk.openadsdk.core.dgq.kq.1
131:             @Override // com.bytedance.sdk.openadsdk.core.dgq.InterfaceC4629oq
132:             /* renamed from: kq */
133:             public void mo15851kq(View view2, int i8, com.bytedance.sdk.openadsdk.core.model.mxq mxqVar) {
134:                 AbstractC4622kq.this.mo15039kq(view2, i8, mxqVar);
135:             }
136:         });
137:     }
138: 
139:     public void setDislikeInner(InterfaceC4669ha interfaceC4669ha) {
140:         if (interfaceC4669ha instanceof com.bytedance.sdk.openadsdk.bob.bob) {
141:             this.fou = (com.bytedance.sdk.openadsdk.bob.bob) interfaceC4669ha;
142:         }
143:     }
144: 
145:     public void setDislikeOuter(TTDislikeDialogAbstract tTDislikeDialogAbstract) {
146:         com.bytedance.sdk.openadsdk.core.model.uml umlVar;
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/core/dgq/bob.java

Símbolos: setOnClickListener

```java
216:                 layoutParams.topMargin = i8;
217:                 layoutParams.leftMargin = i8;
218:             } else {
219:                 layoutParams.leftMargin = bss.m18619oq(this.csi, 20.0f);
220:                 layoutParams.bottomMargin = bss.m18619oq(this.csi, 20.0f);
221:                 layoutParams.gravity = 8388691;
222:             }
223:             pAGLogoViewCreatePAGLogoViewByMaterial.setLayoutParams(layoutParams);
224:             pAGLogoViewCreatePAGLogoViewByMaterial.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.core.dgq.bob.kq.1
225:                 @Override // android.view.View.OnClickListener
226:                 public void onClick(View view) {
227:                     TTWebsiteActivity.m14541kq(C4607kq.this.csi, C4607kq.this.dgq, C4607kq.this.ubx);
228:                 }
229:             });
230:             return pAGLogoViewCreatePAGLogoViewByMaterial;
231:         }
232: 
233:         private csi syt() {
234:             csi csiVarM15829oq = fou.m15827kq().m15829oq();
235:             this.vvw = csiVarM15829oq;
236:             if (csiVarM15829oq == null) {
237:                 this.vvw = new csi(this.csi);
238:             }
239:             fou.m15827kq().bob(this.vvw);
240:             this.vvw.m15799kq(this.dgq, this, this.ubx);
241:             this.vvw.setLayoutParams(new FrameLayout.LayoutParams(-1, -1));
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/core/dgq/mxq.java

Símbolos: setOnClickListener

```java
10: /* compiled from: r8-map-id-861751c5f80e8ec6d9dbb734131bd5b0e4376fce1934f3571fef7c4ec00f9b61 */
11: /* loaded from: classes4.dex */
12: public class mxq extends com.bytedance.sdk.openadsdk.core.wki.p204oq.rhi implements View.OnClickListener {
13:     private boolean sns;
14: 
15:     public mxq(Context context, com.bytedance.sdk.openadsdk.core.model.uml umlVar, String str, com.bytedance.sdk.openadsdk.fou.rjo rjoVar, boolean z4) {
16:         super(context, umlVar, false, str, false, false, rjoVar);
17:         this.sns = false;
18:         setOnClickListener(this);
19:         setNeedNativeVideoPlayBtnVisible(false);
20:         setNeedSelfManagerVideo(!z4);
21:     }
22: 
23:     /* renamed from: gm */
24:     private void m15875gm() {
25:         rjo();
26:         RelativeLayout relativeLayout = this.rjo;
27:         if (relativeLayout != null) {
28:             if (relativeLayout.getVisibility() == 0) {
29:                 return;
30:             } else {
31:                 C5046oq.m17991oq().m17996kq(this.f19234kq.job().f15013f, this.f19234kq.job().f15009b, this.f19234kq.job().f15008a, this.syt, this.f19234kq);
32:             }
33:         }
34:         wcx();
35:     }
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/core/fou/C4659kq.java

Símbolos: setOnClickListener

```java
386:                 }
387:                 bobVar2.addView(sytVar, layoutParams5);
388:                 View.OnClickListener onClickListener = new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.core.fou.kq.7.1
389:                     @Override // android.view.View.OnClickListener
390:                     public void onClick(View view2) {
391:                         TTWebsiteActivity.m14541kq(C4659kq.this.rhi, C4659kq.this.fou, C4659kq.this.bob);
392:                     }
393:                 };
394:                 pAGLogoViewCreatePAGLogoViewByMaterial.setOnClickListener(onClickListener);
395:                 sytVar.setOnClickListener(onClickListener);
396:                 return bobVar;
397:             }
398: 
399:             @Override // com.bytedance.sdk.openadsdk.core.fou.rjo.InterfaceC4667kq
400:             /* renamed from: kq */
401:             public void mo16013kq() {
402:                 int width = C4659kq.this.ubx.getWidth();
403:                 int height = C4659kq.this.ubx.getHeight();
404:                 View viewM16012kq = m16012kq(((double) height) >= Math.floor((((double) width) * 450.0d) / 600.0d));
405:                 C4659kq.this.ubx.jhe();
406:                 C4659kq.this.ubx.removeAllViews();
407:                 C4659kq.this.ubx.addView(viewM16012kq, new ViewGroup.LayoutParams(width, height));
408:                 C4659kq.this.ubx.setClickCreativeListener(null);
409:                 C4659kq.this.ubx.setClickListener(null);
410:                 if (C4659kq.this.csi != null) {
411:                     C4659kq.this.csi.onAdDismissed();
412:                 }
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/core/fou/C4660oq.java

Símbolos: setOnClickListener

```java
54:         kq kqVarRjo = rjo();
55:         this.vvw = kqVarRjo;
56:         ImageView imageView = kqVarRjo.bob;
57:         TextView textView = kqVarRjo.f18250oq;
58:         mxq mxqVar = kqVarRjo.fou;
59:         TextView textView2 = kqVarRjo.rjo;
60:         View view = kqVarRjo.rhi;
61:         if (view != null) {
62:             view.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.core.fou.oq.1
63:                 @Override // android.view.View.OnClickListener
64:                 public void onClick(View view2) {
65:                     TTWebsiteActivity.m14541kq(((AbstractC4622kq) C4660oq.this).f18146oq, ((AbstractC4622kq) C4660oq.this).bob, ((AbstractC4622kq) C4660oq.this).rhi);
66:                 }
67:             });
68:         }
69:         if (this.bob.qvq() != null && !TextUtils.isEmpty(this.bob.qvq().m16454kq())) {
70:             C5046oq.m17991oq().m17996kq(this.bob.qvq().m16454kq(), this.bob.qvq().m16458oq(), this.bob.qvq().bob(), imageView, this.bob);
71:         }
72:         textView.setText(this.bob.m16283gg());
73:         if (TextUtils.isEmpty(this.bob.jqv())) {
74:             textView2.setVisibility(8);
75:         } else {
76:             textView2.setText(this.bob.jqv());
77:         }
78:         bss.m18609kq((TextView) null, mxqVar, this.bob);
79:         m15849kq((View) imageView, true);
91:                 kq kqVarSyt = syt();
92:                 this.vvw = kqVarSyt;
93:                 wki wkiVar = kqVarSyt.f18249kq;
94:                 ImageView imageView = kqVarSyt.bob;
95:                 TextView textView2 = kqVarSyt.f18250oq;
96:                 TextView textView3 = kqVarSyt.rjo;
97:                 View view = kqVarSyt.rhi;
98:                 if (view != null) {
99:                     view.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.core.fou.oq.3
100:                         @Override // android.view.View.OnClickListener
101:                         public void onClick(View view2) {
102:                             TTWebsiteActivity.m14541kq(((AbstractC4622kq) C4660oq.this).f18146oq, ((AbstractC4622kq) C4660oq.this).bob, ((AbstractC4622kq) C4660oq.this).rhi);
103:                         }
104:                     });
105:                 }
106:                 ViewGroup.LayoutParams layoutParams = wkiVar.getLayoutParams();
107:                 if (this.rjo - (bss.m18619oq(this.f18146oq, 8.0f) * 2) >= ((this.syt - bss.m18619oq(this.f18146oq, 8.0f)) - (bss.m18619oq(this.f18146oq, 21.0f) * 2)) - bss.m18619oq(this.f18146oq, 52.0f)) {
108:                     layoutParams.width = -2;
109:                     layoutParams.height = -1;
110:                 } else {
111:                     layoutParams.width = -1;
112:                     layoutParams.height = -2;
113:                 }
114:                 wkiVar.setLayoutParams(layoutParams);
115:                 if (iPcj == 33) {
116:                     wkiVar.setRatio(1.0f);
144:             kq kqVarDgq = dgq();
145:             this.vvw = kqVarDgq;
146:             TextView textView4 = kqVarDgq.f18250oq;
147:             TextView textView5 = kqVarDgq.rjo;
148:             vvw vvwVar = kqVarDgq.syt;
149:             C5046oq.m17991oq().m17997kq(this.bob.job().f15013f, this.vvw.csi);
150:             View view2 = this.vvw.rhi;
151:             if (view2 != null) {
152:                 view2.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.core.fou.oq.4
153:                     @Override // android.view.View.OnClickListener
154:                     public void onClick(View view3) {
155:                         TTWebsiteActivity.m14541kq(((AbstractC4622kq) C4660oq.this).f18146oq, ((AbstractC4622kq) C4660oq.this).bob, ((AbstractC4622kq) C4660oq.this).rhi);
156:                     }
157:                 });
158:             }
159:             ViewGroup.LayoutParams layoutParams2 = vvwVar.getLayoutParams();
160:             if (iPcj == 15) {
161:                 layoutParams2.width = -2;
162:                 layoutParams2.height = -1;
163:                 vvwVar.setLayoutParams(layoutParams2);
164:                 vvwVar.setRatio(0.5625f);
165:             } else if (iPcj == 5) {
166:                 layoutParams2.width = -1;
167:                 layoutParams2.height = -2;
168:                 vvwVar.setLayoutParams(layoutParams2);
169:                 vvwVar.setRatio(1.7777778f);
303:         return new kq(snsVar, viewCreatePAGLogoViewByMaterial, textView2, textView, vvwVar, mxqVar, frameLayout);
304:     }
305: 
306:     private void fou() {
307:         kq kqVarRhi = rhi();
308:         this.vvw = kqVarRhi;
309:         View view = kqVarRhi.rhi;
310:         if (view != null) {
311:             view.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.core.fou.oq.2
312:                 @Override // android.view.View.OnClickListener
313:                 public void onClick(View view2) {
314:                     TTWebsiteActivity.m14541kq(((AbstractC4622kq) C4660oq.this).f18146oq, ((AbstractC4622kq) C4660oq.this).bob, ((AbstractC4622kq) C4660oq.this).rhi);
315:                 }
316:             });
317:         }
318:         wki wkiVar = this.vvw.f18249kq;
319:         if (wkiVar != null) {
320:             List<com.bytedance.sdk.openadsdk.core.model.wcx> listKiq = this.bob.kiq();
321:             if (listKiq != null && !listKiq.isEmpty()) {
322:                 C5046oq.m17991oq().m17994kq(listKiq.get(0), wkiVar, this.bob);
323:             }
324:             m15849kq((View) wkiVar, true);
325:             wkiVar.setTag(520093762, Boolean.TRUE);
326:         }
327:     }
328: 
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/core/fou/dgq.java

Símbolos: setOnClickListener

```java
125:                     public void mo15975kq(View view2, int i8) {
126:                         if (dgq.this.sns != null) {
127:                             dgq.this.sns.onAdClicked();
128:                         }
129:                     }
130:                 });
131:             }
132:             if (pAGLogoView != null) {
133:                 pAGLogoView.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.core.fou.dgq.2
134:                     @Override // android.view.View.OnClickListener
135:                     public void onClick(View view2) {
136:                         TTWebsiteActivity.m14541kq(((AbstractC4622kq) dgq.this).f18146oq, ((AbstractC4622kq) dgq.this).bob, ((AbstractC4622kq) dgq.this).rhi);
137:                     }
138:                 });
139:             }
140:             if (fouVar != null) {
141:                 fouVar.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.core.fou.dgq.3
142:                     @Override // android.view.View.OnClickListener
143:                     public void onClick(View view2) {
144:                         dgq.this.mo15847kq();
145:                     }
146:                 });
147:             }
148:             vvw vvwVar = c4655kqM15973oq.f18218oq;
149:             uml umlVar2 = this.bob;
150:             if (umlVar2 != null && umlVar2.m16291hw() != null && vvwVar != null) {
151:                 int iUbx = this.bob.m16291hw().ubx();
152:                 float fVvw = this.bob.m16291hw().vvw();
153:                 if (iUbx > 0 && fVvw > 0.0f) {
154:                     vvwVar.setRatio(iUbx / fVvw);
155:                 } else if (iPcj == 15) {
156:                     vvwVar.setRatio(0.5625f);
157:                 } else if (iPcj == 5) {
158:                     vvwVar.setRatio(1.7777778f);
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/core/model/fax.java

Símbolos: setOnClickListener

```java
355:             if (view != null) {
356:                 view.setVisibility(0);
357:                 RelativeLayout.LayoutParams layoutParams2 = (RelativeLayout.LayoutParams) this.sns.getLayoutParams();
358:                 layoutParams2.addRule(13);
359:                 layoutParams2.addRule(10, 0);
360:                 this.sns.setLayoutParams(layoutParams2);
361:                 RelativeLayout relativeLayout = this.rhi;
362:                 if (relativeLayout != null) {
363:                     relativeLayout.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.core.model.fax.2
364:                         @Override // android.view.View.OnClickListener
365:                         public void onClick(View view2) {
366:                         }
367:                     });
368:                     return;
369:                 }
370:                 return;
371:             }
372:             return;
373:         }
374:         this.mxq.setVisibility(0);
375:         RelativeLayout.LayoutParams layoutParams3 = (RelativeLayout.LayoutParams) this.mxq.getLayoutParams();
376:         layoutParams3.addRule(13);
377:         layoutParams3.addRule(10, 0);
378:         this.mxq.setLayoutParams(layoutParams3);
379:         if (this.rjo.qvq() != null && !TextUtils.isEmpty(this.rjo.qvq().m16454kq())) {
380:             C5046oq.m17991oq().m17996kq(this.rjo.qvq().m16454kq(), this.rjo.qvq().m16458oq(), this.rjo.qvq().bob(), this.fax, this.rjo);
381:         }
382:         this.wcx.setText(this.rjo.fsp());
383:         this.f18284gm.setText(this.rjo.m16267be());
384:         if (this.f18290mq != null) {
385:             m16113oq();
386:             this.f18290mq.setClickable(true);
387:             this.f18290mq.setOnClickListener(this.wki);
388:             this.f18290mq.setOnTouchListener(this.wki);
389:         }
390:         if (!bob(this.rjo) || (layoutParams = this.hlh) == null) {
391:             return;
392:         }
393:         if (layoutParams.weight < 30.0f) {
394:             fou(8);
395:         } else {
396:             fou(0);
397:         }
398:     }
399: 
400:     /* renamed from: oq */
401:     public static boolean m16101oq(uml umlVar) {
402:         return umlVar != null && umlVar.wqw() == 3 && umlVar.m16394ui() == 6 && !C4701ha.m16138oq(umlVar) && umlVar.nvp() == 1 && (umlVar.tqu() == 0.0f || umlVar.tqu() == 100.0f);
403:     }
404: 
410:         com.bytedance.sdk.openadsdk.common.ubx loadingStyle;
411:         com.bytedance.sdk.openadsdk.common.vvw vvwVar = this.f18295ou;
412:         if (vvwVar != null && (loadingStyle = vvwVar.getLoadingStyle()) != null) {
413:             this.f18298ui = loadingStyle.m14972oq();
414:             this.uaj = loadingStyle.bob();
415:         }
416:         com.bytedance.sdk.openadsdk.core.rhi.fou fouVar = this.f18303xp;
417:         if (fouVar != null) {
418:             fouVar.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.core.model.fax.3
419:                 @Override // android.view.View.OnClickListener
420:                 public void onClick(View view) {
421:                     if (fax.this.f18303xp.getTag() != null) {
422:                         boolean zEquals = fax.this.f18303xp.getTag().equals(1);
423:                         fax faxVar = fax.this;
424:                         if (zEquals) {
425:                             faxVar.m16114oq(3);
426:                         } else if (faxVar.f18303xp.getTag().equals(2)) {
427:                             fax.this.m16114oq(4);
428:                         }
429:                     }
430:                 }
431:             });
432:         }
433:     }
434: 
435:     private void suf() {
644:                     }
645:                     if (fax.this.pms == null) {
646:                         return false;
647:                     }
648:                     fax.this.pms.m14869kq(motionEvent);
649:                     return false;
650:                 }
651:             });
652:             faxVar.uml.getWebView().setOnClickListener(faxVar.suf);
653:             com.bytedance.sdk.openadsdk.fou.bob.m17716kq(faxVar.rjo, faxVar.ktb, faxVar.f18287jq);
654:             if (!faxVar.uml.m13539k_()) {
655:                 com.bytedance.sdk.component.utils.fax.m14243kq("LandingPageModel", "loadUrlWithRefer url  = " + faxVar.rjo.m16424ze());
656:                 com.bytedance.sdk.openadsdk.utils.jhe.m18667kq(faxVar.uml, faxVar.rjo.m16424ze());
657:             }
658:             faxVar.bss = true;
659:         }
660:         com.bytedance.sdk.component.dgq.rhi rhiVar4 = faxVar.uml;
661:         if (rhiVar4 == null || faxVar.f18295ou == null || rhiVar4.bob()) {
662:             return;
663:         }
664:         faxVar.f18295ou.mo14890kq();
665:     }
666: 
667:     private void vvw() {
668:         C4891wf c4891wf = new C4891wf(this.zfx);
669:         this.jhe = c4891wf;
714:                         fax.this.ebt.performClick();
715:                         fax.this.tvh = true;
716:                     }
717:                     fax.this.f18292nn.start();
718:                     fax.this.ebt.setVisibility(8);
719:                     return true;
720:                 }
721:             });
722:             this.ebt.setOnClickListener(this.suf);
723:         }
724:         if (!m16083gm()) {
725:             this.syt.setVisibility(8);
726:             this.f18294oq.setVisibility(0);
727:             this.f18288kq.setScaleType(ImageView.ScaleType.FIT_CENTER);
728:             this.f18288kq.setOnClickListener(new View.OnClickListener() { // from class: com.bytedance.sdk.openadsdk.core.model.fax.6
729:                 @Override // android.view.View.OnClickListener
730:                 public void onClick(View view) {
731:                     fax faxVar = fax.this;
732:                     com.bytedance.sdk.openadsdk.fou.bob.m17751oq(faxVar.rjo, faxVar.ktb);
733:                 }
734:             });
735:             uml umlVar = this.rjo;
736:             if (umlVar != null && umlVar.kiq() != null && this.rjo.kiq().size() > 0 && this.rjo.kiq().get(0) != null && !TextUtils.isEmpty(this.rjo.kiq().get(0).m16454kq())) {
737:                 C5046oq.m17991oq().m17995kq(this.rjo.kiq().get(0), this.f18288kq, this.rjo, new com.bytedance.sdk.component.csi.mxq() { // from class: com.bytedance.sdk.openadsdk.core.model.fax.7
738:                     @Override // com.bytedance.sdk.component.csi.mxq
739:                     /* renamed from: kq */
740:                     public void mo12779kq(int i8, String str, Throwable th2) {
741:                         if (fax.this.nze != null) {
742:                             fax.this.nze.removeMessages(101);
743:                         }
744:                         fax.this.m16112nn();
745:                     }
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/core/mxq.java

Símbolos: setOnClickListener

```java
244:                     if (mxq.this.rjo != null) {
245:                         mxq.this.rjo.onAdClicked();
246:                     }
247:                 }
248:             });
249:         }
250:         C5059kq c5059kq2 = this.f18483nn;
251:         if (c5059kq2 != null && c5059kq2.m18033kq() != null) {
252:             this.f18483nn.m18033kq().setOnClickListener(c4600kq);
253:             this.f18483nn.m18033kq().setOnTouchListener(c4600kq);
254:         }
255:         C5059kq c5059kq3 = this.f18483nn;
256:         if (c5059kq3 != null) {
257:             c5059kq3.m18035kq(c4600kq);
258:             this.f18483nn.m18036kq(c4601oq);
259:         }
260:     }
261: 
262:     /* JADX INFO: Access modifiers changed from: private */
263:     public void bob(ViewGroup viewGroup) {
264:         this.dgq.m17929kq(System.currentTimeMillis(), C4954xn.m17647kq(viewGroup));
265:     }
266: 
267:     /* renamed from: oq */
268:     private void m16497oq(ViewGroup viewGroup, List<View> list, List<View> list2, List<View> list3, com.bytedance.sdk.openadsdk.p214kq.p216oq.rhi rhiVar) {
269:         this.rjo = rhiVar;
347:         m16485kq(viewGroup, list2, list3);
348:     }
349: 
350:     /* renamed from: kq */
351:     private void m16492kq(List<View> list, com.bytedance.sdk.openadsdk.core.bob.bob bobVar) {
352:         if (com.bytedance.sdk.component.utils.wki.m14348oq(list)) {
353:             for (View view : list) {
354:                 if (view != null) {
355:                     view.setOnClickListener(bobVar);
356:                     view.setOnTouchListener(bobVar);
357:                 }
358:             }
359:         }
360:     }
361: 
362:     /* renamed from: kq */
363:     public void m16502kq(InterfaceC22309e interfaceC22309e) {
364:         this.ubx = interfaceC22309e;
365:         C4601oq c4601oq = this.wki;
366:         if (c4601oq != null) {
367:             c4601oq.m15728kq(interfaceC22309e);
368:         }
369:         C4600kq c4600kq = this.suf;
370:         if (c4600kq != null) {
371:             c4600kq.m15728kq(interfaceC22309e);
372:         }
406:     }
407: 
408:     /* renamed from: kq */
409:     private void m16486kq(C4600kq c4600kq) {
410:         boolean zFou = com.bytedance.sdk.openadsdk.core.settings.ubx.bob().fou(String.valueOf(this.f18482kq.m16391tt()));
411:         C5059kq c5059kq = this.f18483nn;
412:         if (zFou) {
413:             if (c5059kq != null && c5059kq.m18033kq() != null) {
414:                 this.f18483nn.m18033kq().setOnClickListener(c4600kq);
415:                 this.f18483nn.m18033kq().setOnTouchListener(c4600kq);
416:             }
417:             C5059kq c5059kq2 = this.f18483nn;
418:             if (c5059kq2 != null) {
419:                 c5059kq2.m18035kq(c4600kq);
420:                 return;
421:             }
422:             return;
423:         }
424:         if (c5059kq != null && c5059kq.m18033kq() != null) {
425:             PAGMediaView pAGMediaViewM18033kq = this.f18483nn.m18033kq();
426:             com.bytedance.sdk.openadsdk.core.bob.bob bobVar = new com.bytedance.sdk.openadsdk.core.bob.bob() { // from class: com.bytedance.sdk.openadsdk.core.mxq.4
427:                 @Override // com.bytedance.sdk.openadsdk.core.bob.bob
428:                 /* renamed from: kq */
429:                 public void mo14495kq(View view, float f5, float f11, float f12, float f13, SparseArray<bob.C4599kq> sparseArray, boolean z4) {
430:                     if (view instanceof PAGVideoMediaView) {
431:                         ((PAGVideoMediaView) view).handleInterruptVideo();
432:                     }
433:                 }
434:             };
435:             pAGMediaViewM18033kq.setOnClickListener(bobVar);
436:             pAGMediaViewM18033kq.setOnTouchListener(bobVar);
437:         }
438:         C5059kq c5059kq3 = this.f18483nn;
439:         if (c5059kq3 != null) {
440:             c5059kq3.m18035kq((C4600kq) null);
441:         }
442:     }
443: 
444:     /* renamed from: kq */
445:     private void m16491kq(rjo rjoVar, final ViewGroup viewGroup) {
446:         rjoVar.setCallback(new rjo.InterfaceC4745kq() { // from class: com.bytedance.sdk.openadsdk.core.mxq.5
447:             @Override // com.bytedance.sdk.openadsdk.core.rjo.InterfaceC4745kq
448:             /* renamed from: kq */
449:             public void mo16006kq(boolean z4) {
450:                 mxq.this.m16493kq(z4, viewGroup);
451:             }
452: 
```

## work/decompiled/sources/com/bytedance/sdk/openadsdk/core/rjo.java

Símbolos: setOnClickListener

```java
209:         m16611kq(this.rhi, (com.bytedance.sdk.openadsdk.core.bob.bob) null);
210:     }
211: 
212:     /* renamed from: kq */
213:     public void m16611kq(List<View> list, com.bytedance.sdk.openadsdk.core.bob.bob bobVar) {
214:         if (com.bytedance.sdk.component.utils.wki.m14348oq(list)) {
215:             for (View view : list) {
216:                 if (view != null) {
217:                     view.setOnClickListener(bobVar);
218:                     view.setOnTouchListener(bobVar);
219:                 }
220:             }
221:         }
222:     }
223: 
224:     /* renamed from: kq */
225:     private void m16606kq(final boolean z4) {
226:         final ViewTreeObserver viewTreeObserver = getViewTreeObserver();
227:         com.bytedance.sdk.component.utils.dgq.m14237oq().post(new Runnable() { // from class: com.bytedance.sdk.openadsdk.core.rjo.2
228:             @Override // java.lang.Runnable
229:             public void run() {
230:                 ViewTreeObserver viewTreeObserver2;
231:                 if (rjo.this.ubx != null && (viewTreeObserver2 = viewTreeObserver) != null) {
232:                     try {
233:                         viewTreeObserver2.removeOnGlobalLayoutListener(rjo.this.ubx);
234:                     } catch (Exception unused) {
```

## Manifest — componentes e permissões relevantes

9: package="instagram.video.downloader.story.saver.ig"
21: <action android:name="androidx.browser.customtabs.CustomTabsService"/>
37: <package android:name="instasaver.instagram.video.downloader.photo"/>
38: <package android:name="instagram.video.downloader.story.saver"/>
39: <package android:name="instagram.video.downloader.story.saver.ig"/>
40: <package android:name="instagram.video.downloader.story.saver.ig.insaver"/>
41: <package android:name="instasaver.instagram.video.downloader.photo.ig"/>
42: <package android:name="instagram.video.downloader.story.saver.insta.ig"/>
43: <package android:name="tiktok.video.downloader.nowatermark.tiktokdownload"/>
44: <package android:name="tiktok.video.downloader.nowatermark.tiktokdownload.snaptik"/>
45: <package android:name="facebook.video.downloader.savefrom.fb"/>
46: <package android:name="facebook.video.downloader.savefrom.fb.saver.fast"/>
47: <package android:name="twittervideodownloader.twitter.videoindir.savegif.twdown"/>
48: <package android:name="statussaver.videodownloader.downloadstatus.savestatus.storysaver"/>
49: <package android:name="pin.pinterest.video.downloader.forpinterest.pinsaver"/>
50: <package android:name="free.video.downloader.converter.music"/>
51: <package android:name="video.downloader.videodownloader.tube"/>
52: <package android:name="ins.freevideodownload.pro"/>
53: <package android:name="instasaver.videodownloader.photodownloader.repost"/>
54: <package android:name="videodownloader.instagram.videosaver"/>
55: <package android:name="video.downloader.allvideodownloader.videosaver"/>
56: <package android:name="donwloader.ins.fb.twitter.videodownloader"/>
57: <package android:name="com.instadownloader.instasave.igsave.ins"/>
58: <package android:name="com.brightstory.videodownload"/>
59: <package android:name="com.insta.downloader.saver.instake.ig.save.new"/>
63: <package android:name="com.story.downloader.reels.videodownloader.repost.fast.save.video.photos"/>
64: <package android:name="com.hooyee.downloaderinstag.photo.video.stories.saver.new"/>
66: <package android:name="com.instasaver.downloader.instadownloader.igsaver"/>
67: <package android:name="com.brownhatlabs.trillrvideodownloader"/>
68: <package android:name="com.ig.video.downloader.instagram.reels.story.saver"/>
69: <package android:name="indownloader.instsaver.insaver.video.downloader.story.downloader"/>
74: <package android:name="instagram.photo.video.story.saver.reels.downloader"/>
76: <package android:name="tt.video.downloader.saver.withoutwatermark.tmate.snaptik"/>
77: <package android:name="repost.share.tiktok.nowatermark.videosave.download.videodownloader.saver"/>
78: <package android:name="com.downloaderfor.tiktok"/>
79: <package android:name="com.video.downloader.tiktokdownloadernowatermark.nologo"/>
80: <package android:name="com.video.videodownloader_appdl"/>
81: <package android:name="download.video.tiktok.nowatermark.tiktokdownloader"/>
83: <package android:name="snaptik.snaptok.nowatermark.videodownloader.tiksaver.videosaver.watermark.remover"/>
84: <package android:name="com.tiktok.video.downloader.no.watermark.tk"/>
86: <package android:name="downloader.tiktokdownloader.tik.ttplayer.tok.videodownload"/>
87: <package android:name="video.downloader.nowatermark"/>
89: <package android:name="com.grabtok.tiktokvideodownloader.nowatermark"/>
90: <package android:name="ru.codeluck.tiktok.downloader"/>
91: <package android:name="com.tiksaver.download.nowatermark"/>
93: <package android:name="tt.video.downloader.nowatermark"/>
94: <package android:name="download.tiktok.tiktokdownload.nowatermark.videodownloader"/>
95: <package android:name="com.merryblue.facebookvideodownloader"/>
96: <package android:name="video.downloader.save.video.social.media"/>
97: <package android:name="fb.video.downloader"/>
98: <package android:name="com.all.social.video.downloader"/>
99: <package android:name="com.videodownloader.savevideos.socialmedia.video.saver"/>
100: <package android:name="com.fbvideodownloader.downloadfbvideos"/>
102: <package android:name="face.downloader"/>
103: <package android:name="com.psapps.videos.downloader.forfb"/>
104: <package android:name="com.globaldroid.fb_video_downloader"/>
105: <package android:name="com.newagedevs.story_video_downloader"/>
106: <package android:name="ciliconsky.fbvideo.downloader"/>
107: <package android:name="downloadtwittervideo.twitterdownloader.twittervideodownloader.twittersaver"/>
108: <package android:name="tweeter.gif.twittervideodownloader"/>
109: <package android:name="tweeload.twitter.video.downloader"/>
110: <package android:name="tweeter.savetwitter.twittervideodownloader.downloadtwittervideos"/>
111: <package android:name="twittervideosaver.twittervideodownloader.twimate.savetwittergif"/>
113: <package android:name="net.videodownloader.twittervideoindir"/>
114: <package android:name="twitter.video.x.downloader.mp3.mp4"/>
115: <package android:name="com.twitter.videodownloader.savetweet.photodownloader.videos.photos.downloader"/>
116: <package android:name="xget.twitter.downloader"/>
117: <package android:name="twitter.videodownloader.gif.twetter.videosaver"/>
118: <package android:name="com.oneapp.freeapp.twitter.videodownloaderfortwitter"/>
119: <package android:name="com.appberry.twittervideodownloader"/>
120: <package android:name="twimate.tweetdownloader.savetwittergif.twittervideodownloader"/>
121: <package android:name="com.twittervideodownloader.video.gif.twitter.save.xdl"/>
122: <package android:name="uk.co.wartechwick.twittervideodownloader"/>
123: <package android:name="com.tuite.x.twittersave.downloader"/>
124: <package android:name="pin.pinterest.video.downloader.pinterest.downloader"/>
125: <package android:name="pinkaal.pinterest.video.downloader"/>
126: <package android:name="videodownloader.pinterest.video.download.pinterestdownloader"/>
127: <package android:name="statussaver.statusdownloader.downloadstatus.videoimagesaver"/>
128: <package android:name="statussaver.statusdownloader.videodownloader"/>
130: <package android:name="savestatus.videodownloader.storysaver.statuskeeper"/>
131: <package android:name="videoplayer.videodownloader.downloader"/>
132: <package android:name="com.hdvideodownloader.downloaderapp"/>
133: <package android:name="free.video.downloader.freevideodownloader"/>
142: <action android:name="android.support.customtabs.action.CustomTabsService"/>
158: <action android:name="com.android.vending.billing.InAppBillingService.BIND"/>
161: <action android:name="com.google.android.apps.play.billingtestcompanion.BillingOverrideService.BIND"/>
187: <uses-permission android:name="android.permission.INTERNET"/>
190: <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE"/>
192: <uses-permission android:name="android.permission.READ_MEDIA_IMAGES"/>
193: <uses-permission android:name="android.permission.DOWNLOAD_WITHOUT_NOTIFICATION"/>
199: <uses-permission android:name="android.permission.FOREGROUND_SERVICE_SPECIAL_USE"/>
200: <uses-permission android:name="android.permission.FOREGROUND_SERVICE_DATA_SYNC"/>
201: <uses-permission android:name="android.permission.FOREGROUND_SERVICE"/>
216: <uses-permission android:name="com.google.android.finsky.permission.BIND_GET_INSTALL_REFERRER_SERVICE"/>
217: <uses-permission android:name="android.permission.ACCESS_ADSERVICES_ATTRIBUTION"/>
218: <uses-permission android:name="android.permission.ACCESS_ADSERVICES_AD_ID"/>
221: <uses-permission android:name="android.permission.ACCESS_ADSERVICES_TOPICS"/>
224: android:name="instagram.video.downloader.story.saver.ig.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION"
226: <uses-permission android:name="instagram.video.downloader.story.saver.ig.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION"/>
227: <uses-permission android:name="com.google.android.providers.gsf.permission.READ_GSERVICES"/>
245: <activity
247: android:name="instasaver.instagram.video.downloader.photo.p651ui.startup.StartupActivity"
256: </activity>
257: <activity
259: android:name="instasaver.instagram.video.downloader.photo.view.activity.ShareLandingActivity"
274: </activity>
275: <activity
276: android:name="instasaver.instagram.video.downloader.photo.main.MainActivity"
281: <activity
282: android:name="instasaver.instagram.video.downloader.photo.purchase.p648ui.PurchaseActivity"
285: <activity
286: android:name="instasaver.instagram.video.downloader.photo.purchase.p648ui.credits.CreditsPurchaseActivity"
288: <activity
289: android:name="instasaver.instagram.video.downloader.photo.purchase.p648ui.credits.CreditsHistoryActivity"
291: <activity
292: android:name="instasaver.instagram.video.downloader.photo.purchase.p648ui.VipUpgradeActivity"
294: <activity
295: android:name="instasaver.instagram.video.downloader.photo.purchase.p648ui.AdFreeActivity"
297: <activity
298: android:name="instasaver.instagram.video.downloader.photo.member.center.MemberCenterActivity"
300: <activity
302: android:name="instasaver.instagram.video.downloader.photo.view.activity.FeedbackActivity"
305: <activity
306: android:name="instasaver.instagram.video.downloader.photo.p649qa.QAActivity"
309: <activity
310: android:name="instasaver.instagram.video.downloader.photo.view.activity.BrowserActivity"
313: <activity
314: android:name="instasaver.instagram.video.downloader.photo.view.activity.SubscriptionActivity"
317: <activity
318: android:name="instasaver.instagram.video.downloader.photo.view.activity.SettingActivity"
321: <activity
323: android:name="instasaver.instagram.video.downloader.photo.multipreview.MultiPreviewActivity"
327: <activity
328: android:name="instasaver.instagram.video.downloader.DeveloperActivity"
330: <activity
331: android:name="instasaver.instagram.video.downloader.photo.batchdownload.BatchDownloadActivity"
333: <activity
334: android:name="instasaver.instagram.video.downloader.photo.feedback.howtouse.HowToUseFeedbackActivity"
337: android:name="instasaver.instagram.video.downloader.photo.provider.MyFileProvider"
339: android:authorities="instagram.video.downloader.story.saver.ig.fileProvider"
345: <service
346: android:name="instasaver.instagram.video.downloader.photo.firebase.MyFirebaseMessagingService"
351: </service>
353: android:name="instasaver.instagram.video.downloader.photo.service.WallpaperStateProvider"
355: android:authorities="instagram.video.downloader.story.saver.ig.WallpaperStateProvider"/>
356: <activity
357: android:name="instasaver.instagram.video.downloader.photo.wallpaper.SetPhotoWallpaperActivity"
359: <activity
360: android:name="instasaver.instagram.video.downloader.photo.downloads.DownloadHistoryActivity"
362: <activity
363: android:name="instasaver.instagram.video.downloader.photo.p651ui.web.InsWebViewActivity"
365: <activity
366: android:name="instasaver.instagram.video.downloader.photo.language2.LanguageActivity"
368: <activity
369: android:name="instasaver.instagram.video.downloader.photo.themes.p650ui.ThemeSkinSelectActivity"
372: <activity
373: android:name="instasaver.instagram.video.downloader.photo.themes.p650ui.ThemePreviewActivity"
376: <activity
377: android:name="instasaver.instagram.video.downloader.photo.aigc.p646ui.picker.AigcMediaPickerActivity"
379: <activity
380: android:name="instasaver.instagram.video.downloader.photo.aigc.p646ui.create.AigcCreateActivity"
382: <activity
383: android:name="instasaver.instagram.video.downloader.photo.aigc.p646ui.history.AigcHistoryActivity"
386: <activity
387: android:name="instasaver.instagram.video.downloader.photo.aigc.p646ui.templates.AllTemplateActivity"
389: <activity
390: android:name="instasaver.instagram.video.downloader.photo.aigc.p646ui.result.AigcResultActivity"
392: <activity
393: android:name="instasaver.instagram.video.downloader.photo.aigc.p646ui.preview.TemplatePreviewActivity"
395: <activity
396: android:name="instasaver.instagram.video.downloader.photo.enhance.enhance.page.AiSelectMediaActivity"
400: <activity
401: android:name="instasaver.instagram.video.downloader.photo.enhance.enhance.page.MediaEnhanceHistoryActivity"
404: <activity
405: android:name="instasaver.instagram.video.downloader.photo.enhance.enhance.page.PhotoEnhanceActivity"
409: <activity
410: android:name="instasaver.instagram.video.downloader.photo.enhance.enhance.page.VideoEnhanceActivity"
414: <activity
415: android:name="instasaver.instagram.video.downloader.photo.enhance.enhance.page.EnhanceSaveActivity"
419: <activity
420: android:name="instasaver.instagram.video.downloader.photo.enhance.enhance.page.VideoExportingActivity"
424: <activity
426: android:name="instasaver.instagram.video.downloader.photo.floating.PermissionGuideActivity"/>
427: <activity
429: android:name="instasaver.instagram.video.downloader.photo.floating.ChooseFolderGuideActivity"/>
430: <activity
432: android:name="instasaver.instagram.video.downloader.photo.floating.PurchaseTransparentActivity"
434: <activity
435: android:name="instasaver.instagram.video.downloader.photo.settings.PrivacyActivity"
437: <activity
438: android:name="instasaver.instagram.video.downloader.photo.guide.GuideActivity"
440: <service
441: android:name="instasaver.instagram.video.downloader.photo.service.LiveVideoWallpaperService"
446: <action android:name="android.service.wallpaper.WallpaperService"/>
449: android:name="android.service.wallpaper"
451: </service>
452: <receiver
453: android:label="@string/download"
454: android:name="instasaver.instagram.video.downloader.photo.widget.DownloadWidgetReceiver"
461: android:resource="@xml/download_widget_info_2_1"/>
462: </receiver>
463: <receiver
464: android:label="@string/download"
465: android:name="instasaver.instagram.video.downloader.photo.widget.DownloadWidgetReceiver4X1"
472: android:resource="@xml/download_widget_info_4_1"/>
473: </receiver>
474: <receiver
475: android:label="@string/download"
476: android:name="instasaver.instagram.video.downloader.photo.widget.DownloadWidgetReceiver4X2"
483: android:resource="@xml/download_widget_info_4_2"/>
484: </receiver>
485: <service
486: android:name="instasaver.instagram.video.downloader.photo.floating.FloatingWindowService"
489: android:foregroundServiceType="specialUse|dataSync"/>
538: <service
539: android:name="androidx.appcompat.app.AppLocalesMetadataHolderService"
545: </service>
546: <activity
547: android:name="com.atlasv.android.downloader.downloading.DownloadingActivity"
551: android:value="@integer/google_play_services_version"/>
552: <activity android:name="com.android.now.uicomponent.theme.setting.ThemeOptionsActivity"/>
553: <activity
555: android:name="com.atlasv.android.findit.FindItActivity"
569: </activity>
570: <activity
572: android:name="com.android.now.questionnaire.p057ui.QuestionnaireActivity"
577: <activity
578: android:theme="@style/TranslucentStyleActivity"
579: android:name="com.atlasv.android.basead3.p078ui.CustomOpenAdActivity"
581: <activity
582: android:theme="@style/FamilyAdActivity"
583: android:name="com.atlasv.android.basead3.p078ui.family.CustomFamilyAdActivity"
588: <activity
589: android:theme="@style/FamilyLandingActivity"
590: android:name="com.atlasv.android.basead3.p078ui.family.FamilyLandingActivity"
593: <activity
595: android:name="com.google.firebase.auth.internal.GenericIdpActivity"
608: </activity>
609: <activity
611: android:name="com.google.firebase.auth.internal.RecaptchaActivity"
624: </activity>
625: <service
626: android:name="com.google.firebase.components.ComponentDiscoveryService"
695: </service>
696: <service
697: android:name="androidx.credentials.playservices.CredentialProviderMetadataHolder"
702: android:value="androidx.credentials.playservices.CredentialProviderPlayServicesImpl"/>
703: </service>
704: <activity
706: android:name="androidx.credentials.playservices.HiddenActivity"
711: <activity
713: android:name="com.google.android.gms.auth.api.signin.internal.SignInHubActivity"
716: <service
717: android:name="com.google.android.gms.auth.api.signin.RevocationBoundService"
721: <activity
723: android:name="com.inmobi.ads.rendering.InMobiAdActivity"
726: <activity
728: android:name="net.aihelp.p776ui.HostActivity"
731: <activity
733: android:name="net.aihelp.p776ui.preview.PreviewActivity"
739: <activity
740: android:name="com.bytedance.sdk.openadsdk.activity.TTCeilingLandingPageActivity"
746: </activity>
747: <activity
749: android:name="com.bytedance.sdk.openadsdk.activity.TTLandingPageActivity"
756: </activity>
757: <activity
759: android:name="com.bytedance.sdk.openadsdk.activity.TTPlayableLandingPageActivity"
765: </activity>
766: <activity
768: android:name="com.bytedance.sdk.openadsdk.activity.TTVideoLandingPageLink2Activity"
774: </activity>
775: <activity
777: android:name="com.bytedance.sdk.openadsdk.activity.TTDelegateActivity"
782: </activity>
783: <activity
785: android:name="com.bytedance.sdk.openadsdk.activity.TTWebsiteActivity"
791: </activity>
792: <service android:name="com.bytedance.sdk.openadsdk.multipro.aidl.BinderPoolService"/>
793: <activity
795: android:name="com.bytedance.sdk.openadsdk.activity.TTAppOpenAdActivity"
801: </activity>
802: <activity
804: android:name="com.bytedance.sdk.openadsdk.activity.TTAppOpenAdTransActivity"
810: </activity>
811: <activity
813: android:name="com.bytedance.sdk.openadsdk.activity.TTRewardVideoActivity"
819: </activity>
820: <activity
822: android:name="com.bytedance.sdk.openadsdk.activity.TTRewardExpressVideoActivity"
828: </activity>
829: <activity
831: android:name="com.bytedance.sdk.openadsdk.activity.TTFullScreenVideoActivity"
837: </activity>
838: <activity
840: android:name="com.bytedance.sdk.openadsdk.activity.TTFullScreenExpressVideoActivity"
846: </activity>
847: <activity
849: android:name="com.bytedance.sdk.openadsdk.activity.TTAdActivity"
855: </activity>
856: <activity
857: android:theme="@style/MonetizationAdsInternal.AdActivity"
858: android:name="com.yandex.mobile.ads.common.AdActivity"
864: android:authorities="instagram.video.downloader.story.saver.ig.YandexAdsInitializeProvider"/>
865: <activity
867: android:name="com.yandex.mobile.ads.features.debugpanel.p497ui.IntegrationInspectorActivity"
873: android:authorities="instagram.video.downloader.story.saver.ig.monetization.ads.inspector.fileprovider"
882: android:authorities="instagram.video.downloader.story.saver.ig.applovininitprovider"
884: <activity
886: android:name="com.applovin.adview.AppLovinFullscreenActivity"
892: <activity
894: android:name="com.applovin.adview.AppLovinFullscreenImmersiveActivity"
899: <activity
900: android:name="com.applovin.sdk.AppLovinWebViewActivity"
902: <activity
903: android:theme="@style/com.applovin.mediation.MaxDebuggerActivity.Theme"
904: android:name="com.applovin.mediation.MaxDebuggerActivity"
906: <activity
907: android:theme="@style/com.applovin.mediation.MaxDebuggerActivity.Theme"
908: android:name="com.applovin.mediation.MaxDebuggerDetailActivity"
910: <activity
911: android:theme="@style/com.applovin.mediation.MaxDebuggerActivity.Theme"
912: android:name="com.applovin.mediation.MaxDebuggerMultiAdActivity"
914: <activity
915: android:theme="@style/com.applovin.mediation.MaxDebuggerActivity.Theme"
916: android:name="com.applovin.mediation.MaxDebuggerAdUnitsListActivity"
918: <activity
919: android:theme="@style/com.applovin.mediation.MaxDebuggerActivity.Theme"
920: android:name="com.applovin.mediation.MaxDebuggerAdUnitWaterfallsListActivity"
922: <activity
923: android:theme="@style/com.applovin.mediation.MaxDebuggerActivity.Theme"
924: android:name="com.applovin.mediation.MaxDebuggerAdUnitDetailActivity"
926: <activity
927: android:theme="@style/com.applovin.mediation.MaxDebuggerActivity.Theme"
928: android:name="com.applovin.mediation.MaxDebuggerCmpNetworksListActivity"
930: <activity
931: android:theme="@style/com.applovin.mediation.MaxDebuggerActivity.Theme"
932: android:name="com.applovin.mediation.MaxDebuggerTcfConsentStatusesListActivity"
934: <activity
935: android:theme="@style/com.applovin.mediation.MaxDebuggerActivity.Theme"
936: android:name="com.applovin.mediation.MaxDebuggerTcfInfoListActivity"
938: <activity
939: android:theme="@style/com.applovin.mediation.MaxDebuggerActivity.Theme"
940: android:name="com.applovin.mediation.MaxDebuggerTcfStringActivity"
942: <activity
943: android:theme="@style/com.applovin.mediation.MaxDebuggerActivity.Theme"
944: android:name="com.applovin.mediation.MaxDebuggerTestLiveNetworkActivity"
946: <activity
947: android:theme="@style/com.applovin.mediation.MaxDebuggerActivity.Theme"
948: android:name="com.applovin.mediation.MaxDebuggerTestModeNetworkActivity"
950: <activity
951: android:theme="@style/com.applovin.mediation.MaxDebuggerActivity.Theme"
952: android:name="com.applovin.mediation.MaxDebuggerUnifiedFlowActivity"
954: <activity
955: android:theme="@style/com.applovin.mediation.MaxDebuggerActivity.Theme"
956: android:name="com.applovin.mediation.MaxDebuggerWaterfallSegmentsActivity"
958: <activity
959: android:theme="@style/com.applovin.creative.CreativeDebuggerActivity.Theme"
960: android:name="com.applovin.creative.MaxCreativeDebuggerActivity"
962: <activity
963: android:theme="@style/com.applovin.creative.CreativeDebuggerActivity.Theme"
964: android:name="com.applovin.creative.MaxCreativeDebuggerDisplayedAdActivity"
966: <service
967: android:name="com.applovin.impl.adview.activity.FullscreenAdService"
970: <receiver
971: android:name="com.google.android.gms.measurement.AppMeasurementReceiver"
974: <service
975: android:name="com.google.android.gms.measurement.AppMeasurementService"
978: <service
979: android:name="com.google.android.gms.measurement.AppMeasurementJobService"
980: android:permission="android.permission.BIND_JOB_SERVICE"
983: <service
984: android:name="io.appmetrica.analytics.internal.AppMetricaService"
989: <action android:name="io.appmetrica.analytics.IAppMetricaService"/>
992: </service>
997: android:authorities="instagram.video.downloader.story.saver.ig.appmetrica.preloadinfo.retail"/>
998: <receiver
999: android:name="com.google.firebase.iid.FirebaseInstanceIdReceiver"
1008: </receiver>
1009: <service
1010: android:name="com.google.firebase.messaging.FirebaseMessagingService"
1016: </service>
1020: <activity
1022: android:name="com.android.billingclient.api.ProxyBillingActivity"
1025: <activity
1027: android:name="com.android.billingclient.api.ProxyBillingActivityV2"
1030: <activity
1032: android:name="com.google.android.gms.common.api.GoogleApiActivity"
1037: android:authorities="instagram.video.downloader.story.saver.ig.firebaseinitprovider"
1040: <service
1041: android:name="androidx.room.MultiInstanceInvalidationService"
1044: <activity
1046: android:name="androidx.glance.appwidget.action.ActionTrampolineActivity"
1050: <activity
1052: android:name="androidx.glance.appwidget.action.InvisibleActionTrampolineActivity"
1058: <receiver
1059: android:name="androidx.glance.appwidget.action.ActionCallbackBroadcastReceiver"
1062: <receiver
1063: android:name="androidx.glance.appwidget.UnmanagedSessionReceiver"
1066: <receiver
1067: android:name="androidx.glance.appwidget.MyPackageReplacedReceiver"
1073: </receiver>
1074: <service
1075: android:name="androidx.glance.appwidget.GlanceRemoteViewsService"
1078: <activity
1080: android:name="com.google.android.gms.ads.AdActivity"
1087: android:authorities="instagram.video.downloader.story.saver.ig.mobileadsinitprovider"
1089: <service
1090: android:name="com.google.android.gms.ads.AdService"
1093: <activity
1094: android:name="com.google.android.gms.ads.OutOfContextTestingActivity"
1097: <activity
1099: android:name="com.google.android.gms.ads.NotificationHandlerActivity"
1107: android:authorities="instagram.video.downloader.story.saver.ig.androidx-startup">
1127: <service
1128: android:name="androidx.work.impl.background.systemalarm.SystemAlarmService"
1129: android:enabled="@bool/enable_system_alarm_service_default"
1132: <service
1133: android:name="androidx.work.impl.background.systemjob.SystemJobService"
1134: android:permission="android.permission.BIND_JOB_SERVICE"
1135: android:enabled="@bool/enable_system_job_service_default"
1138: <service
1139: android:name="androidx.work.impl.foreground.SystemForegroundService"
1140: android:enabled="@bool/enable_system_foreground_service_default"
1143: <receiver
1144: android:name="androidx.work.impl.utils.ForceStopRunnable$BroadcastReceiver"
1148: <receiver
1157: </receiver>
1158: <receiver
1167: </receiver>
1168: <receiver
1177: </receiver>
1178: <receiver
1186: </receiver>
1187: <receiver
1188: android:name="androidx.work.impl.background.systemalarm.RescheduleReceiver"
1197: </receiver>
1198: <receiver
1199: android:name="androidx.work.impl.background.systemalarm.ConstraintProxyUpdateReceiver"
1200: android:enabled="@bool/enable_system_alarm_service_default"
1206: </receiver>
1207: <receiver
1208: android:name="androidx.work.impl.diagnostics.DiagnosticsReceiver"
1216: </receiver>
1217: <service
1218: android:name="androidx.core.widget.RemoteViewsCompatService"
1220: <activity
1222: android:name="com.vungle.ads.internal.p496ui.VungleActivity"
1229: android:authorities="instagram.video.downloader.story.saver.ig.vungle-provider"
1231: <activity
1232: android:theme="@style/ActivityTranslucent"
1233: android:name="com.blankj.utilcode.util.UtilsTransActivity4MainProcess"
1237: <activity
1238: android:theme="@style/ActivityTranslucent"
1239: android:name="com.blankj.utilcode.util.UtilsTransActivity"
1247: android:authorities="instagram.video.downloader.story.saver.ig.utilcode.fileprovider"
1253: <service
1254: android:name="com.blankj.utilcode.util.MessengerUtils$ServerService"
1257: <action android:name="instagram.video.downloader.story.saver.ig.messenger"/>
1259: </service>
1261: android:name="android.ext.adservices"
1269: <receiver
1270: android:name="androidx.profileinstaller.ProfileInstallReceiver"
1287: </receiver>
1291: android:authorities="instagram.video.downloader.story.saver.ig.com.squareup.picasso"/>
1292: <service
1298: </service>
1299: <service
1300: android:name="com.google.android.datatransport.runtime.scheduling.jobscheduling.JobInfoSchedulerService"
1301: android:permission="android.permission.BIND_JOB_SERVICE"
1303: <receiver
1304: android:name="com.google.android.datatransport.runtime.scheduling.jobscheduling.AlarmManagerSchedulerBroadcastReceiver"
1309: android:authorities="instagram.video.downloader.story.saver.ig.mbcomponentlifcycleprovider"/>
1310: <activity
1312: android:name="com.mbridge.msdk.config.activity.MBRewardVideoActivity"
1316: <activity
1317: android:theme="@style/mbridge_transparent_common_activity_style"
1318: android:name="com.mbridge.msdk.activity.MBCommonActivity"
1321: <activity android:name="com.mbridge.msdk.out.LoadingActivity"/>
1322: <activity
1324: android:name="com.mbridge.msdk.reward.player.MBRewardVideoActivity"
1326: <receiver
1327: android:name="com.mbridge.msdk.foundation.same.broadcast.NetWorkChangeReceiver"
1332: </receiver>
1333: <activity
1335: android:name="com.vungle.warren.ui.VungleActivity"
1338: <activity
1340: android:name="com.google.android.play.core.common.PlayCoreDialogWrapperActivity"
1343: <activity
1345: android:name="com.secmtp.sdk.core.activity.ATGdprAuthActivity"
1352: android:authorities="instagram.video.downloader.story.saver.ig.secmtp.initatprovider"/>
1353: <activity
1355: android:name="com.secmtp.sdk.core.common.inner.p261ui.ATLandscapeActivity"
1359: <activity
1361: android:name="com.secmtp.sdk.core.common.inner.p261ui.ATPortraitActivity"
1365: <activity
1367: android:name="com.secmtp.sdk.core.common.inner.p261ui.ATLandscapeTranslucentActivity"
1371: <activity
1373: android:name="com.secmtp.sdk.core.common.inner.p261ui.ATPortraitTranslucentActivity"
1377: <activity
1379: android:name="com.secmtp.sdk.core.common.inner.p261ui.activity.ATMixSplashActivity"
1383: <activity
1385: android:name="com.smartdigimkt.sdk.basead.p459ui.ATLandscapeActivity"
1389: <activity
1391: android:name="com.smartdigimkt.sdk.basead.p459ui.ATPortraitActivity"
1395: <activity
1397: android:name="com.smartdigimkt.sdk.basead.p459ui.ATLandscapeTranslucentActivity"
1401: <activity
1403: android:name="com.smartdigimkt.sdk.basead.p459ui.ATPortraitTranslucentActivity"
1407: <activity
1409: android:name="com.smartdigimkt.sdk.basead.p459ui.web.WebLandPageActivity"
1414: <activity
1416: android:name="com.smartdigimkt.sdk.basead.p459ui.RewardExitConfirmDialogActivity"
1421: android:authorities="instagram.video.downloader.story.saver.ig.sdm.initatprovider"/>
1422: <activity
1424: android:name="com.tradplus.ads.mgr.interstitial.views.InterNativeActivity"
1428: <activity
1430: android:name="com.tradplus.ads.mgr.interstitial.views.InterNativeAPI26Activity"
1434: <activity
1435: android:name="com.pairip.licensecheck.LicenseActivity"