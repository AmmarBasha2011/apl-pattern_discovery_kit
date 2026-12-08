"""مولّد تلقائياً — مكتبة pattern_discovery_kit لـ APL.

مكتبة patrick للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية patrick، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PATTERN_DISCOVERY_KIT_FUNCS = {
    "باتريك_ديسبلي_بلوت_انوتاتيون": "patrick.display.plot_annotation",
    "باتريك_ديسبلي_بلوت_بوكس": "patrick.display.plot_box",
    "باتريك_ديسبلي_بلوت_فرام": "patrick.display.plot_frame",
    "باتريك_ديسبلي_بلوت_كيبوينت": "patrick.display.plot_keypoint",
    "باتريك_ديسبلي_ماك_موفي": "patrick.display.make_movie",
    "باتريك_ريبوسيتوريس_ريبوسيتوري_ريبوسيتوري": "patrick.repositories.repository.Repository",
    "باتريك_ريبوسيتوريس_ريبوسيتوري_ريبوسيتوري_اقرأ": "patrick.repositories.repository.Repository.read",
    "باتريك_ريبوسيتوريس_ريبوسيتوري_ريبوسيتوري_اكتب": "patrick.repositories.repository.Repository.write",
    "باتريك_ريبوسيتوريس_فاكتوري_ريبوسيتوري_فاكتوري": "patrick.repositories.factory.repository_factory",
    "باتريك_ريبوسيتوريس_لوكال_لوكال_NN_موديل_ريبوسيتوري": "patrick.repositories.local.LocalNNModelRepository",
    "باتريك_ريبوسيتوريس_لوكال_لوكال_NN_موديل_ريبوسيتوري_اقرأ": "patrick.repositories.local.LocalNNModelRepository.read",
    "باتريك_ريبوسيتوريس_لوكال_لوكال_NN_موديل_ريبوسيتوري_اكتب": "patrick.repositories.local.LocalNNModelRepository.write",
    "باتريك_ريبوسيتوريس_لوكال_لوكال_ريبوسيتوري": "patrick.repositories.local.LocalRepository",
    "باتريك_ريبوسيتوريس_لوكال_لوكال_فرام_ريبوسيتوري": "patrick.repositories.local.LocalFrameRepository",
    "باتريك_ريبوسيتوريس_لوكال_لوكال_فرام_ريبوسيتوري_اقرأ": "patrick.repositories.local.LocalFrameRepository.read",
    "باتريك_ريبوسيتوريس_لوكال_لوكال_فرام_ريبوسيتوري_اكتب": "patrick.repositories.local.LocalFrameRepository.write",
    "باتريك_ريبوسيتوريس_لوكال_لوكال_موفي_ريبوسيتوري": "patrick.repositories.local.LocalMovieRepository",
    "باتريك_ريبوسيتوريس_لوكال_لوكال_موفي_ريبوسيتوري_اقرأ": "patrick.repositories.local.LocalMovieRepository.read",
    "باتريك_ريبوسيتوريس_لوكال_لوكال_موفي_ريبوسيتوري_اكتب": "patrick.repositories.local.LocalMovieRepository.write",
    "باتريك_ريبوسيتوريس_وسف_OSFNN_موديل_ريبوسيتوري": "patrick.repositories.osf.OSFNNModelRepository",
    "باتريك_ريبوسيتوريس_وسف_OSFNN_موديل_ريبوسيتوري_اقرأ": "patrick.repositories.osf.OSFNNModelRepository.read",
    "باتريك_ريبوسيتوريس_وسف_OSF_ريبوسيتوري": "patrick.repositories.osf.OSFRepository",
    "باتريك_ريبوسيتوريس_وسف_OSF_ريبوسيتوري_اكتب": "patrick.repositories.osf.OSFRepository.write",
    "باتريك_ريبوسيتوريس_وسف_OSF_موفي_ريبوسيتوري": "patrick.repositories.osf.OSFMovieRepository",
    "باتريك_ريبوسيتوريس_وسف_OSF_موفي_ريبوسيتوري_اقرأ": "patrick.repositories.osf.OSFMovieRepository.read",
    "باتريك_كن_فاستير_ركن_تورتش_نيت_بويلدير": "patrick.cnn.faster_rcnn.TorchNetBuilder",
    "باتريك_كن_فاستير_ركن_تورتش_نيت_بويلدير_بويلد": "patrick.cnn.faster_rcnn.TorchNetBuilder.build",
    "باتريك_كن_فاستير_ركن_فاستير_RCNN_موديل": "patrick.cnn.faster_rcnn.FasterRCNNModel",
    "باتريك_كن_فاستير_ركن_فاستير_RCNN_موديل_إلى_قاموس": "patrick.cnn.faster_rcnn.FasterRCNNModel.to_dict",
    "باتريك_كن_فاستير_ركن_فاستير_RCNN_موديل_بر_بروسيس": "patrick.cnn.faster_rcnn.FasterRCNNModel.pre_process",
    "باتريك_كن_فاستير_ركن_فاستير_RCNN_موديل_بوست_بروسيس": "patrick.cnn.faster_rcnn.FasterRCNNModel.post_process",
    "باتريك_كن_فاستير_ركن_فاستير_RCNN_موديل_ضبط_ديفيك": "patrick.cnn.faster_rcnn.FasterRCNNModel.set_device",
    "باتريك_كن_فاستير_ركن_فاستير_RCNN_موديل_فروم_قاموس": "patrick.cnn.faster_rcnn.FasterRCNNModel.from_dict",
    "باتريك_كن_فاستير_ركن_فاستير_RCNN_موديل_كسيكسي_إلى_كسيوه": "patrick.cnn.faster_rcnn.FasterRCNNModel.xyxy_to_xywh",
    "باتريك_كن_فاستير_ركن_فاستير_RCNN_موديل_ماك_بوكس_فروم_تينسورس": "patrick.cnn.faster_rcnn.FasterRCNNModel.make_box_from_tensors",
    "باتريك_كور_قيمة_وبجيكتس_بيانات_ساورك": "patrick.core.value_objects.DataSource",
    "باتريك_كور_قيمة_وبجيكتس_فراميورك": "patrick.core.value_objects.Framework",
    "باتريك_كور_قيمة_وبجيكتس_كومبوتينج_ديفيك": "patrick.core.value_objects.ComputingDevice",
    "باتريك_كور_ينتيتيس_اري_اري": "patrick.core.entities.array.Array",
    "باتريك_كور_ينتيتيس_انوتاتيون_انوتاتيون": "patrick.core.entities.annotation.Annotation",
    "باتريك_كور_ينتيتيس_انوتاتيون_انوتاتيون_إلى_قاموس": "patrick.core.entities.annotation.Annotation.to_dict",
    "باتريك_كور_ينتيتيس_انوتاتيون_انوتاتيون_برينتابل_فيلدس": "patrick.core.entities.annotation.Annotation.printable_fields",
    "باتريك_كور_ينتيتيس_انوتاتيون_انوتاتيون_ريسكال": "patrick.core.entities.annotation.Annotation.rescale",
    "باتريك_كور_ينتيتيس_انوتاتيون_انوتاتيون_قاموس_فاكتوري": "patrick.core.entities.annotation.annotation_dict_factory",
    "باتريك_كور_ينتيتيس_انوتاتيون_بوكس": "patrick.core.entities.annotation.Box",
    "باتريك_كور_ينتيتيس_انوتاتيون_بوكس_برينتابل_فيلدس": "patrick.core.entities.annotation.Box.printable_fields",
    "باتريك_كور_ينتيتيس_انوتاتيون_بوكس_ريسكال": "patrick.core.entities.annotation.Box.rescale",
    "باتريك_كور_ينتيتيس_انوتاتيون_بوكس_فروم_قاموس": "patrick.core.entities.annotation.Box.from_dict",
    "باتريك_كور_ينتيتيس_انوتاتيون_تراك": "patrick.core.entities.annotation.Track",
    "باتريك_كور_ينتيتيس_انوتاتيون_كيبوينت": "patrick.core.entities.annotation.Keypoint",
    "باتريك_كور_ينتيتيس_انوتاتيون_كيبوينت_برينتابل_فيلدس": "patrick.core.entities.annotation.Keypoint.printable_fields",
    "باتريك_كور_ينتيتيس_انوتاتيون_كيبوينت_ريسكال": "patrick.core.entities.annotation.Keypoint.rescale",
    "باتريك_كور_ينتيتيس_انوتاتيون_كيبوينت_فروم_قاموس": "patrick.core.entities.annotation.Keypoint.from_dict",
    "باتريك_كور_ينتيتيس_ديتيكتيون_CD_موديل": "patrick.core.entities.detection.CDModel",
    "باتريك_كور_ينتيتيس_ديتيكتيون_NN_موديل": "patrick.core.entities.detection.NNModel",
    "باتريك_كور_ينتيتيس_ديتيكتيون_NN_موديل_بر_بروسيس": "patrick.core.entities.detection.NNModel.pre_process",
    "باتريك_كور_ينتيتيس_ديتيكتيون_NN_موديل_بريديكت": "patrick.core.entities.detection.NNModel.predict",
    "باتريك_كور_ينتيتيس_ديتيكتيون_NN_موديل_بوست_بروسيس": "patrick.core.entities.detection.NNModel.post_process",
    "باتريك_كور_ينتيتيس_ديتيكتيون_NN_موديل_ضبط_ديفيك": "patrick.core.entities.detection.NNModel.set_device",
    "باتريك_كور_ينتيتيس_ديتيكتيون_موديل": "patrick.core.entities.detection.Model",
    "باتريك_كور_ينتيتيس_ديتيكتيون_موديل_إلى_قاموس": "patrick.core.entities.detection.Model.to_dict",
    "باتريك_كور_ينتيتيس_ديتيكتيون_موديل_بريديكت": "patrick.core.entities.detection.Model.predict",
    "باتريك_كور_ينتيتيس_ديتيكتيون_موديل_فروم_قاموس": "patrick.core.entities.detection.Model.from_dict",
    "باتريك_كور_ينتيتيس_ديتيكتيون_نيورال_نيت": "patrick.core.entities.detection.NeuralNet",
    "باتريك_كور_ينتيتيس_فرام_فرام": "patrick.core.entities.frame.Frame",
    "باتريك_كور_ينتيتيس_فرام_فرام_إلى_قاموس": "patrick.core.entities.frame.Frame.to_dict",
    "باتريك_كور_ينتيتيس_فرام_فرام_برينتابل_فيلدس": "patrick.core.entities.frame.Frame.printable_fields",
    "باتريك_كور_ينتيتيس_فرام_فرام_ريسيز": "patrick.core.entities.frame.Frame.resize",
    "باتريك_كور_ينتيتيس_فرام_فرام_فروم_قاموس": "patrick.core.entities.frame.Frame.from_dict",
    "باتريك_كور_ينتيتيس_موفي_موفي": "patrick.core.entities.movie.Movie",
    "باتريك_كور_ينتيتيس_موفي_موفي_إلى_قاموس": "patrick.core.entities.movie.Movie.to_dict",
    "باتريك_كور_ينتيتيس_موفي_موفي_برينتابل_فيلدس": "patrick.core.entities.movie.Movie.printable_fields",
    "باتريك_كور_ينتيتيس_موفي_موفي_فروم_قاموس": "patrick.core.entities.movie.Movie.from_dict",
    "باتريك_كور_ينتيتيس_ميتاداتا_ميتاداتا": "patrick.core.entities.metadata.Metadata",
    "باتريك_كور_ينتيتيس_ميتاداتا_ميتاداتا_إلى_قاموس": "patrick.core.entities.metadata.Metadata.to_dict",
    "باتريك_كور_ينتيتيس_ميتاداتا_ميتاداتا_برينتابل_فيلدس": "patrick.core.entities.metadata.Metadata.printable_fields",
    "باتريك_كور_ينتيتيس_ميتاداتا_ميتاداتا_فروم_قاموس": "patrick.core.entities.metadata.Metadata.from_dict",
}

PATTERN_DISCOVERY_KIT_CONSTS = {
    "باتريك_ديسبلي_TYPE_تشيكينج": "patrick.display.TYPE_CHECKING",
    "باتريك_ريبوسيتوريس_وسف_باتريك_OSF_بروجيكت_ID": "patrick.repositories.osf.PATRICK_OSF_PROJECT_ID",
    "باتريك_كور_ينتيتيس_فرام_TYPE_تشيكينج": "patrick.core.entities.frame.TYPE_CHECKING",
}

IMPORT_MODULES = ['patrick', 'patrick.cnn.faster_rcnn', 'patrick.core.entities.annotation', 'patrick.core.entities.array', 'patrick.core.entities.detection', 'patrick.core.entities.frame', 'patrick.core.entities.metadata', 'patrick.core.entities.movie', 'patrick.core.value_objects', 'patrick.display', 'patrick.repositories.factory', 'patrick.repositories.local', 'patrick.repositories.osf', 'patrick.repositories.repository']
IMPORT_CHECK = r"(?<![\w.])(?:patrick)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PATTERN_DISCOVERY_KIT_HELP = [
    "# pattern_discovery_kit - مكتبة patrick للغة APL",
]

_PATTERN_DISCOVERY_KIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pattern_discovery_kit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PATTERN_DISCOVERY_KIT_CONSTS:
        return PATTERN_DISCOVERY_KIT_CONSTS[word]
    if word in PATTERN_DISCOVERY_KIT_FUNCS:
        return PATTERN_DISCOVERY_KIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PATTERN_DISCOVERY_KIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PATTERN_DISCOVERY_KIT_TOKEN.sub(_pattern_discovery_kit_replace, text)
