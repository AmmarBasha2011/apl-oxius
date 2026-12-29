Last updated: 2026-12-08

# مكتبة oxius للغة APL

مكتبة oxius للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oxius`.

## التثبيت

```
عمار مكتبة تحميل oxius
```

أو من داخل مشروعك:

```apl
استورد oxius
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `oxius`، فلازم تكون متسطبة:

```
pip install oxius
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 25، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وكسيوس_ذاكرة_مؤقتة_وكسيوس_ذاكرة_مؤقتة` | `oxius.cache.oxiusCache` | دالة |
| `وكسيوس_ذاكرة_مؤقتة_وكسيوس_ذاكرة_مؤقتة_أغلق` | `oxius.cache.oxiusCache.close` | دالة |
| `وكسيوس_ذاكرة_مؤقتة_وكسيوس_ذاكرة_مؤقتة_احذف` | `oxius.cache.oxiusCache.delete` | دالة |
| `وكسيوس_ذاكرة_مؤقتة_وكسيوس_ذاكرة_مؤقتة_امسح` | `oxius.cache.oxiusCache.clear` | دالة |
| `وكسيوس_ذاكرة_مؤقتة_وكسيوس_ذاكرة_مؤقتة_جلب` | `oxius.cache.oxiusCache.get` | دالة |
| `وكسيوس_ذاكرة_مؤقتة_وكسيوس_ذاكرة_مؤقتة_ضبط` | `oxius.cache.oxiusCache.set` | دالة |
| `وكسيوس_ذاكرة_مؤقتة_وكسيوس_ذاكرة_مؤقتة_كلينوب` | `oxius.cache.oxiusCache.cleanup` | دالة |
| `وكسيوس_ريسبونس_ريسبونس` | `oxius.response.Response` | دالة |
| `وكسيوس_ريسبونس_ريسبونس_جسون` | `oxius.response.Response.json` | دالة |
| `وكسيوس_ريسبونس_ريسبونس_نص` | `oxius.response.Response.text` | دالة |
| `وكسيوس_كلينت_كلينت_سيسيون` | `oxius.client.ClientSession` | دالة |
| `وكسيوس_كلينت_كلينت_سيسيون_أغلق` | `oxius.client.ClientSession.close` | دالة |
| `وكسيوس_كلينت_كلينت_سيسيون_احذف` | `oxius.client.ClientSession.delete` | دالة |
| `وكسيوس_كلينت_كلينت_سيسيون_بوت` | `oxius.client.ClientSession.put` | دالة |
| `وكسيوس_كلينت_كلينت_سيسيون_بوست` | `oxius.client.ClientSession.post` | دالة |
| `وكسيوس_كلينت_كلينت_سيسيون_جلب` | `oxius.client.ClientSession.get` | دالة |
| `وكسيوس_كلينت_كلينت_سيسيون_خيارات` | `oxius.client.ClientSession.options` | دالة |
| `وكسيوس_كلينت_كلينت_سيسيون_رأس` | `oxius.client.ClientSession.head` | دالة |
| `وكسيوس_كلينت_كلينت_سيسيون_ريكويست` | `oxius.client.ClientSession.request` | دالة |
| `وكسيوس_وتيلس_بويلد_هيديرس` | `oxius.utils.build_headers` | دالة |
| `وكسيوس_يكسيبتيونس_HTTP_استثناء` | `oxius.exceptions.HTTPException` | دالة |
| `وكسيوس_يكسيبتيونس_ديكود_استثناء` | `oxius.exceptions.DecodeException` | دالة |
| `وكسيوس_يكسيبتيونس_كونيكتيون_استثناء` | `oxius.exceptions.ConnectionException` | دالة |
| `وكسيوس_يكسيبتيونس_مهلة_استثناء` | `oxius.exceptions.TimeoutException` | دالة |
| `وكسيوس_يكسيبتيونس_وكسيوس_استثناء` | `oxius.exceptions.oxiusException` | دالة |
