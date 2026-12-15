"""مولّد تلقائياً — مكتبة gradium لـ APL.

مكتبة gradium للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gradium، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRADIUM_FUNCS = {
    "جراديوم_تدفق_S_2_س": "gradium.stream.S2s",
    "جراديوم_تدفق_S_2_س_انتظار_فور_ريدي": "gradium.stream.S2s.wait_for_ready",
    "جراديوم_تدفق_S_2_س_ريكف": "gradium.stream.S2s.recv",
    "جراديوم_تدفق_S_2_س_سيند_اوديو": "gradium.stream.S2s.send_audio",
    "جراديوم_تدفق_S_2_س_سيند_سيتوب": "gradium.stream.S2s.send_setup",
    "جراديوم_تدفق_S_2_س_سيند_يوس": "gradium.stream.S2s.send_eos",
    "جراديوم_تدفق_تس": "gradium.stream.Tts",
    "جراديوم_تدفق_تس_انتظار_فور_ريدي": "gradium.stream.Tts.wait_for_ready",
    "جراديوم_تدفق_تس_ريكف": "gradium.stream.Tts.recv",
    "جراديوم_تدفق_تس_سيند_سيتوب": "gradium.stream.Tts.send_setup",
    "جراديوم_تدفق_تس_سيند_نص": "gradium.stream.Tts.send_text",
    "جراديوم_تدفق_تس_سيند_يوس": "gradium.stream.Tts.send_eos",
    "جراديوم_تدفق_راو_اوديو_مقطع": "gradium.stream.RawAudioChunk",
    "جراديوم_تدفق_ست": "gradium.stream.Stt",
    "جراديوم_تدفق_ست_انتظار_فور_ريدي": "gradium.stream.Stt.wait_for_ready",
    "جراديوم_تدفق_ست_ريكف": "gradium.stream.Stt.recv",
    "جراديوم_تدفق_ست_سيند_اوديو": "gradium.stream.Stt.send_audio",
    "جراديوم_تدفق_ست_سيند_سيتوب": "gradium.stream.Stt.send_setup",
    "جراديوم_تدفق_ست_سيند_فلوش": "gradium.stream.Stt.send_flush",
    "جراديوم_تدفق_ست_سيند_يوس": "gradium.stream.Stt.send_eos",
    "جراديوم_سبيتش_STT_تدفق": "gradium.speech.STTStream",
    "جراديوم_سبيتش_STT_تدفق_تكرار_نص": "gradium.speech.STTStream.iter_text",
    "جراديوم_سبيتش_STT_سيتوب": "gradium.speech.STTSetup",
    "جراديوم_سبيتش_STT_نتيجة": "gradium.speech.STTResult",
    "جراديوم_سبيتش_S_2_S_تدفق": "gradium.speech.S2SStream",
    "جراديوم_سبيتش_S_2_S_تدفق_تكرار_اوديو": "gradium.speech.S2SStream.iter_audio",
    "جراديوم_سبيتش_S_2_S_تدفق_تكرار_يفينتس": "gradium.speech.S2SStream.iter_events",
    "جراديوم_سبيتش_S_2_S_سيتوب": "gradium.speech.S2SSetup",
    "جراديوم_سبيتش_S_2_S_نتيجة": "gradium.speech.S2SResult",
    "جراديوم_سبيتش_S_2_S_نتيجة_بكم": "gradium.speech.S2SResult.pcm",
    "جراديوم_سبيتش_S_2_S_نتيجة_بكم_16": "gradium.speech.S2SResult.pcm16",
    "جراديوم_سبيتش_TTS_تدفق": "gradium.speech.TTSStream",
    "جراديوم_سبيتش_TTS_تدفق_تكرار_بايتات": "gradium.speech.TTSStream.iter_bytes",
    "جراديوم_سبيتش_TTS_سيتوب": "gradium.speech.TTSSetup",
    "جراديوم_سبيتش_TTS_نتيجة": "gradium.speech.TTSResult",
    "جراديوم_سبيتش_TTS_نتيجة_بكم": "gradium.speech.TTSResult.pcm",
    "جراديوم_سبيتش_TTS_نتيجة_بكم_16": "gradium.speech.TTSResult.pcm16",
    "جراديوم_سبيتش_تس": "gradium.speech.tts",
    "جراديوم_سبيتش_تس_تدفق": "gradium.speech.tts_stream",
    "جراديوم_سبيتش_س_2_س": "gradium.speech.s2s",
    "جراديوم_سبيتش_س_2_س_تدفق": "gradium.speech.s2s_stream",
    "جراديوم_سبيتش_ست": "gradium.speech.stt",
    "جراديوم_سبيتش_ست_تدفق": "gradium.speech.stt_stream",
    "جراديوم_سبيتش_نص_ويث_تيميستامبس": "gradium.speech.TextWithTimestamps",
    "جراديوم_فويسيس_إنشاء": "gradium.voices.create",
    "جراديوم_فويسيس_احذف": "gradium.voices.delete",
    "جراديوم_فويسيس_تس": "gradium.voices.tts",
    "جراديوم_فويسيس_جلب": "gradium.voices.get",
    "جراديوم_فويسيس_جينيرات": "gradium.voices.generate",
    "جراديوم_فويسيس_حدّث": "gradium.voices.update",
    "جراديوم_فويسيس_فروم_يمبيدينج": "gradium.voices.from_embedding",
    "جراديوم_فويسيس_يمبيدينج_جلب": "gradium.voices.embedding_get",
    "جراديوم_كلي_شغّل_تس": "gradium.cli.run_tts",
    "جراديوم_كلي_شغّل_ست": "gradium.cli.run_stt",
    "جراديوم_كلي_مين": "gradium.cli.main",
    "جراديوم_كلي_ينفير_فورمات_فروم_فيلينام": "gradium.cli.infer_format_from_filename",
    "جراديوم_كلينت_جراديوم_كلينت": "gradium.client.GradiumClient",
    "جراديوم_كلينت_جراديوم_كلينت_احذف": "gradium.client.GradiumClient.delete",
    "جراديوم_كلينت_جراديوم_كلينت_بوت": "gradium.client.GradiumClient.put",
    "جراديوم_كلينت_جراديوم_كلينت_بوست": "gradium.client.GradiumClient.post",
    "جراديوم_كلينت_جراديوم_كلينت_تدفق": "gradium.client.GradiumClient.stream",
    "جراديوم_كلينت_جراديوم_كلينت_تس": "gradium.client.GradiumClient.tts",
    "جراديوم_كلينت_جراديوم_كلينت_تس_تدفق": "gradium.client.GradiumClient.tts_stream",
    "جراديوم_كلينت_جراديوم_كلينت_تس_ريلتيم": "gradium.client.GradiumClient.tts_realtime",
    "جراديوم_كلينت_جراديوم_كلينت_جلب": "gradium.client.GradiumClient.get",
    "جراديوم_كلينت_جراديوم_كلينت_س_2_س": "gradium.client.GradiumClient.s2s",
    "جراديوم_كلينت_جراديوم_كلينت_س_2_س_تدفق": "gradium.client.GradiumClient.s2s_stream",
    "جراديوم_كلينت_جراديوم_كلينت_س_2_س_ريلتيم": "gradium.client.GradiumClient.s2s_realtime",
    "جراديوم_كلينت_جراديوم_كلينت_ست": "gradium.client.GradiumClient.stt",
    "جراديوم_كلينت_جراديوم_كلينت_ست_تدفق": "gradium.client.GradiumClient.stt_stream",
    "جراديوم_كلينت_جراديوم_كلينت_ست_ريلتيم": "gradium.client.GradiumClient.stt_realtime",
    "جراديوم_كلينت_جراديوم_كلينت_فويك_إنشاء": "gradium.client.GradiumClient.voice_create",
    "جراديوم_كلينت_جراديوم_كلينت_فويك_احذف": "gradium.client.GradiumClient.voice_delete",
    "جراديوم_كلينت_جراديوم_كلينت_فويك_تس": "gradium.client.GradiumClient.voice_tts",
    "جراديوم_كلينت_جراديوم_كلينت_فويك_جلب": "gradium.client.GradiumClient.voice_get",
    "جراديوم_كلينت_جراديوم_كلينت_فويك_جينيرات": "gradium.client.GradiumClient.voice_generate",
    "جراديوم_كلينت_جراديوم_كلينت_فويك_حدّث": "gradium.client.GradiumClient.voice_update",
    "جراديوم_كلينت_جراديوم_كلينت_فويك_فروم_يمبيدينج": "gradium.client.GradiumClient.voice_from_embedding",
    "جراديوم_كلينت_جراديوم_كلينت_فويك_قائمة": "gradium.client.GradiumClient.voice_list",
    "جراديوم_كلينت_جراديوم_كلينت_فويك_يمبيدينج_جلب": "gradium.client.GradiumClient.voice_embedding_get",
    "جراديوم_كلينت_جراديوم_كلينت_كريديتس": "gradium.client.GradiumClient.credits",
    "جراديوم_كلينت_جراديوم_كلينت_وس": "gradium.client.GradiumClient.ws",
    "جراديوم_كلينت_جراديوم_كلينت_وساج_سوماري": "gradium.client.GradiumClient.usage_summary",
    "جراديوم_كلينت_ريسيف": "gradium.client.receive",
    "جراديوم_كلينت_سيند": "gradium.client.send",
    "جراديوم_كلينت_هاندل_سجل": "gradium.client.handle_log",
    "جراديوم_وساجيس_جلب": "gradium.usages.get",
    "جراديوم_وساجيس_سوماري": "gradium.usages.summary",
}

GRADIUM_CONSTS = {
    "جراديوم_فويسيس_POST_TTS_ROUTE": "gradium.voices.POST_TTS_ROUTE",
    "جراديوم_فويسيس_ROUTE": "gradium.voices.ROUTE",
    "جراديوم_فويسيس_جينيراتور_ROUTE": "gradium.voices.GENERATOR_ROUTE",
    "جراديوم_فويسيس_يمبيدينج_ID_بريفيكس": "gradium.voices.EMBEDDING_ID_PREFIX",
    "جراديوم_كلينت_ساورك": "gradium.client.SOURCE",
    "جراديوم_وساجيس_ROUTE": "gradium.usages.ROUTE",
}

IMPORT_MODULES = ['gradium', 'gradium.cli', 'gradium.client', 'gradium.speech', 'gradium.stream', 'gradium.usages', 'gradium.voices']
IMPORT_CHECK = r"(?<![\w.])(?:gradium)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRADIUM_HELP = [
    "# gradium - مكتبة gradium للغة APL",
]

_GRADIUM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gradium_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRADIUM_CONSTS:
        return GRADIUM_CONSTS[word]
    if word in GRADIUM_FUNCS:
        return GRADIUM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRADIUM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRADIUM_TOKEN.sub(_gradium_replace, text)
