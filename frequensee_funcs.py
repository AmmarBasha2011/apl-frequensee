"""مولّد تلقائياً — مكتبة frequensee لـ APL.

مكتبة frequensee للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية frequensee، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FREQUENSEE_FUNCS = {
    "فريكوينسي_إعداد_إعداد": "frequensee.config.Config",
    "فريكوينسي_اوديو_فيز_اوديو_فيسواليزير": "frequensee.audio_viz.AudioVisualizer",
    "فريكوينسي_اوديو_فيز_اوديو_فيسواليزير_إنشاء_بار_انيماتيون": "frequensee.audio_viz.AudioVisualizer.create_bar_animation",
    "فريكوينسي_اوديو_فيز_اوديو_فيسواليزير_إنشاء_فت_انيماتيون": "frequensee.audio_viz.AudioVisualizer.create_fft_animation",
    "فريكوينسي_اوديو_فيز_اوديو_فيسواليزير_حمّل": "frequensee.audio_viz.AudioVisualizer.load",
    "فريكوينسي_اوديو_فيز_اوديو_فيسواليزير_حمّل_إعداد": "frequensee.audio_viz.AudioVisualizer.load_config",
    "فريكوينسي_اوديو_فيز_اوديو_فيسواليزير_يكستراكت_جسون": "frequensee.audio_viz.AudioVisualizer.extract_json",
    "فريكوينسي_كلي_مين_كلي": "frequensee.cli.main_cli",
}

FREQUENSEE_CONSTS = {
}

IMPORT_MODULES = ['frequensee', 'frequensee.audio_viz', 'frequensee.cli', 'frequensee.config', 'frequensee.writers']
IMPORT_CHECK = r"(?<![\w.])(?:frequensee)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FREQUENSEE_HELP = [
    "# frequensee - مكتبة frequensee للغة APL",
]

_FREQUENSEE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _frequensee_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FREQUENSEE_CONSTS:
        return FREQUENSEE_CONSTS[word]
    if word in FREQUENSEE_FUNCS:
        return FREQUENSEE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FREQUENSEE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FREQUENSEE_TOKEN.sub(_frequensee_replace, text)
