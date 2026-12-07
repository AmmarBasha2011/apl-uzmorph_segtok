"""مولّد تلقائياً — مكتبة uzmorph_segtok لـ APL.

مكتبة uzmorphsegtok للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية uzmorphsegtok، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UZMORPH_SEGTOK_FUNCS = {
    "وزمورفسيجتوك_توكينيزيرس_HF_توكينيزير": "uzmorphsegtok.tokenizers.HFTokenizer",
    "وزمورفسيجتوك_توكينيزيرس_HF_توكينيزير_توكينيز": "uzmorphsegtok.tokenizers.HFTokenizer.tokenize",
    "وزمورفسيجتوك_توكينيزيرس_HF_توكينيزير_ديكود": "uzmorphsegtok.tokenizers.HFTokenizer.decode",
    "وزمورفسيجتوك_توكينيزيرس_HF_توكينيزير_يد_إلى_توكين": "uzmorphsegtok.tokenizers.HFTokenizer.id_to_token",
    "وزمورفسيجتوك_توكينيزيرس_HF_توكينيزير_يدس": "uzmorphsegtok.tokenizers.HFTokenizer.ids",
    "وزمورفسيجتوك_توكينيزيرس_HF_توكينيزير_ينكود": "uzmorphsegtok.tokenizers.HFTokenizer.encode",
    "وزمورفسيجتوك_توكينيزيرس_أدرج_باونداريس": "uzmorphsegtok.tokenizers.insert_boundaries",
    "وزمورفسيجتوك_توكينيزيرس_بر_توكينيزير": "uzmorphsegtok.tokenizers.pre_tokenizer",
    "وزمورفسيجتوك_توكينيزيرس_ترين_توكينيزير": "uzmorphsegtok.tokenizers.train_tokenizer",
    "وزمورفسيجتوك_توكينيزيرس_حمّل_توكينيزيرس": "uzmorphsegtok.tokenizers.load_tokenizers",
    "وزمورفسيجتوك_توكينيزيرس_حمّل_مورف_توكينيزير": "uzmorphsegtok.tokenizers.load_morph_tokenizer",
    "وزمورفسيجتوك_توكينيزيرس_كلمة_كوتس": "uzmorphsegtok.tokenizers.word_cuts",
    "وزمورفسيجتوك_توكينيزيرس_كوربوس_أسطر": "uzmorphsegtok.tokenizers.corpus_lines",
    "وزمورفسيجتوك_توكينيزيرس_لوكال_توكينيزير": "uzmorphsegtok.tokenizers.LocalTokenizer",
    "وزمورفسيجتوك_توكينيزيرس_لوكال_توكينيزير_توكينيز": "uzmorphsegtok.tokenizers.LocalTokenizer.tokenize",
    "وزمورفسيجتوك_توكينيزيرس_لوكال_توكينيزير_ديكود": "uzmorphsegtok.tokenizers.LocalTokenizer.decode",
    "وزمورفسيجتوك_توكينيزيرس_لوكال_توكينيزير_يد_إلى_توكين": "uzmorphsegtok.tokenizers.LocalTokenizer.id_to_token",
    "وزمورفسيجتوك_توكينيزيرس_لوكال_توكينيزير_يدس": "uzmorphsegtok.tokenizers.LocalTokenizer.ids",
    "وزمورفسيجتوك_توكينيزيرس_لوكال_توكينيزير_ينكود": "uzmorphsegtok.tokenizers.LocalTokenizer.encode",
    "وزمورفسيجتوك_رول_سيج_CSE_سيج": "uzmorphsegtok.rule_seg.CSESeg",
    "وزمورفسيجتوك_رول_سيج_CSE_سيج_سكور": "uzmorphsegtok.rule_seg.CSESeg.score",
    "وزمورفسيجتوك_رول_سيج_CSE_سيج_سيجمينت": "uzmorphsegtok.rule_seg.CSESeg.segment",
    "وزمورفسيجتوك_رول_سيج_CSE_سيج_سيجمينت_الأطول": "uzmorphsegtok.rule_seg.CSESeg.segment_longest",
    "وزمورفسيجتوك_رول_سيج_CSE_سيج_سيجمينت_باراديجم": "uzmorphsegtok.rule_seg.CSESeg.segment_paradigm",
    "وزمورفسيجتوك_رول_سيج_باراديجم_إحصاءات": "uzmorphsegtok.rule_seg.paradigm_stats",
    "وزمورفسيجتوك_رول_سيج_سيجمينتاتيون": "uzmorphsegtok.rule_seg.segmentation",
    "وزمورفسيجتوك_رول_سيج_كانديداتيس": "uzmorphsegtok.rule_seg.Candidates",
    "وزمورفسيجتوك_رول_سيج_كانديداتيس_بوس_وك": "uzmorphsegtok.rule_seg.Candidates.pos_ok",
    "وزمورفسيجتوك_رول_سيج_كانديداتيس_ليكسيكال_ستيمس": "uzmorphsegtok.rule_seg.Candidates.lexical_stems",
    "وزمورفسيجتوك_رول_سيج_ليتيرس": "uzmorphsegtok.rule_seg.letters",
    "وزمورفسيجتوك_رول_سيج_هل_فويل_ليتير": "uzmorphsegtok.rule_seg.is_vowel_letter",
    "وزمورفسيجتوك_ريفيرينك_اجريمينت": "uzmorphsegtok.reference.agreement",
    "وزمورفسيجتوك_ريفيرينك_بويلد_ريفيرينك": "uzmorphsegtok.reference.build_reference",
    "وزمورفسيجتوك_ريفيرينك_ريفيرينك_سيجمينتاتيون": "uzmorphsegtok.reference.reference_segmentation",
    "وزمورفسيجتوك_ريفيرينك_ستيم_ريفيرينك": "uzmorphsegtok.reference.stem_reference",
    "وزمورفسيجتوك_ريفيرينك_ستيم_كوت": "uzmorphsegtok.reference.stem_cut",
    "وزمورفسيجتوك_ريفيرينك_كلمة_ليما": "uzmorphsegtok.reference.word_lemma",
    "وزمورفسيجتوك_سيجمينتيرس_CSE_سيجمينتير": "uzmorphsegtok.segmenters.CSESegmenter",
    "وزمورفسيجتوك_سيجمينتيرس_CSE_سيجمينتير_بريفيتش": "uzmorphsegtok.segmenters.CSESegmenter.prefetch",
    "وزمورفسيجتوك_سيجمينتيرس_CSE_سيجمينتير_سيجمينت": "uzmorphsegtok.segmenters.CSESegmenter.segment",
    "وزمورفسيجتوك_سيجمينتيرس_FEM_سيجمينتير": "uzmorphsegtok.segmenters.FEMSegmenter",
    "وزمورفسيجتوك_سيجمينتيرس_FEM_سيجمينتير_بريفيتش": "uzmorphsegtok.segmenters.FEMSegmenter.prefetch",
    "وزمورفسيجتوك_سيجمينتيرس_FEM_سيجمينتير_سيجمينت": "uzmorphsegtok.segmenters.FEMSegmenter.segment",
    "وزمورفسيجتوك_سيجمينتيرس_كانديداتيس": "uzmorphsegtok.segmenters.candidates",
    "وزمورفسيجتوك_سينثيتيك_جونكتيون": "uzmorphsegtok.synthetic.junction",
    "وزمورفسيجتوك_سينثيتيك_روت_بولس": "uzmorphsegtok.synthetic.root_pools",
    "وزمورفسيجتوك_سينثيتيك_سينثيتيك_كلمات": "uzmorphsegtok.synthetic.synthetic_words",
    "وزمورفسيجتوك_سينثيتيك_هل_ريستريكتيد": "uzmorphsegtok.synthetic.is_restricted",
    "وزمورفسيجتوك_سينثيتيك_هل_ليكسيكال": "uzmorphsegtok.synthetic.is_lexical",
    "وزمورفسيجتوك_فونولوجي_حرف_فيتوريس": "uzmorphsegtok.phonology.char_features",
    "وزمورفسيجتوك_فونولوجي_سيلابل_روليس": "uzmorphsegtok.phonology.syllable_roles",
    "وزمورفسيجتوك_فونولوجي_سيلابيفي": "uzmorphsegtok.phonology.syllabify",
    "وزمورفسيجتوك_فونولوجي_فون_كلاس": "uzmorphsegtok.phonology.phon_class",
    "وزمورفسيجتوك_فونولوجي_كور_ونيتس": "uzmorphsegtok.phonology.cur_units",
    "وزمورفسيجتوك_فونولوجي_ليتير_ونيتس": "uzmorphsegtok.phonology.letter_units",
    "وزمورفسيجتوك_فيمسيج_CRF": "uzmorphsegtok.femseg.CRF",
    "وزمورفسيجتوك_فيمسيج_CRF_بارامس": "uzmorphsegtok.femseg.CRF.params",
    "وزمورفسيجتوك_فيمسيج_CRF_فيتيربي": "uzmorphsegtok.femseg.CRF.viterbi",
    "وزمورفسيجتوك_فيمسيج_CRF_نل": "uzmorphsegtok.femseg.CRF.nll",
    "وزمورفسيجتوك_فيمسيج_FEM_سيج_وز": "uzmorphsegtok.femseg.FEMSegUz",
    "وزمورفسيجتوك_فيمسيج_FEM_سيج_وز_ديكود": "uzmorphsegtok.femseg.FEMSegUz.decode",
    "وزمورفسيجتوك_فيمسيج_FEM_سيج_وز_لوس": "uzmorphsegtok.femseg.FEMSegUz.loss",
    "وزمورفسيجتوك_فيمسيج_FEM_سيج_وز_يميسيونس": "uzmorphsegtok.femseg.FEMSegUz.emissions",
    "وزمورفسيجتوك_فيمسيج_بريديكت_كوتس": "uzmorphsegtok.femseg.predict_cuts",
    "وزمورفسيجتوك_فيمسيج_تاجس_إلى_كوتس": "uzmorphsegtok.femseg.tags_to_cuts",
    "وزمورفسيجتوك_فيمسيج_حرف_فوكاب": "uzmorphsegtok.femseg.CharVocab",
    "وزمورفسيجتوك_فيمسيج_حرف_فوكاب_ينكود": "uzmorphsegtok.femseg.CharVocab.encode",
    "وزمورفسيجتوك_فيمسيج_حمّل_موديل": "uzmorphsegtok.femseg.load_model",
    "وزمورفسيجتوك_فيمسيج_سيج_إلى_تاجس": "uzmorphsegtok.femseg.seg_to_tags",
    "وزمورفسيجتوك_فيمسيج_كس_تشانيل": "uzmorphsegtok.femseg.cse_channel",
    "وزمورفسيجتوك_فيمسيج_كوتس_إلى_تاجس": "uzmorphsegtok.femseg.cuts_to_tags",
    "وزمورفسيجتوك_فيمسيج_كولات": "uzmorphsegtok.femseg.collate",
    "وزمورفسيجتوك_فيمسيج_وميجا_كوتس": "uzmorphsegtok.femseg.omega_cuts",
    "وزمورفسيجتوك_فيمسيج_ينكود_كلمة": "uzmorphsegtok.femseg.encode_word",
    "وزمورفسيجتوك_كس_CSE": "uzmorphsegtok.cse.CSE",
    "وزمورفسيجتوك_كس_CSE_اناليسيس": "uzmorphsegtok.cse.CSE.analyses",
    "وزمورفسيجتوك_كس_اقرأ_روس": "uzmorphsegtok.cse.read_rows",
    "وزمورفسيجتوك_كس_اليجن": "uzmorphsegtok.cse.align",
    "وزمورفسيجتوك_كس_توكين_فاريانتس": "uzmorphsegtok.cse.token_variants",
    "وزمورفسيجتوك_كس_حمّل_ليكسيكون": "uzmorphsegtok.cse.load_lexicon",
    "وزمورفسيجتوك_كس_ديكومبوس_كل": "uzmorphsegtok.cse.decompose_all",
    "وزمورفسيجتوك_كس_ريليس": "uzmorphsegtok.cse.realise",
    "وزمورفسيجتوك_كس_ريليس_أجزاء": "uzmorphsegtok.cse.realise_parts",
    "وزمورفسيجتوك_كس_ستارتس_ويث_فويل": "uzmorphsegtok.cse.starts_with_vowel",
    "وزمورفسيجتوك_كس_سورفاك_فورمس": "uzmorphsegtok.cse.surface_forms",
    "وزمورفسيجتوك_كس_قسّم_ويث_ينفينتوري": "uzmorphsegtok.cse.split_with_inventory",
    "وزمورفسيجتوك_كس_نهاية_ويث_فويل": "uzmorphsegtok.cse.ends_with_vowel",
    "وزمورفسيجتوك_كس_هارمونيز": "uzmorphsegtok.cse.harmonize",
    "وزمورفسيجتوك_كس_يندينج_أجزاء": "uzmorphsegtok.cse.ending_parts",
    "وزمورفسيجتوك_ميتريكس_باونداري_سكوريس": "uzmorphsegtok.metrics.boundary_scores",
    "وزمورفسيجتوك_ميتريكس_باونداريس": "uzmorphsegtok.metrics.boundaries",
    "وزمورفسيجتوك_ميتريكس_برف": "uzmorphsegtok.metrics.prf",
    "وزمورفسيجتوك_ميتريكس_طول_إحصاءات": "uzmorphsegtok.metrics.length_stats",
    "وزمورفسيجتوك_ميتريكس_ليفينشتين": "uzmorphsegtok.metrics.levenshtein",
    "وزمورفسيجتوك_ميتريكس_مارك": "uzmorphsegtok.metrics.mark",
    "وزمورفسيجتوك_ميتريكس_ينفورماتيون_ميتريكس": "uzmorphsegtok.metrics.information_metrics",
    "وزمورفسيجتوك_نص_إلى_وفيسيال": "uzmorphsegtok.text.to_official",
    "وزمورفسيجتوك_نص_اقرأ_كونلو": "uzmorphsegtok.text.read_conllu",
    "وزمورفسيجتوك_نص_ستريب_ينفينيتيف": "uzmorphsegtok.text.strip_infinitive",
    "وزمورفسيجتوك_نص_قسّم_سينتينسيس": "uzmorphsegtok.text.split_sentences",
    "وزمورفسيجتوك_نص_كلمة_سبانس": "uzmorphsegtok.text.word_spans",
    "وزمورفسيجتوك_نص_كلين_سينتينك": "uzmorphsegtok.text.clean_sentence",
    "وزمورفسيجتوك_نص_نورماليز": "uzmorphsegtok.text.normalize",
    "وزمورفسيجتوك_نص_هل_كلمة": "uzmorphsegtok.text.is_word",
    "وزمورفسيجتوك_نص_ونيفي_ابوستروفيس": "uzmorphsegtok.text.unify_apostrophes",
    "وزمورفسيجتوك_نص_يملك_فوريجن_ليتير": "uzmorphsegtok.text.has_foreign_letter",
}

UZMORPH_SEGTOK_CONSTS = {
    "وزمورفسيجتوك_إعداد_CSE_CSV": "uzmorphsegtok.config.CSE_CSV",
    "وزمورفسيجتوك_إعداد_DATA_DIR": "uzmorphsegtok.config.DATA_DIR",
    "وزمورفسيجتوك_إعداد_SEG_DIR": "uzmorphsegtok.config.SEG_DIR",
    "وزمورفسيجتوك_إعداد_TOK_DIR": "uzmorphsegtok.config.TOK_DIR",
    "وزمورفسيجتوك_إعداد_باكاج_DIR": "uzmorphsegtok.config.PACKAGE_DIR",
    "وزمورفسيجتوك_إعداد_كوربوس_DIR": "uzmorphsegtok.config.CORPUS_DIR",
    "وزمورفسيجتوك_إعداد_ليكسيكون": "uzmorphsegtok.config.LEXICON",
    "وزمورفسيجتوك_إعداد_موديلس_DIR": "uzmorphsegtok.config.MODELS_DIR",
    "وزمورفسيجتوك_توكينيزيرس_DELIM": "uzmorphsegtok.tokenizers.DELIM",
    "وزمورفسيجتوك_فيمسيج_B": "uzmorphsegtok.femseg.B",
    "وزمورفسيجتوك_فيمسيج_E": "uzmorphsegtok.femseg.E",
    "وزمورفسيجتوك_فيمسيج_M": "uzmorphsegtok.femseg.M",
    "وزمورفسيجتوك_فيمسيج_S": "uzmorphsegtok.femseg.S",
    "وزمورفسيجتوك_نص_ابوستروفيس": "uzmorphsegtok.text.APOSTROPHES",
}

IMPORT_MODULES = ['uzmorphsegtok', 'uzmorphsegtok.config', 'uzmorphsegtok.cse', 'uzmorphsegtok.femseg', 'uzmorphsegtok.metrics', 'uzmorphsegtok.phonology', 'uzmorphsegtok.reference', 'uzmorphsegtok.rule_seg', 'uzmorphsegtok.segmenters', 'uzmorphsegtok.synthetic', 'uzmorphsegtok.text', 'uzmorphsegtok.tokenizers']
IMPORT_CHECK = r"(?<![\w.])(?:uzmorphsegtok)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UZMORPH_SEGTOK_HELP = [
    "# uzmorph_segtok - مكتبة uzmorphsegtok للغة APL",
]

_UZMORPH_SEGTOK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _uzmorph_segtok_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UZMORPH_SEGTOK_CONSTS:
        return UZMORPH_SEGTOK_CONSTS[word]
    if word in UZMORPH_SEGTOK_FUNCS:
        return UZMORPH_SEGTOK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UZMORPH_SEGTOK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UZMORPH_SEGTOK_TOKEN.sub(_uzmorph_segtok_replace, text)
