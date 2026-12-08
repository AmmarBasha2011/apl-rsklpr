"""مولّد تلقائياً — مكتبة rsklpr لـ APL.

مكتبة rsklpr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rsklpr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RSKLPR_FUNCS = {
    "رسكلبر_رسكلبر_رسكلبر": "rsklpr.rsklpr.Rsklpr",
    "رسكلبر_رسكلبر_رسكلبر_بريديكت": "rsklpr.rsklpr.Rsklpr.predict",
    "رسكلبر_رسكلبر_رسكلبر_بريديكت_بوتستراب": "rsklpr.rsklpr.Rsklpr.predict_bootstrap",
    "رسكلبر_رسكلبر_رسكلبر_فيت": "rsklpr.rsklpr.Rsklpr.fit",
    "رسكلبر_رسكلبر_رسكلبر_فيت_اند_بريديكت": "rsklpr.rsklpr.Rsklpr.fit_and_predict",
    "رسكلبر_رسكلبر_رسكلبر_كالكولات_جلوبال_ميتريكس": "rsklpr.rsklpr.Rsklpr.calculate_global_metrics",
    "رسكلبر_كد_ستاتسموديلس_يمبل_باندويدثس_بو_سكوت": "rsklpr.kde_statsmodels_impl.bandwidths.bw_scott",
    "رسكلبر_كد_ستاتسموديلس_يمبل_باندويدثس_بو_سيلفيرمان": "rsklpr.kde_statsmodels_impl.bandwidths.bw_silverman",
    "رسكلبر_كد_ستاتسموديلس_يمبل_باندويدثس_بو_نورمال_ريفيرينك": "rsklpr.kde_statsmodels_impl.bandwidths.bw_normal_reference",
    "رسكلبر_كد_ستاتسموديلس_يمبل_باندويدثس_سيليكت_باندويدث": "rsklpr.kde_statsmodels_impl.bandwidths.select_bandwidth",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيل_أساس_جبك": "rsklpr.kde_statsmodels_impl.kernel_base.gpke",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيل_أساس_جينيريك_KDE": "rsklpr.kde_statsmodels_impl.kernel_base.GenericKDE",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيل_أساس_جينيريك_KDE_لو_ليكيليهود": "rsklpr.kde_statsmodels_impl.kernel_base.GenericKDE.loo_likelihood",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيل_أساس_ليف_واحد_اوت": "rsklpr.kde_statsmodels_impl.kernel_base.LeaveOneOut",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيل_أساس_يستيماتور_سيتينجس": "rsklpr.kde_statsmodels_impl.kernel_base.EstimatorSettings",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيل_دينسيتي_KDE_مولتيفاريات": "rsklpr.kde_statsmodels_impl.kernel_density.KDEMultivariate",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيل_دينسيتي_KDE_مولتيفاريات_بدف": "rsklpr.kde_statsmodels_impl.kernel_density.KDEMultivariate.pdf",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيل_دينسيتي_KDE_مولتيفاريات_كدف": "rsklpr.kde_statsmodels_impl.kernel_density.KDEMultivariate.cdf",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيل_دينسيتي_KDE_مولتيفاريات_كونديتيونال": "rsklpr.kde_statsmodels_impl.kernel_density.KDEMultivariateConditional",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيل_دينسيتي_KDE_مولتيفاريات_كونديتيونال_بدف": "rsklpr.kde_statsmodels_impl.kernel_density.KDEMultivariateConditional.pdf",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيل_دينسيتي_KDE_مولتيفاريات_كونديتيونال_كدف": "rsklpr.kde_statsmodels_impl.kernel_density.KDEMultivariateConditional.cdf",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيل_دينسيتي_KDE_مولتيفاريات_كونديتيونال_لو_ليكيليهود": "rsklpr.kde_statsmodels_impl.kernel_density.KDEMultivariateConditional.loo_likelihood",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيل_دينسيتي_KDE_مولتيفاريات_كونديتيونال_يمس": "rsklpr.kde_statsmodels_impl.kernel_density.KDEMultivariateConditional.imse",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيل_دينسيتي_KDE_مولتيفاريات_لو_ليكيليهود": "rsklpr.kde_statsmodels_impl.kernel_density.KDEMultivariate.loo_likelihood",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيل_دينسيتي_KDE_مولتيفاريات_يمس": "rsklpr.kde_statsmodels_impl.kernel_density.KDEMultivariate.imse",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_بيويغت": "rsklpr.kde_statsmodels_impl.kernels.Biweight",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_بيويغت_سموث": "rsklpr.kde_statsmodels_impl.kernels.Biweight.smooth",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_بيويغت_سموثفار": "rsklpr.kde_statsmodels_impl.kernels.Biweight.smoothvar",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_بيويغت_سموثكونف": "rsklpr.kde_statsmodels_impl.kernels.Biweight.smoothconf_",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_تريانجولار": "rsklpr.kde_statsmodels_impl.kernels.Triangular",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_تريكوب": "rsklpr.kde_statsmodels_impl.kernels.Tricube",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_تريكوب_2": "rsklpr.kde_statsmodels_impl.kernels.tricube",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_تريويغت": "rsklpr.kde_statsmodels_impl.kernels.Triweight",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_جاوسيان": "rsklpr.kde_statsmodels_impl.kernels.Gaussian",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_جاوسيان_2": "rsklpr.kde_statsmodels_impl.kernels.gaussian",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_جاوسيان_سموث": "rsklpr.kde_statsmodels_impl.kernels.Gaussian.smooth",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_جاوسيان_كدف": "rsklpr.kde_statsmodels_impl.kernels.gaussian_cdf",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_جاوسيان_كونفولوتيون": "rsklpr.kde_statsmodels_impl.kernels.gaussian_convolution",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_د_جاوسيان": "rsklpr.kde_statsmodels_impl.kernels.d_gaussian",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_كوستوم_كيرنيل": "rsklpr.kde_statsmodels_impl.kernels.CustomKernel",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_كوستوم_كيرنيل_جيث": "rsklpr.kde_statsmodels_impl.kernels.CustomKernel.geth",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_كوستوم_كيرنيل_دينسيتي": "rsklpr.kde_statsmodels_impl.kernels.CustomKernel.density",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_كوستوم_كيرنيل_دينسيتي_فار": "rsklpr.kde_statsmodels_impl.kernels.CustomKernel.density_var",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_كوستوم_كيرنيل_دينسيتي_كونفينت": "rsklpr.kde_statsmodels_impl.kernels.CustomKernel.density_confint",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_كوستوم_كيرنيل_سموث": "rsklpr.kde_statsmodels_impl.kernels.CustomKernel.smooth",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_كوستوم_كيرنيل_سموثفار": "rsklpr.kde_statsmodels_impl.kernels.CustomKernel.smoothvar",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_كوستوم_كيرنيل_سموثكونف": "rsklpr.kde_statsmodels_impl.kernels.CustomKernel.smoothconf",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_كوستوم_كيرنيل_سيث": "rsklpr.kde_statsmodels_impl.kernels.CustomKernel.seth",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_كوستوم_كيرنيل_مومينتس": "rsklpr.kde_statsmodels_impl.kernels.CustomKernel.moments",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_كوستوم_كيرنيل_ويغت": "rsklpr.kde_statsmodels_impl.kernels.CustomKernel.weight",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_كوستوم_كيرنيل_ين_دومين": "rsklpr.kde_statsmodels_impl.kernels.CustomKernel.in_domain",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_كوسين": "rsklpr.kde_statsmodels_impl.kernels.Cosine",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_كوسين_2": "rsklpr.kde_statsmodels_impl.kernels.Cosine2",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_لزيب": "rsklpr.kde_statsmodels_impl.kernels.lzip",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_لفيلتير": "rsklpr.kde_statsmodels_impl.kernels.lfilter",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_لماب": "rsklpr.kde_statsmodels_impl.kernels.lmap",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_ند_كيرنيل": "rsklpr.kde_statsmodels_impl.kernels.NdKernel",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_ند_كيرنيل_جلب_H": "rsklpr.kde_statsmodels_impl.kernels.NdKernel.getH",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_ند_كيرنيل_دينسيتي": "rsklpr.kde_statsmodels_impl.kernels.NdKernel.density",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_ند_كيرنيل_ضبط_H": "rsklpr.kde_statsmodels_impl.kernels.NdKernel.setH",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_وانج_ريزين": "rsklpr.kde_statsmodels_impl.kernels.wang_ryzin",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_وانج_ريزين_ريج": "rsklpr.kde_statsmodels_impl.kernels.wang_ryzin_reg",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_وانج_ريزين_كدف": "rsklpr.kde_statsmodels_impl.kernels.wang_ryzin_cdf",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_وانج_ريزين_كونفولوتيون": "rsklpr.kde_statsmodels_impl.kernels.wang_ryzin_convolution",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_ونيفورم": "rsklpr.kde_statsmodels_impl.kernels.Uniform",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_يبانيتشنيكوف": "rsklpr.kde_statsmodels_impl.kernels.Epanechnikov",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_يتشيسون_يتكين": "rsklpr.kde_statsmodels_impl.kernels.aitchison_aitken",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_يتشيسون_يتكين_ريج": "rsklpr.kde_statsmodels_impl.kernels.aitchison_aitken_reg",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_يتشيسون_يتكين_كدف": "rsklpr.kde_statsmodels_impl.kernels.aitchison_aitken_cdf",
    "رسكلبر_كد_ستاتسموديلس_يمبل_كيرنيلس_يتشيسون_يتكين_كونفولوتيون": "rsklpr.kde_statsmodels_impl.kernels.aitchison_aitken_convolution",
    "رسكلبر_كيرنيلس_بيويغت_نورماليزيد_متري": "rsklpr.kernels.biweight_normalized_metric",
    "رسكلبر_كيرنيلس_تريانجولار_نورماليزيد_متري": "rsklpr.kernels.triangular_normalized_metric",
    "رسكلبر_كيرنيلس_تريكوب_نورماليزيد_متري": "rsklpr.kernels.tricube_normalized_metric",
    "رسكلبر_كيرنيلس_تريويغت_نورماليزيد_متري": "rsklpr.kernels.triweight_normalized_metric",
    "رسكلبر_كيرنيلس_جاوسيان_نورماليزيد_متري": "rsklpr.kernels.gaussian_normalized_metric",
    "رسكلبر_كيرنيلس_لابلاسيان_نورماليزيد_متري": "rsklpr.kernels.laplacian_normalized_metric",
    "رسكلبر_كيرنيلس_ونيفورم_نورماليزيد_متري": "rsklpr.kernels.uniform_normalized_metric",
    "رسكلبر_كيرنيلس_يبانيتشنيكوف_نورماليزيد_متري": "rsklpr.kernels.epanechnikov_normalized_metric",
}

RSKLPR_CONSTS = {
}

IMPORT_MODULES = ['rsklpr', 'rsklpr.kde_statsmodels_impl.bandwidths', 'rsklpr.kde_statsmodels_impl.kernel_base', 'rsklpr.kde_statsmodels_impl.kernel_density', 'rsklpr.kde_statsmodels_impl.kernels', 'rsklpr.kernels', 'rsklpr.rsklpr']
IMPORT_CHECK = r"(?<![\w.])(?:rsklpr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RSKLPR_HELP = [
    "# rsklpr - مكتبة rsklpr للغة APL",
]

_RSKLPR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rsklpr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RSKLPR_CONSTS:
        return RSKLPR_CONSTS[word]
    if word in RSKLPR_FUNCS:
        return RSKLPR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RSKLPR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RSKLPR_TOKEN.sub(_rsklpr_replace, text)
