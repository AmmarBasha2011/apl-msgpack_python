"""مولّد تلقائياً — مكتبة msgpack_python لـ APL.

مكتبة msgpack للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية msgpack، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MSGPACK_PYTHON_FUNCS = {
    "مسجباك_باك": "msgpack.pack",
    "مسجباك_باكب": "msgpack.packb",
    "مسجباك_فالباك_باكير": "msgpack.fallback.Packer",
    "مسجباك_فالباك_باكير_باك": "msgpack.fallback.Packer.pack",
    "مسجباك_فالباك_باكير_باك_اري_هيدير": "msgpack.fallback.Packer.pack_array_header",
    "مسجباك_فالباك_باكير_باك_طبّق_أزواج": "msgpack.fallback.Packer.pack_map_pairs",
    "مسجباك_فالباك_باكير_باك_طبّق_هيدير": "msgpack.fallback.Packer.pack_map_header",
    "مسجباك_فالباك_باكير_باك_يكست_نوع": "msgpack.fallback.Packer.pack_ext_type",
    "مسجباك_فالباك_باكير_بايتات": "msgpack.fallback.Packer.bytes",
    "مسجباك_فالباك_باكير_ريسيت": "msgpack.fallback.Packer.reset",
    "مسجباك_فالباك_قاموس_يتيريتيمس": "msgpack.fallback.dict_iteritems",
    "مسجباك_فالباك_ونباك": "msgpack.fallback.unpack",
    "مسجباك_فالباك_ونباكب": "msgpack.fallback.unpackb",
    "مسجباك_فالباك_ونباكير": "msgpack.fallback.Unpacker",
    "مسجباك_فالباك_ونباكير_اقرأ_اري_هيدير": "msgpack.fallback.Unpacker.read_array_header",
    "مسجباك_فالباك_ونباكير_اقرأ_بايتات": "msgpack.fallback.Unpacker.read_bytes",
    "مسجباك_فالباك_ونباكير_اقرأ_طبّق_هيدير": "msgpack.fallback.Unpacker.read_map_header",
    "مسجباك_فالباك_ونباكير_التالي": "msgpack.fallback.Unpacker.next",
    "مسجباك_فالباك_ونباكير_تيل": "msgpack.fallback.Unpacker.tell",
    "مسجباك_فالباك_ونباكير_سكيب": "msgpack.fallback.Unpacker.skip",
    "مسجباك_فالباك_ونباكير_فيد": "msgpack.fallback.Unpacker.feed",
    "مسجباك_فالباك_ونباكير_ونباك": "msgpack.fallback.Unpacker.unpack",
    "مسجباك_ونباك": "msgpack.unpack",
    "مسجباك_يكست_تيميستامب": "msgpack.ext.Timestamp",
    "مسجباك_يكست_تيميستامب_إلى_بايتات": "msgpack.ext.Timestamp.to_bytes",
    "مسجباك_يكست_تيميستامب_إلى_تاريخ_ووقت": "msgpack.ext.Timestamp.to_datetime",
    "مسجباك_يكست_تيميستامب_إلى_ونيكس": "msgpack.ext.Timestamp.to_unix",
    "مسجباك_يكست_تيميستامب_إلى_ونيكس_نانو": "msgpack.ext.Timestamp.to_unix_nano",
    "مسجباك_يكست_تيميستامب_فروم_بايتات": "msgpack.ext.Timestamp.from_bytes",
    "مسجباك_يكست_تيميستامب_فروم_تاريخ_ووقت": "msgpack.ext.Timestamp.from_datetime",
    "مسجباك_يكست_تيميستامب_فروم_ونيكس": "msgpack.ext.Timestamp.from_unix",
    "مسجباك_يكست_تيميستامب_فروم_ونيكس_نانو": "msgpack.ext.Timestamp.from_unix_nano",
    "مسجباك_يكست_نوع": "msgpack.ExtType",
    "مسجباك_يكست_يكست_نوع": "msgpack.ext.ExtType",
    "مسجباك_يكسيبتيونس_اوت_من_بيانات": "msgpack.exceptions.OutOfData",
    "مسجباك_يكسيبتيونس_باك_استثناء": "msgpack.exceptions.PackException",
    "مسجباك_يكسيبتيونس_باك_قيمة_خطأ": "msgpack.exceptions.PackValueError",
    "مسجباك_يكسيبتيونس_باك_وفيرفلو_خطأ": "msgpack.exceptions.PackOverflowError",
    "مسجباك_يكسيبتيونس_بوفير_فول": "msgpack.exceptions.BufferFull",
    "مسجباك_يكسيبتيونس_ونباك_استثناء": "msgpack.exceptions.UnpackException",
    "مسجباك_يكسيبتيونس_ونباك_قيمة_خطأ": "msgpack.exceptions.UnpackValueError",
    "مسجباك_يكسيبتيونس_يكسترا_بيانات": "msgpack.exceptions.ExtraData",
}

MSGPACK_PYTHON_CONSTS = {
    "مسجباك_فالباك_EX_READ_ARRAY_هيدير": "msgpack.fallback.EX_READ_ARRAY_HEADER",
    "مسجباك_فالباك_EX_READ_MAP_هيدير": "msgpack.fallback.EX_READ_MAP_HEADER",
    "مسجباك_فالباك_EX_SKIP": "msgpack.fallback.EX_SKIP",
    "مسجباك_فالباك_EX_كونستروكت": "msgpack.fallback.EX_CONSTRUCT",
    "مسجباك_فالباك_PY3": "msgpack.fallback.PY3",
    "مسجباك_فالباك_TYPE_ARRAY": "msgpack.fallback.TYPE_ARRAY",
    "مسجباك_فالباك_TYPE_BIN": "msgpack.fallback.TYPE_BIN",
    "مسجباك_فالباك_TYPE_EXT": "msgpack.fallback.TYPE_EXT",
    "مسجباك_فالباك_TYPE_MAP": "msgpack.fallback.TYPE_MAP",
    "مسجباك_فالباك_TYPE_RAW": "msgpack.fallback.TYPE_RAW",
    "مسجباك_فالباك_TYPE_يميديات": "msgpack.fallback.TYPE_IMMEDIATE",
    "مسجباك_فالباك_USING_سترينجبويلدير": "msgpack.fallback.USING_STRINGBUILDER",
    "مسجباك_فالباك_افتراضي_ريكورس_LIMIT": "msgpack.fallback.DEFAULT_RECURSE_LIMIT",
}

IMPORT_MODULES = ['msgpack', 'msgpack.exceptions', 'msgpack.ext', 'msgpack.fallback']
IMPORT_CHECK = r"(?<![\w.])(?:msgpack)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MSGPACK_PYTHON_HELP = [
    "# msgpack_python - مكتبة msgpack للغة APL",
]

_MSGPACK_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _msgpack_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MSGPACK_PYTHON_CONSTS:
        return MSGPACK_PYTHON_CONSTS[word]
    if word in MSGPACK_PYTHON_FUNCS:
        return MSGPACK_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MSGPACK_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MSGPACK_PYTHON_TOKEN.sub(_msgpack_python_replace, text)
