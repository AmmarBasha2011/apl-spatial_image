"""مولّد تلقائياً — مكتبة spatial_image لـ APL.

مكتبة spatial_image للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spatial_image، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPATIAL_IMAGE_FUNCS = {
    "سباتيال_يماج_C_اكسيس": "spatial_image.CAxis",
    "سباتيال_يماج_T_اكسيس": "spatial_image.TAxis",
    "سباتيال_يماج_X_اكسيس": "spatial_image.XAxis",
    "سباتيال_يماج_Y_اكسيس": "spatial_image.YAxis",
    "سباتيال_يماج_Z_اكسيس": "spatial_image.ZAxis",
    "سباتيال_يماج_إلى_سباتيال_يماج": "spatial_image.to_spatial_image",
    "سباتيال_يماج_سباتيال_يماج": "spatial_image.SpatialImage",
    "سباتيال_يماج_سباتيال_يماج_CX_بيانات_كلاس": "spatial_image.SpatialImageCXDataClass",
    "سباتيال_يماج_سباتيال_يماج_CYX_بيانات_كلاس": "spatial_image.SpatialImageCYXDataClass",
    "سباتيال_يماج_سباتيال_يماج_CZYX_بيانات_كلاس": "spatial_image.SpatialImageCZYXDataClass",
    "سباتيال_يماج_سباتيال_يماج_TCX_بيانات_كلاس": "spatial_image.SpatialImageTCXDataClass",
    "سباتيال_يماج_سباتيال_يماج_TCYX_بيانات_كلاس": "spatial_image.SpatialImageTCYXDataClass",
    "سباتيال_يماج_سباتيال_يماج_TCZYX_بيانات_كلاس": "spatial_image.SpatialImageTCZYXDataClass",
    "سباتيال_يماج_سباتيال_يماج_TXC_بيانات_كلاس": "spatial_image.SpatialImageTXCDataClass",
    "سباتيال_يماج_سباتيال_يماج_TX_بيانات_كلاس": "spatial_image.SpatialImageTXDataClass",
    "سباتيال_يماج_سباتيال_يماج_TYXC_بيانات_كلاس": "spatial_image.SpatialImageTYXCDataClass",
    "سباتيال_يماج_سباتيال_يماج_TYX_بيانات_كلاس": "spatial_image.SpatialImageTYXDataClass",
    "سباتيال_يماج_سباتيال_يماج_TZYXC_بيانات_كلاس": "spatial_image.SpatialImageTZYXCDataClass",
    "سباتيال_يماج_سباتيال_يماج_TZYX_بيانات_كلاس": "spatial_image.SpatialImageTZYXDataClass",
    "سباتيال_يماج_سباتيال_يماج_XC_بيانات_كلاس": "spatial_image.SpatialImageXCDataClass",
    "سباتيال_يماج_سباتيال_يماج_X_بيانات_كلاس": "spatial_image.SpatialImageXDataClass",
    "سباتيال_يماج_سباتيال_يماج_YXC_بيانات_كلاس": "spatial_image.SpatialImageYXCDataClass",
    "سباتيال_يماج_سباتيال_يماج_YX_بيانات_كلاس": "spatial_image.SpatialImageYXDataClass",
    "سباتيال_يماج_سباتيال_يماج_ZYXC_بيانات_كلاس": "spatial_image.SpatialImageZYXCDataClass",
    "سباتيال_يماج_سباتيال_يماج_ZYX_بيانات_كلاس": "spatial_image.SpatialImageZYXDataClass",
    "سباتيال_يماج_سباتيال_يماج_بيانات_كلاس": "spatial_image.SpatialImageDataClass",
    "سباتيال_يماج_سباتيال_يماج_سيرتشسورتيد": "spatial_image.SpatialImage.searchsorted",
    "سباتيال_يماج_سباتيال_يماج_عنصر": "spatial_image.SpatialImage.item",
    "سباتيال_يماج_هل_سباتيال_يماج": "spatial_image.is_spatial_image",
}

SPATIAL_IMAGE_CONSTS = {
}

IMPORT_MODULES = ['spatial_image']
IMPORT_CHECK = r"(?<![\w.])(?:spatial_image)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPATIAL_IMAGE_HELP = [
    "# spatial_image - مكتبة spatial_image للغة APL",
]

_SPATIAL_IMAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spatial_image_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPATIAL_IMAGE_CONSTS:
        return SPATIAL_IMAGE_CONSTS[word]
    if word in SPATIAL_IMAGE_FUNCS:
        return SPATIAL_IMAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPATIAL_IMAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPATIAL_IMAGE_TOKEN.sub(_spatial_image_replace, text)
