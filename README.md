Last updated: 2026-12-15

# مكتبة gradium للغة APL

مكتبة gradium للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gradium`.

## التثبيت

```
عمار مكتبة تحميل gradium
```

أو من داخل مشروعك:

```apl
استورد gradium
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gradium`، فلازم تكون متسطبة:

```
pip install gradium
```

## الكلمات اللي بتضيفها

**94 عنصراً عربياً** (الدوال: 88، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جراديوم_تدفق_S_2_س` | `gradium.stream.S2s` | دالة |
| `جراديوم_تدفق_S_2_س_انتظار_فور_ريدي` | `gradium.stream.S2s.wait_for_ready` | دالة |
| `جراديوم_تدفق_S_2_س_ريكف` | `gradium.stream.S2s.recv` | دالة |
| `جراديوم_تدفق_S_2_س_سيند_اوديو` | `gradium.stream.S2s.send_audio` | دالة |
| `جراديوم_تدفق_S_2_س_سيند_سيتوب` | `gradium.stream.S2s.send_setup` | دالة |
| `جراديوم_تدفق_S_2_س_سيند_يوس` | `gradium.stream.S2s.send_eos` | دالة |
| `جراديوم_تدفق_تس` | `gradium.stream.Tts` | دالة |
| `جراديوم_تدفق_تس_انتظار_فور_ريدي` | `gradium.stream.Tts.wait_for_ready` | دالة |
| `جراديوم_تدفق_تس_ريكف` | `gradium.stream.Tts.recv` | دالة |
| `جراديوم_تدفق_تس_سيند_سيتوب` | `gradium.stream.Tts.send_setup` | دالة |
| `جراديوم_تدفق_تس_سيند_نص` | `gradium.stream.Tts.send_text` | دالة |
| `جراديوم_تدفق_تس_سيند_يوس` | `gradium.stream.Tts.send_eos` | دالة |
| `جراديوم_تدفق_راو_اوديو_مقطع` | `gradium.stream.RawAudioChunk` | دالة |
| `جراديوم_تدفق_ست` | `gradium.stream.Stt` | دالة |
| `جراديوم_تدفق_ست_انتظار_فور_ريدي` | `gradium.stream.Stt.wait_for_ready` | دالة |
| `جراديوم_تدفق_ست_ريكف` | `gradium.stream.Stt.recv` | دالة |
| `جراديوم_تدفق_ست_سيند_اوديو` | `gradium.stream.Stt.send_audio` | دالة |
| `جراديوم_تدفق_ست_سيند_سيتوب` | `gradium.stream.Stt.send_setup` | دالة |
| `جراديوم_تدفق_ست_سيند_فلوش` | `gradium.stream.Stt.send_flush` | دالة |
| `جراديوم_تدفق_ست_سيند_يوس` | `gradium.stream.Stt.send_eos` | دالة |
| `جراديوم_سبيتش_STT_تدفق` | `gradium.speech.STTStream` | دالة |
| `جراديوم_سبيتش_STT_تدفق_تكرار_نص` | `gradium.speech.STTStream.iter_text` | دالة |
| `جراديوم_سبيتش_STT_سيتوب` | `gradium.speech.STTSetup` | دالة |
| `جراديوم_سبيتش_STT_نتيجة` | `gradium.speech.STTResult` | دالة |
| `جراديوم_سبيتش_S_2_S_تدفق` | `gradium.speech.S2SStream` | دالة |
| `جراديوم_سبيتش_S_2_S_تدفق_تكرار_اوديو` | `gradium.speech.S2SStream.iter_audio` | دالة |
| `جراديوم_سبيتش_S_2_S_تدفق_تكرار_يفينتس` | `gradium.speech.S2SStream.iter_events` | دالة |
| `جراديوم_سبيتش_S_2_S_سيتوب` | `gradium.speech.S2SSetup` | دالة |
| `جراديوم_سبيتش_S_2_S_نتيجة` | `gradium.speech.S2SResult` | دالة |
| `جراديوم_سبيتش_S_2_S_نتيجة_بكم` | `gradium.speech.S2SResult.pcm` | دالة |
| `جراديوم_سبيتش_S_2_S_نتيجة_بكم_16` | `gradium.speech.S2SResult.pcm16` | دالة |
| `جراديوم_سبيتش_TTS_تدفق` | `gradium.speech.TTSStream` | دالة |
| `جراديوم_سبيتش_TTS_تدفق_تكرار_بايتات` | `gradium.speech.TTSStream.iter_bytes` | دالة |
| `جراديوم_سبيتش_TTS_سيتوب` | `gradium.speech.TTSSetup` | دالة |
| `جراديوم_سبيتش_TTS_نتيجة` | `gradium.speech.TTSResult` | دالة |
| `جراديوم_سبيتش_TTS_نتيجة_بكم` | `gradium.speech.TTSResult.pcm` | دالة |
| `جراديوم_سبيتش_TTS_نتيجة_بكم_16` | `gradium.speech.TTSResult.pcm16` | دالة |
| `جراديوم_سبيتش_تس` | `gradium.speech.tts` | دالة |
| `جراديوم_سبيتش_تس_تدفق` | `gradium.speech.tts_stream` | دالة |
| `جراديوم_سبيتش_س_2_س` | `gradium.speech.s2s` | دالة |
| `جراديوم_سبيتش_س_2_س_تدفق` | `gradium.speech.s2s_stream` | دالة |
| `جراديوم_سبيتش_ست` | `gradium.speech.stt` | دالة |
| `جراديوم_سبيتش_ست_تدفق` | `gradium.speech.stt_stream` | دالة |
| `جراديوم_سبيتش_نص_ويث_تيميستامبس` | `gradium.speech.TextWithTimestamps` | دالة |
| `جراديوم_فويسيس_إنشاء` | `gradium.voices.create` | دالة |
| `جراديوم_فويسيس_احذف` | `gradium.voices.delete` | دالة |
| `جراديوم_فويسيس_تس` | `gradium.voices.tts` | دالة |
| `جراديوم_فويسيس_جلب` | `gradium.voices.get` | دالة |
| `جراديوم_فويسيس_جينيرات` | `gradium.voices.generate` | دالة |
| `جراديوم_فويسيس_حدّث` | `gradium.voices.update` | دالة |
| `جراديوم_فويسيس_فروم_يمبيدينج` | `gradium.voices.from_embedding` | دالة |
| `جراديوم_فويسيس_يمبيدينج_جلب` | `gradium.voices.embedding_get` | دالة |
| `جراديوم_كلي_شغّل_تس` | `gradium.cli.run_tts` | دالة |
| `جراديوم_كلي_شغّل_ست` | `gradium.cli.run_stt` | دالة |
| `جراديوم_كلي_مين` | `gradium.cli.main` | دالة |
| `جراديوم_كلي_ينفير_فورمات_فروم_فيلينام` | `gradium.cli.infer_format_from_filename` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت` | `gradium.client.GradiumClient` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_احذف` | `gradium.client.GradiumClient.delete` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_بوت` | `gradium.client.GradiumClient.put` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_بوست` | `gradium.client.GradiumClient.post` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_تدفق` | `gradium.client.GradiumClient.stream` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_تس` | `gradium.client.GradiumClient.tts` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_تس_تدفق` | `gradium.client.GradiumClient.tts_stream` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_تس_ريلتيم` | `gradium.client.GradiumClient.tts_realtime` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_جلب` | `gradium.client.GradiumClient.get` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_س_2_س` | `gradium.client.GradiumClient.s2s` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_س_2_س_تدفق` | `gradium.client.GradiumClient.s2s_stream` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_س_2_س_ريلتيم` | `gradium.client.GradiumClient.s2s_realtime` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_ست` | `gradium.client.GradiumClient.stt` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_ست_تدفق` | `gradium.client.GradiumClient.stt_stream` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_ست_ريلتيم` | `gradium.client.GradiumClient.stt_realtime` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_فويك_إنشاء` | `gradium.client.GradiumClient.voice_create` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_فويك_احذف` | `gradium.client.GradiumClient.voice_delete` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_فويك_تس` | `gradium.client.GradiumClient.voice_tts` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_فويك_جلب` | `gradium.client.GradiumClient.voice_get` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_فويك_جينيرات` | `gradium.client.GradiumClient.voice_generate` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_فويك_حدّث` | `gradium.client.GradiumClient.voice_update` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_فويك_فروم_يمبيدينج` | `gradium.client.GradiumClient.voice_from_embedding` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_فويك_قائمة` | `gradium.client.GradiumClient.voice_list` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_فويك_يمبيدينج_جلب` | `gradium.client.GradiumClient.voice_embedding_get` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_كريديتس` | `gradium.client.GradiumClient.credits` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_وس` | `gradium.client.GradiumClient.ws` | دالة |
| `جراديوم_كلينت_جراديوم_كلينت_وساج_سوماري` | `gradium.client.GradiumClient.usage_summary` | دالة |
| `جراديوم_كلينت_ريسيف` | `gradium.client.receive` | دالة |
| `جراديوم_كلينت_سيند` | `gradium.client.send` | دالة |
| `جراديوم_كلينت_هاندل_سجل` | `gradium.client.handle_log` | دالة |
| `جراديوم_وساجيس_جلب` | `gradium.usages.get` | دالة |
| `جراديوم_وساجيس_سوماري` | `gradium.usages.summary` | دالة |
| `جراديوم_فويسيس_POST_TTS_ROUTE` | `gradium.voices.POST_TTS_ROUTE` | ثابت |
| `جراديوم_فويسيس_ROUTE` | `gradium.voices.ROUTE` | ثابت |
| `جراديوم_فويسيس_جينيراتور_ROUTE` | `gradium.voices.GENERATOR_ROUTE` | ثابت |
| `جراديوم_فويسيس_يمبيدينج_ID_بريفيكس` | `gradium.voices.EMBEDDING_ID_PREFIX` | ثابت |
| `جراديوم_كلينت_ساورك` | `gradium.client.SOURCE` | ثابت |
| `جراديوم_وساجيس_ROUTE` | `gradium.usages.ROUTE` | ثابت |
