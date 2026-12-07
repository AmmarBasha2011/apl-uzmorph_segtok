# مكتبة uzmorph_segtok للغة APL

مكتبة uzmorphsegtok للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `uzmorphsegtok`.

## التثبيت

```
عمار مكتبة تحميل uzmorph_segtok
```

أو من داخل مشروعك:

```apl
استورد uzmorphsegtok
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `uzmorphsegtok`، فلازم تكون متسطبة:

```
pip install uzmorph-segtok
```

## الكلمات اللي بتضيفها

**120 عنصراً عربياً** (الدوال: 106، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وزمورفسيجتوك_توكينيزيرس_HF_توكينيزير` | `uzmorphsegtok.tokenizers.HFTokenizer` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_HF_توكينيزير_توكينيز` | `uzmorphsegtok.tokenizers.HFTokenizer.tokenize` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_HF_توكينيزير_ديكود` | `uzmorphsegtok.tokenizers.HFTokenizer.decode` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_HF_توكينيزير_يد_إلى_توكين` | `uzmorphsegtok.tokenizers.HFTokenizer.id_to_token` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_HF_توكينيزير_يدس` | `uzmorphsegtok.tokenizers.HFTokenizer.ids` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_HF_توكينيزير_ينكود` | `uzmorphsegtok.tokenizers.HFTokenizer.encode` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_أدرج_باونداريس` | `uzmorphsegtok.tokenizers.insert_boundaries` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_بر_توكينيزير` | `uzmorphsegtok.tokenizers.pre_tokenizer` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_ترين_توكينيزير` | `uzmorphsegtok.tokenizers.train_tokenizer` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_حمّل_توكينيزيرس` | `uzmorphsegtok.tokenizers.load_tokenizers` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_حمّل_مورف_توكينيزير` | `uzmorphsegtok.tokenizers.load_morph_tokenizer` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_كلمة_كوتس` | `uzmorphsegtok.tokenizers.word_cuts` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_كوربوس_أسطر` | `uzmorphsegtok.tokenizers.corpus_lines` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_لوكال_توكينيزير` | `uzmorphsegtok.tokenizers.LocalTokenizer` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_لوكال_توكينيزير_توكينيز` | `uzmorphsegtok.tokenizers.LocalTokenizer.tokenize` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_لوكال_توكينيزير_ديكود` | `uzmorphsegtok.tokenizers.LocalTokenizer.decode` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_لوكال_توكينيزير_يد_إلى_توكين` | `uzmorphsegtok.tokenizers.LocalTokenizer.id_to_token` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_لوكال_توكينيزير_يدس` | `uzmorphsegtok.tokenizers.LocalTokenizer.ids` | دالة |
| `وزمورفسيجتوك_توكينيزيرس_لوكال_توكينيزير_ينكود` | `uzmorphsegtok.tokenizers.LocalTokenizer.encode` | دالة |
| `وزمورفسيجتوك_رول_سيج_CSE_سيج` | `uzmorphsegtok.rule_seg.CSESeg` | دالة |
| `وزمورفسيجتوك_رول_سيج_CSE_سيج_سكور` | `uzmorphsegtok.rule_seg.CSESeg.score` | دالة |
| `وزمورفسيجتوك_رول_سيج_CSE_سيج_سيجمينت` | `uzmorphsegtok.rule_seg.CSESeg.segment` | دالة |
| `وزمورفسيجتوك_رول_سيج_CSE_سيج_سيجمينت_الأطول` | `uzmorphsegtok.rule_seg.CSESeg.segment_longest` | دالة |
| `وزمورفسيجتوك_رول_سيج_CSE_سيج_سيجمينت_باراديجم` | `uzmorphsegtok.rule_seg.CSESeg.segment_paradigm` | دالة |
| `وزمورفسيجتوك_رول_سيج_باراديجم_إحصاءات` | `uzmorphsegtok.rule_seg.paradigm_stats` | دالة |
| `وزمورفسيجتوك_رول_سيج_سيجمينتاتيون` | `uzmorphsegtok.rule_seg.segmentation` | دالة |
| `وزمورفسيجتوك_رول_سيج_كانديداتيس` | `uzmorphsegtok.rule_seg.Candidates` | دالة |
| `وزمورفسيجتوك_رول_سيج_كانديداتيس_بوس_وك` | `uzmorphsegtok.rule_seg.Candidates.pos_ok` | دالة |
| `وزمورفسيجتوك_رول_سيج_كانديداتيس_ليكسيكال_ستيمس` | `uzmorphsegtok.rule_seg.Candidates.lexical_stems` | دالة |
| `وزمورفسيجتوك_رول_سيج_ليتيرس` | `uzmorphsegtok.rule_seg.letters` | دالة |
| `وزمورفسيجتوك_رول_سيج_هل_فويل_ليتير` | `uzmorphsegtok.rule_seg.is_vowel_letter` | دالة |
| `وزمورفسيجتوك_ريفيرينك_اجريمينت` | `uzmorphsegtok.reference.agreement` | دالة |
| `وزمورفسيجتوك_ريفيرينك_بويلد_ريفيرينك` | `uzmorphsegtok.reference.build_reference` | دالة |
| `وزمورفسيجتوك_ريفيرينك_ريفيرينك_سيجمينتاتيون` | `uzmorphsegtok.reference.reference_segmentation` | دالة |
| `وزمورفسيجتوك_ريفيرينك_ستيم_ريفيرينك` | `uzmorphsegtok.reference.stem_reference` | دالة |
| `وزمورفسيجتوك_ريفيرينك_ستيم_كوت` | `uzmorphsegtok.reference.stem_cut` | دالة |
| `وزمورفسيجتوك_ريفيرينك_كلمة_ليما` | `uzmorphsegtok.reference.word_lemma` | دالة |
| `وزمورفسيجتوك_سيجمينتيرس_CSE_سيجمينتير` | `uzmorphsegtok.segmenters.CSESegmenter` | دالة |
| `وزمورفسيجتوك_سيجمينتيرس_CSE_سيجمينتير_بريفيتش` | `uzmorphsegtok.segmenters.CSESegmenter.prefetch` | دالة |
| `وزمورفسيجتوك_سيجمينتيرس_CSE_سيجمينتير_سيجمينت` | `uzmorphsegtok.segmenters.CSESegmenter.segment` | دالة |
| `وزمورفسيجتوك_سيجمينتيرس_FEM_سيجمينتير` | `uzmorphsegtok.segmenters.FEMSegmenter` | دالة |
| `وزمورفسيجتوك_سيجمينتيرس_FEM_سيجمينتير_بريفيتش` | `uzmorphsegtok.segmenters.FEMSegmenter.prefetch` | دالة |
| `وزمورفسيجتوك_سيجمينتيرس_FEM_سيجمينتير_سيجمينت` | `uzmorphsegtok.segmenters.FEMSegmenter.segment` | دالة |
| `وزمورفسيجتوك_سيجمينتيرس_كانديداتيس` | `uzmorphsegtok.segmenters.candidates` | دالة |
| `وزمورفسيجتوك_سينثيتيك_جونكتيون` | `uzmorphsegtok.synthetic.junction` | دالة |
| `وزمورفسيجتوك_سينثيتيك_روت_بولس` | `uzmorphsegtok.synthetic.root_pools` | دالة |
| `وزمورفسيجتوك_سينثيتيك_سينثيتيك_كلمات` | `uzmorphsegtok.synthetic.synthetic_words` | دالة |
| `وزمورفسيجتوك_سينثيتيك_هل_ريستريكتيد` | `uzmorphsegtok.synthetic.is_restricted` | دالة |
| `وزمورفسيجتوك_سينثيتيك_هل_ليكسيكال` | `uzmorphsegtok.synthetic.is_lexical` | دالة |
| `وزمورفسيجتوك_فونولوجي_حرف_فيتوريس` | `uzmorphsegtok.phonology.char_features` | دالة |
| `وزمورفسيجتوك_فونولوجي_سيلابل_روليس` | `uzmorphsegtok.phonology.syllable_roles` | دالة |
| `وزمورفسيجتوك_فونولوجي_سيلابيفي` | `uzmorphsegtok.phonology.syllabify` | دالة |
| `وزمورفسيجتوك_فونولوجي_فون_كلاس` | `uzmorphsegtok.phonology.phon_class` | دالة |
| `وزمورفسيجتوك_فونولوجي_كور_ونيتس` | `uzmorphsegtok.phonology.cur_units` | دالة |
| `وزمورفسيجتوك_فونولوجي_ليتير_ونيتس` | `uzmorphsegtok.phonology.letter_units` | دالة |
| `وزمورفسيجتوك_فيمسيج_CRF` | `uzmorphsegtok.femseg.CRF` | دالة |
| `وزمورفسيجتوك_فيمسيج_CRF_بارامس` | `uzmorphsegtok.femseg.CRF.params` | دالة |
| `وزمورفسيجتوك_فيمسيج_CRF_فيتيربي` | `uzmorphsegtok.femseg.CRF.viterbi` | دالة |
| `وزمورفسيجتوك_فيمسيج_CRF_نل` | `uzmorphsegtok.femseg.CRF.nll` | دالة |
| `وزمورفسيجتوك_فيمسيج_FEM_سيج_وز` | `uzmorphsegtok.femseg.FEMSegUz` | دالة |
| `وزمورفسيجتوك_فيمسيج_FEM_سيج_وز_ديكود` | `uzmorphsegtok.femseg.FEMSegUz.decode` | دالة |
| `وزمورفسيجتوك_فيمسيج_FEM_سيج_وز_لوس` | `uzmorphsegtok.femseg.FEMSegUz.loss` | دالة |
| `وزمورفسيجتوك_فيمسيج_FEM_سيج_وز_يميسيونس` | `uzmorphsegtok.femseg.FEMSegUz.emissions` | دالة |
| `وزمورفسيجتوك_فيمسيج_بريديكت_كوتس` | `uzmorphsegtok.femseg.predict_cuts` | دالة |
| `وزمورفسيجتوك_فيمسيج_تاجس_إلى_كوتس` | `uzmorphsegtok.femseg.tags_to_cuts` | دالة |
| `وزمورفسيجتوك_فيمسيج_حرف_فوكاب` | `uzmorphsegtok.femseg.CharVocab` | دالة |
| `وزمورفسيجتوك_فيمسيج_حرف_فوكاب_ينكود` | `uzmorphsegtok.femseg.CharVocab.encode` | دالة |
| `وزمورفسيجتوك_فيمسيج_حمّل_موديل` | `uzmorphsegtok.femseg.load_model` | دالة |
| `وزمورفسيجتوك_فيمسيج_سيج_إلى_تاجس` | `uzmorphsegtok.femseg.seg_to_tags` | دالة |
| `وزمورفسيجتوك_فيمسيج_كس_تشانيل` | `uzmorphsegtok.femseg.cse_channel` | دالة |
| `وزمورفسيجتوك_فيمسيج_كوتس_إلى_تاجس` | `uzmorphsegtok.femseg.cuts_to_tags` | دالة |
| `وزمورفسيجتوك_فيمسيج_كولات` | `uzmorphsegtok.femseg.collate` | دالة |
| `وزمورفسيجتوك_فيمسيج_وميجا_كوتس` | `uzmorphsegtok.femseg.omega_cuts` | دالة |
| `وزمورفسيجتوك_فيمسيج_ينكود_كلمة` | `uzmorphsegtok.femseg.encode_word` | دالة |
| `وزمورفسيجتوك_كس_CSE` | `uzmorphsegtok.cse.CSE` | دالة |
| `وزمورفسيجتوك_كس_CSE_اناليسيس` | `uzmorphsegtok.cse.CSE.analyses` | دالة |
| `وزمورفسيجتوك_كس_اقرأ_روس` | `uzmorphsegtok.cse.read_rows` | دالة |
| `وزمورفسيجتوك_كس_اليجن` | `uzmorphsegtok.cse.align` | دالة |
| `وزمورفسيجتوك_كس_توكين_فاريانتس` | `uzmorphsegtok.cse.token_variants` | دالة |
| `وزمورفسيجتوك_كس_حمّل_ليكسيكون` | `uzmorphsegtok.cse.load_lexicon` | دالة |
| `وزمورفسيجتوك_كس_ديكومبوس_كل` | `uzmorphsegtok.cse.decompose_all` | دالة |
| `وزمورفسيجتوك_كس_ريليس` | `uzmorphsegtok.cse.realise` | دالة |
| `وزمورفسيجتوك_كس_ريليس_أجزاء` | `uzmorphsegtok.cse.realise_parts` | دالة |
| `وزمورفسيجتوك_كس_ستارتس_ويث_فويل` | `uzmorphsegtok.cse.starts_with_vowel` | دالة |
| `وزمورفسيجتوك_كس_سورفاك_فورمس` | `uzmorphsegtok.cse.surface_forms` | دالة |
| `وزمورفسيجتوك_كس_قسّم_ويث_ينفينتوري` | `uzmorphsegtok.cse.split_with_inventory` | دالة |
| `وزمورفسيجتوك_كس_نهاية_ويث_فويل` | `uzmorphsegtok.cse.ends_with_vowel` | دالة |
| `وزمورفسيجتوك_كس_هارمونيز` | `uzmorphsegtok.cse.harmonize` | دالة |
| `وزمورفسيجتوك_كس_يندينج_أجزاء` | `uzmorphsegtok.cse.ending_parts` | دالة |
| `وزمورفسيجتوك_ميتريكس_باونداري_سكوريس` | `uzmorphsegtok.metrics.boundary_scores` | دالة |
| `وزمورفسيجتوك_ميتريكس_باونداريس` | `uzmorphsegtok.metrics.boundaries` | دالة |
| `وزمورفسيجتوك_ميتريكس_برف` | `uzmorphsegtok.metrics.prf` | دالة |
| `وزمورفسيجتوك_ميتريكس_طول_إحصاءات` | `uzmorphsegtok.metrics.length_stats` | دالة |
| `وزمورفسيجتوك_ميتريكس_ليفينشتين` | `uzmorphsegtok.metrics.levenshtein` | دالة |
| `وزمورفسيجتوك_ميتريكس_مارك` | `uzmorphsegtok.metrics.mark` | دالة |
| `وزمورفسيجتوك_ميتريكس_ينفورماتيون_ميتريكس` | `uzmorphsegtok.metrics.information_metrics` | دالة |
| `وزمورفسيجتوك_نص_إلى_وفيسيال` | `uzmorphsegtok.text.to_official` | دالة |
| `وزمورفسيجتوك_نص_اقرأ_كونلو` | `uzmorphsegtok.text.read_conllu` | دالة |
| `وزمورفسيجتوك_نص_ستريب_ينفينيتيف` | `uzmorphsegtok.text.strip_infinitive` | دالة |
| `وزمورفسيجتوك_نص_قسّم_سينتينسيس` | `uzmorphsegtok.text.split_sentences` | دالة |
| `وزمورفسيجتوك_نص_كلمة_سبانس` | `uzmorphsegtok.text.word_spans` | دالة |
| `وزمورفسيجتوك_نص_كلين_سينتينك` | `uzmorphsegtok.text.clean_sentence` | دالة |
| `وزمورفسيجتوك_نص_نورماليز` | `uzmorphsegtok.text.normalize` | دالة |
| `وزمورفسيجتوك_نص_هل_كلمة` | `uzmorphsegtok.text.is_word` | دالة |
| `وزمورفسيجتوك_نص_ونيفي_ابوستروفيس` | `uzmorphsegtok.text.unify_apostrophes` | دالة |
| `وزمورفسيجتوك_نص_يملك_فوريجن_ليتير` | `uzmorphsegtok.text.has_foreign_letter` | دالة |
| `وزمورفسيجتوك_إعداد_CSE_CSV` | `uzmorphsegtok.config.CSE_CSV` | ثابت |
| `وزمورفسيجتوك_إعداد_DATA_DIR` | `uzmorphsegtok.config.DATA_DIR` | ثابت |
| `وزمورفسيجتوك_إعداد_SEG_DIR` | `uzmorphsegtok.config.SEG_DIR` | ثابت |
| `وزمورفسيجتوك_إعداد_TOK_DIR` | `uzmorphsegtok.config.TOK_DIR` | ثابت |
| `وزمورفسيجتوك_إعداد_باكاج_DIR` | `uzmorphsegtok.config.PACKAGE_DIR` | ثابت |
| `وزمورفسيجتوك_إعداد_كوربوس_DIR` | `uzmorphsegtok.config.CORPUS_DIR` | ثابت |
| `وزمورفسيجتوك_إعداد_ليكسيكون` | `uzmorphsegtok.config.LEXICON` | ثابت |
| `وزمورفسيجتوك_إعداد_موديلس_DIR` | `uzmorphsegtok.config.MODELS_DIR` | ثابت |
| `وزمورفسيجتوك_توكينيزيرس_DELIM` | `uzmorphsegtok.tokenizers.DELIM` | ثابت |
| `وزمورفسيجتوك_فيمسيج_B` | `uzmorphsegtok.femseg.B` | ثابت |
| `وزمورفسيجتوك_فيمسيج_E` | `uzmorphsegtok.femseg.E` | ثابت |
| `وزمورفسيجتوك_فيمسيج_M` | `uzmorphsegtok.femseg.M` | ثابت |
| `وزمورفسيجتوك_فيمسيج_S` | `uzmorphsegtok.femseg.S` | ثابت |
| `وزمورفسيجتوك_نص_ابوستروفيس` | `uzmorphsegtok.text.APOSTROPHES` | ثابت |
