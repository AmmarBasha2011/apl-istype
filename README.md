Last updated: 2026-12-20

# مكتبة istype للغة APL

مكتبة istype للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `istype`.

## التثبيت

```
عمار مكتبة تحميل istype
```

أو من داخل مشروعك:

```apl
استورد istype
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `istype`، فلازم تكون متسطبة:

```
pip install istype
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 26، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `أي_ستايب_طابق` | `istype.match` | دالة |
| `أي_ستايب_ينتيرنال_أي_سوبكلاس_تشيك` | `istype.internal.any.subclass_check` | دالة |
| `أي_ستايب_ينتيرنال_أي_ينستانك_تشيك` | `istype.internal.any.instance_check` | دالة |
| `أي_ستايب_ينتيرنال_تيبيفار_نوع_فار_معلومات` | `istype.internal.typevar.TypeVarInfo` | دالة |
| `أي_ستايب_ينتيرنال_تيبيفار_نوع_فار_معلومات_حدّث_نوع` | `istype.internal.typevar.TypeVarInfo.update_type` | دالة |
| `أي_ستايب_ينتيرنال_تيبيفار_ينستانك_تشيك` | `istype.internal.typevar.instance_check` | دالة |
| `أي_ستايب_ينتيرنال_جينيريك_الياس_اتحاد_ينستانك_تشيك` | `istype.internal.generic_alias.union_instance_check` | دالة |
| `أي_ستايب_ينتيرنال_جينيريك_الياس_صف_ينستانك_تشيك` | `istype.internal.generic_alias.tuple_instance_check` | دالة |
| `أي_ستايب_ينتيرنال_جينيريك_الياس_كلاس_فار_ينستانك_تشيك` | `istype.internal.generic_alias.class_var_instance_check` | دالة |
| `أي_ستايب_ينتيرنال_جينيريك_الياس_كوليكتيونس_ينستانك_تشيك` | `istype.internal.generic_alias.collections_instance_check` | دالة |
| `أي_ستايب_ينتيرنال_جينيريك_الياس_مابينج_ينستانك_تشيك` | `istype.internal.generic_alias.mapping_instance_check` | دالة |
| `أي_ستايب_ينتيرنال_جينيريك_الياس_نوع_ينستانك_تشيك` | `istype.internal.generic_alias.type_instance_check` | دالة |
| `أي_ستايب_ينتيرنال_صف_ينستانك_تشيك` | `istype.internal.tuple.instance_check` | دالة |
| `أي_ستايب_ينتيرنال_كومون_راوتير` | `istype.internal.common.Router` | دالة |
| `أي_ستايب_ينتيرنال_كومون_راوتير_جلب` | `istype.internal.common.Router.get` | دالة |
| `أي_ستايب_ينتيرنال_كومون_راوتير_راوت` | `istype.internal.common.Router.route` | دالة |
| `أي_ستايب_ينتيرنال_كومون_طابق_كونتيكست` | `istype.internal.common.MatchContext` | دالة |
| `أي_ستايب_ينتيرنال_كومون_طابق_كونتيكست_ثين_استدعاء` | `istype.internal.common.MatchContext.then_call` | دالة |
| `أي_ستايب_ينتيرنال_كومون_طابق_كونتيكست_كورينت_استدعاء` | `istype.internal.common.MatchContext.current_call` | دالة |
| `أي_ستايب_ينتيرنال_كومون_نوع_ماتشير` | `istype.internal.common.TypeMatcher` | دالة |
| `أي_ستايب_ينتيرنال_كومون_نوع_ماتشير_بيثون_سوبكلاستشيك` | `istype.internal.common.TypeMatcher.python_subclasscheck` | دالة |
| `أي_ستايب_ينتيرنال_كومون_نوع_ماتشير_بيثون_ينستانسيتشيك` | `istype.internal.common.TypeMatcher.python_instancecheck` | دالة |
| `أي_ستايب_ينتيرنال_كومون_نوع_ماتشير_هوك_سوبكلاس_تشيك` | `istype.internal.common.TypeMatcher.hook_subclass_check` | دالة |
| `أي_ستايب_ينتيرنال_كومون_نوع_ماتشير_هوك_ينستانك_تشيك` | `istype.internal.common.TypeMatcher.hook_instance_check` | دالة |
| `أي_ستايب_ينتيرنال_كومون_نوع_ماتشير_يسوبكلاس` | `istype.internal.common.TypeMatcher.issubclass` | دالة |
| `أي_ستايب_ينتيرنال_كومون_نوع_ماتشير_يسينستانك` | `istype.internal.common.TypeMatcher.isinstance` | دالة |
