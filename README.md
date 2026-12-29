Last updated: 2026-12-04

# مكتبة msgpack_python للغة APL

مكتبة msgpack للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `msgpack`.

## التثبيت

```
عمار مكتبة تحميل msgpack_python
```

أو من داخل مشروعك:

```apl
استورد msgpack
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `msgpack`، فلازم تكون متسطبة:

```
pip install msgpack-python
```

## الكلمات اللي بتضيفها

**55 عنصراً عربياً** (الدوال: 42، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مسجباك_باك` | `msgpack.pack` | دالة |
| `مسجباك_باكب` | `msgpack.packb` | دالة |
| `مسجباك_فالباك_باكير` | `msgpack.fallback.Packer` | دالة |
| `مسجباك_فالباك_باكير_باك` | `msgpack.fallback.Packer.pack` | دالة |
| `مسجباك_فالباك_باكير_باك_اري_هيدير` | `msgpack.fallback.Packer.pack_array_header` | دالة |
| `مسجباك_فالباك_باكير_باك_طبّق_أزواج` | `msgpack.fallback.Packer.pack_map_pairs` | دالة |
| `مسجباك_فالباك_باكير_باك_طبّق_هيدير` | `msgpack.fallback.Packer.pack_map_header` | دالة |
| `مسجباك_فالباك_باكير_باك_يكست_نوع` | `msgpack.fallback.Packer.pack_ext_type` | دالة |
| `مسجباك_فالباك_باكير_بايتات` | `msgpack.fallback.Packer.bytes` | دالة |
| `مسجباك_فالباك_باكير_ريسيت` | `msgpack.fallback.Packer.reset` | دالة |
| `مسجباك_فالباك_قاموس_يتيريتيمس` | `msgpack.fallback.dict_iteritems` | دالة |
| `مسجباك_فالباك_ونباك` | `msgpack.fallback.unpack` | دالة |
| `مسجباك_فالباك_ونباكب` | `msgpack.fallback.unpackb` | دالة |
| `مسجباك_فالباك_ونباكير` | `msgpack.fallback.Unpacker` | دالة |
| `مسجباك_فالباك_ونباكير_اقرأ_اري_هيدير` | `msgpack.fallback.Unpacker.read_array_header` | دالة |
| `مسجباك_فالباك_ونباكير_اقرأ_بايتات` | `msgpack.fallback.Unpacker.read_bytes` | دالة |
| `مسجباك_فالباك_ونباكير_اقرأ_طبّق_هيدير` | `msgpack.fallback.Unpacker.read_map_header` | دالة |
| `مسجباك_فالباك_ونباكير_التالي` | `msgpack.fallback.Unpacker.next` | دالة |
| `مسجباك_فالباك_ونباكير_تيل` | `msgpack.fallback.Unpacker.tell` | دالة |
| `مسجباك_فالباك_ونباكير_سكيب` | `msgpack.fallback.Unpacker.skip` | دالة |
| `مسجباك_فالباك_ونباكير_فيد` | `msgpack.fallback.Unpacker.feed` | دالة |
| `مسجباك_فالباك_ونباكير_ونباك` | `msgpack.fallback.Unpacker.unpack` | دالة |
| `مسجباك_ونباك` | `msgpack.unpack` | دالة |
| `مسجباك_يكست_تيميستامب` | `msgpack.ext.Timestamp` | دالة |
| `مسجباك_يكست_تيميستامب_إلى_بايتات` | `msgpack.ext.Timestamp.to_bytes` | دالة |
| `مسجباك_يكست_تيميستامب_إلى_تاريخ_ووقت` | `msgpack.ext.Timestamp.to_datetime` | دالة |
| `مسجباك_يكست_تيميستامب_إلى_ونيكس` | `msgpack.ext.Timestamp.to_unix` | دالة |
| `مسجباك_يكست_تيميستامب_إلى_ونيكس_نانو` | `msgpack.ext.Timestamp.to_unix_nano` | دالة |
| `مسجباك_يكست_تيميستامب_فروم_بايتات` | `msgpack.ext.Timestamp.from_bytes` | دالة |
| `مسجباك_يكست_تيميستامب_فروم_تاريخ_ووقت` | `msgpack.ext.Timestamp.from_datetime` | دالة |
| `مسجباك_يكست_تيميستامب_فروم_ونيكس` | `msgpack.ext.Timestamp.from_unix` | دالة |
| `مسجباك_يكست_تيميستامب_فروم_ونيكس_نانو` | `msgpack.ext.Timestamp.from_unix_nano` | دالة |
| `مسجباك_يكست_نوع` | `msgpack.ExtType` | دالة |
| `مسجباك_يكست_يكست_نوع` | `msgpack.ext.ExtType` | دالة |
| `مسجباك_يكسيبتيونس_اوت_من_بيانات` | `msgpack.exceptions.OutOfData` | دالة |
| `مسجباك_يكسيبتيونس_باك_استثناء` | `msgpack.exceptions.PackException` | دالة |
| `مسجباك_يكسيبتيونس_باك_قيمة_خطأ` | `msgpack.exceptions.PackValueError` | دالة |
| `مسجباك_يكسيبتيونس_باك_وفيرفلو_خطأ` | `msgpack.exceptions.PackOverflowError` | دالة |
| `مسجباك_يكسيبتيونس_بوفير_فول` | `msgpack.exceptions.BufferFull` | دالة |
| `مسجباك_يكسيبتيونس_ونباك_استثناء` | `msgpack.exceptions.UnpackException` | دالة |
| `مسجباك_يكسيبتيونس_ونباك_قيمة_خطأ` | `msgpack.exceptions.UnpackValueError` | دالة |
| `مسجباك_يكسيبتيونس_يكسترا_بيانات` | `msgpack.exceptions.ExtraData` | دالة |
| `مسجباك_فالباك_EX_READ_ARRAY_هيدير` | `msgpack.fallback.EX_READ_ARRAY_HEADER` | ثابت |
| `مسجباك_فالباك_EX_READ_MAP_هيدير` | `msgpack.fallback.EX_READ_MAP_HEADER` | ثابت |
| `مسجباك_فالباك_EX_SKIP` | `msgpack.fallback.EX_SKIP` | ثابت |
| `مسجباك_فالباك_EX_كونستروكت` | `msgpack.fallback.EX_CONSTRUCT` | ثابت |
| `مسجباك_فالباك_PY3` | `msgpack.fallback.PY3` | ثابت |
| `مسجباك_فالباك_TYPE_ARRAY` | `msgpack.fallback.TYPE_ARRAY` | ثابت |
| `مسجباك_فالباك_TYPE_BIN` | `msgpack.fallback.TYPE_BIN` | ثابت |
| `مسجباك_فالباك_TYPE_EXT` | `msgpack.fallback.TYPE_EXT` | ثابت |
| `مسجباك_فالباك_TYPE_MAP` | `msgpack.fallback.TYPE_MAP` | ثابت |
| `مسجباك_فالباك_TYPE_RAW` | `msgpack.fallback.TYPE_RAW` | ثابت |
| `مسجباك_فالباك_TYPE_يميديات` | `msgpack.fallback.TYPE_IMMEDIATE` | ثابت |
| `مسجباك_فالباك_USING_سترينجبويلدير` | `msgpack.fallback.USING_STRINGBUILDER` | ثابت |
| `مسجباك_فالباك_افتراضي_ريكورس_LIMIT` | `msgpack.fallback.DEFAULT_RECURSE_LIMIT` | ثابت |
