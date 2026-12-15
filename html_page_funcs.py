"""مولّد تلقائياً — مكتبة html_page لـ APL.

مكتبة html_page للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية html_page، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTML_PAGE_FUNCS = {
    "هتمل_باج_اتاتشمينت_بودي_اتاتشمينت_بودي": "html_page.attachment_body.AttachmentBody",
    "هتمل_باج_اتاتشمينت_بودي_اتاتشمينت_بودي_ريبلاك": "html_page.attachment_body.AttachmentBody.replace",
    "هتمل_باج_اتاتشمينت_بودي_اتاتشمينت_بودي_فورمات": "html_page.attachment_body.AttachmentBody.format",
    "هتمل_باج_اتاتشمينت_جزء_اتاتشمينت_جزء": "html_page.attachment_part.AttachmentPart",
    "هتمل_باج_اتاتشمينت_جزء_اتاتشمينت_جزء_ريبلاك": "html_page.attachment_part.AttachmentPart.replace",
    "هتمل_باج_اتاتشمينت_جزء_اتاتشمينت_جزء_فورمات": "html_page.attachment_part.AttachmentPart.format",
    "هتمل_باج_اتاتشمينت_عنصر_اتاتشمينت_عنصر": "html_page.attachment_item.AttachmentItem",
    "هتمل_باج_اتاتشمينت_عنصر_اتاتشمينت_عنصر_ريبلاك": "html_page.attachment_item.AttachmentItem.replace",
    "هتمل_باج_اتاتشمينت_عنصر_اتاتشمينت_عنصر_فورمات": "html_page.attachment_item.AttachmentItem.format",
    "هتمل_باج_اتاتشمينت_ميتا_اتاتشمينت_ميتا": "html_page.attachment_meta.AttachmentMeta",
    "هتمل_باج_اتاتشمينت_ميتا_اتاتشمينت_ميتا_ريبلاك": "html_page.attachment_meta.AttachmentMeta.replace",
    "هتمل_باج_اتاتشمينت_ميتا_اتاتشمينت_ميتا_فورمات": "html_page.attachment_meta.AttachmentMeta.format",
    "هتمل_باج_ارتشيف_بودي_ارتشيف_بودي": "html_page.archive_body.ArchiveBody",
    "هتمل_باج_ارتشيف_بودي_ارتشيف_بودي_ريبلاك": "html_page.archive_body.ArchiveBody.replace",
    "هتمل_باج_ارتشيف_بودي_ارتشيف_بودي_فورمات": "html_page.archive_body.ArchiveBody.format",
    "هتمل_باج_ارتشيف_رو_ارتشيف_رو": "html_page.archive_row.ArchiveRow",
    "هتمل_باج_ارتشيف_رو_ارتشيف_رو_ريبلاك": "html_page.archive_row.ArchiveRow.replace",
    "هتمل_باج_ارتشيف_رو_ارتشيف_رو_فورمات": "html_page.archive_row.ArchiveRow.format",
    "هتمل_باج_اسيتس_فيندور_اسيتس": "html_page.assets.vendor_assets",
    "هتمل_باج_اسيتس_يماج": "html_page.assets.image",
    "هتمل_باج_اناليتيكس_تيل_اناليتيكس_تيل": "html_page.analytics_tile.AnalyticsTile",
    "هتمل_باج_اناليتيكس_تيل_اناليتيكس_تيل_ريبلاك": "html_page.analytics_tile.AnalyticsTile.replace",
    "هتمل_باج_اناليتيكس_تيل_اناليتيكس_تيل_فورمات": "html_page.analytics_tile.AnalyticsTile.format",
    "هتمل_باج_اناليتيكس_رو_اناليتيكس_رو": "html_page.analytics_row.AnalyticsRow",
    "هتمل_باج_اناليتيكس_رو_اناليتيكس_رو_ريبلاك": "html_page.analytics_row.AnalyticsRow.replace",
    "هتمل_باج_اناليتيكس_رو_اناليتيكس_رو_فورمات": "html_page.analytics_row.AnalyticsRow.format",
    "هتمل_باج_اناليتيكس_فاولت_اناليتيكس_فاولت": "html_page.analytics_fault.AnalyticsFault",
    "هتمل_باج_اناليتيكس_فاولت_اناليتيكس_فاولت_ريبلاك": "html_page.analytics_fault.AnalyticsFault.replace",
    "هتمل_باج_اناليتيكس_فاولت_اناليتيكس_فاولت_فورمات": "html_page.analytics_fault.AnalyticsFault.format",
    "هتمل_باج_اناليتيكس_موف_اناليتيكس_موف": "html_page.analytics_move.AnalyticsMove",
    "هتمل_باج_اناليتيكس_موف_اناليتيكس_موف_ريبلاك": "html_page.analytics_move.AnalyticsMove.replace",
    "هتمل_باج_اناليتيكس_موف_اناليتيكس_موف_فورمات": "html_page.analytics_move.AnalyticsMove.format",
    "هتمل_باج_اناليتيكس_ونير_اناليتيكس_ونير": "html_page.analytics_owner.AnalyticsOwner",
    "هتمل_باج_اناليتيكس_ونير_اناليتيكس_ونير_ريبلاك": "html_page.analytics_owner.AnalyticsOwner.replace",
    "هتمل_باج_اناليتيكس_ونير_اناليتيكس_ونير_فورمات": "html_page.analytics_owner.AnalyticsOwner.format",
    "هتمل_باج_باج_ديكور_هتمل_باج": "html_page.page_decor.html_page",
    "هتمل_باج_تيست_رو_تيست_رو": "html_page.test_row.TestRow",
    "هتمل_باج_تيست_رو_تيست_رو_ريبلاك": "html_page.test_row.TestRow.replace",
    "هتمل_باج_تيست_رو_تيست_رو_فورمات": "html_page.test_row.TestRow.format",
    "هتمل_باج_تيست_سجل_تيست_سجل": "html_page.test_log.TestLog",
    "هتمل_باج_تيست_سجل_تيست_سجل_ريبلاك": "html_page.test_log.TestLog.replace",
    "هتمل_باج_تيست_سجل_تيست_سجل_فورمات": "html_page.test_log.TestLog.format",
    "هتمل_باج_تيست_سجل_سيكتيون_تيست_سجل_سيكتيون": "html_page.test_log_section.TestLogSection",
    "هتمل_باج_تيست_سجل_سيكتيون_تيست_سجل_سيكتيون_ريبلاك": "html_page.test_log_section.TestLogSection.replace",
    "هتمل_باج_تيست_سجل_سيكتيون_تيست_سجل_سيكتيون_فورمات": "html_page.test_log_section.TestLogSection.format",
    "هتمل_باج_تيست_شوت_تيست_شوت": "html_page.test_shot.TestShot",
    "هتمل_باج_تيست_شوت_تيست_شوت_ريبلاك": "html_page.test_shot.TestShot.replace",
    "هتمل_باج_تيست_شوت_تيست_شوت_فورمات": "html_page.test_shot.TestShot.format",
    "هتمل_باج_تيست_محاولات_تيست_محاولات": "html_page.test_attempts.TestAttempts",
    "هتمل_باج_تيست_محاولات_تيست_محاولات_ريبلاك": "html_page.test_attempts.TestAttempts.replace",
    "هتمل_باج_تيست_محاولات_تيست_محاولات_فورمات": "html_page.test_attempts.TestAttempts.format",
    "هتمل_باج_تيست_محاولة_تيست_محاولة": "html_page.test_attempt.TestAttempt",
    "هتمل_باج_تيست_محاولة_تيست_محاولة_ريبلاك": "html_page.test_attempt.TestAttempt.replace",
    "هتمل_باج_تيست_محاولة_تيست_محاولة_فورمات": "html_page.test_attempt.TestAttempt.format",
    "هتمل_باج_تيمبلات_هتمل_تيمبلات": "html_page.template.HtmlTemplate",
    "هتمل_باج_تيمبلات_هتمل_تيمبلات_ريبلاك": "html_page.template.HtmlTemplate.replace",
    "هتمل_باج_تيمبلات_هتمل_تيمبلات_فورمات": "html_page.template.HtmlTemplate.format",
    "هتمل_باج_ريبورت_لينك_ريبورت_لينك": "html_page.report_link.ReportLink",
    "هتمل_باج_ريبورت_لينك_ريبورت_لينك_ريبلاك": "html_page.report_link.ReportLink.replace",
    "هتمل_باج_ريبورت_لينك_ريبورت_لينك_فورمات": "html_page.report_link.ReportLink.format",
    "هتمل_باج_ستيب_بادج_ستيب_بادج": "html_page.step_badge.StepBadge",
    "هتمل_باج_ستيب_بادج_ستيب_بادج_ريبلاك": "html_page.step_badge.StepBadge.replace",
    "هتمل_باج_ستيب_بادج_ستيب_بادج_فورمات": "html_page.step_badge.StepBadge.format",
    "هتمل_باج_ستيب_بودي_ستيب_بودي": "html_page.step_body.StepBody",
    "هتمل_باج_ستيب_بودي_ستيب_بودي_ريبلاك": "html_page.step_body.StepBody.replace",
    "هتمل_باج_ستيب_بودي_ستيب_بودي_فورمات": "html_page.step_body.StepBody.format",
    "هتمل_باج_ستيب_تيست_ستيب_تيست": "html_page.step_test.StepTest",
    "هتمل_باج_ستيب_تيست_ستيب_تيست_ريبلاك": "html_page.step_test.StepTest.replace",
    "هتمل_باج_ستيب_تيست_ستيب_تيست_فورمات": "html_page.step_test.StepTest.format",
    "هتمل_باج_ستيب_سطر_ستيب_سطر": "html_page.step_line.StepLine",
    "هتمل_باج_ستيب_سطر_ستيب_سطر_ريبلاك": "html_page.step_line.StepLine.replace",
    "هتمل_باج_ستيب_سطر_ستيب_سطر_فورمات": "html_page.step_line.StepLine.format",
    "هتمل_باج_ستيب_سويت_ستيب_سويت": "html_page.step_suite.StepSuite",
    "هتمل_باج_ستيب_سويت_ستيب_سويت_ريبلاك": "html_page.step_suite.StepSuite.replace",
    "هتمل_باج_ستيب_سويت_ستيب_سويت_فورمات": "html_page.step_suite.StepSuite.format",
    "هتمل_باج_ستيب_سيناريو_ستيب_سيناريو": "html_page.step_scenario.StepScenario",
    "هتمل_باج_ستيب_سيناريو_ستيب_سيناريو_ريبلاك": "html_page.step_scenario.StepScenario.replace",
    "هتمل_باج_ستيب_سيناريو_ستيب_سيناريو_فورمات": "html_page.step_scenario.StepScenario.format",
    "هتمل_باج_ستيب_فاس_ستيب_فاس": "html_page.step_phase.StepPhase",
    "هتمل_باج_ستيب_فاس_ستيب_فاس_ريبلاك": "html_page.step_phase.StepPhase.replace",
    "هتمل_باج_ستيب_فاس_ستيب_فاس_فورمات": "html_page.step_phase.StepPhase.format",
    "هتمل_باج_ستيب_فاكت_ستيب_فاكت": "html_page.step_fact.StepFact",
    "هتمل_باج_ستيب_فاكت_ستيب_فاكت_ريبلاك": "html_page.step_fact.StepFact.replace",
    "هتمل_باج_ستيب_فاكت_ستيب_فاكت_فورمات": "html_page.step_fact.StepFact.format",
    "هتمل_باج_ستيب_لينك_ستيب_لينك": "html_page.step_link.StepLink",
    "هتمل_باج_ستيب_لينك_ستيب_لينك_ريبلاك": "html_page.step_link.StepLink.replace",
    "هتمل_باج_ستيب_لينك_ستيب_لينك_فورمات": "html_page.step_link.StepLink.format",
    "هتمل_باج_سكرينشوت_ديتيلس_سكرينشوت_ديتيلس": "html_page.screenshot_details.ScreenshotDetails",
    "هتمل_باج_سكرينشوت_ديتيلس_سكرينشوت_ديتيلس_ريبلاك": "html_page.screenshot_details.ScreenshotDetails.replace",
    "هتمل_باج_سكرينشوت_ديتيلس_سكرينشوت_ديتيلس_فورمات": "html_page.screenshot_details.ScreenshotDetails.format",
    "هتمل_باج_سويت_رو_سويت_رو": "html_page.suite_row.SuiteRow",
    "هتمل_باج_سويت_رو_سويت_رو_ريبلاك": "html_page.suite_row.SuiteRow.replace",
    "هتمل_باج_سويت_رو_سويت_رو_فورمات": "html_page.suite_row.SuiteRow.format",
    "هتمل_باج_فلوتينج_خطأ_فلوتينج_خطأ": "html_page.floating_error.FloatingError",
    "هتمل_باج_فلوتينج_خطأ_فلوتينج_خطأ_ريبلاك": "html_page.floating_error.FloatingError.replace",
    "هتمل_باج_فلوتينج_خطأ_فلوتينج_خطأ_فورمات": "html_page.floating_error.FloatingError.format",
    "هتمل_باج_كوفيراج_تشيب_كوفيراج_تشيب": "html_page.coverage_chip.CoverageChip",
    "هتمل_باج_كوفيراج_تشيب_كوفيراج_تشيب_ريبلاك": "html_page.coverage_chip.CoverageChip.replace",
    "هتمل_باج_كوفيراج_تشيب_كوفيراج_تشيب_فورمات": "html_page.coverage_chip.CoverageChip.format",
    "هتمل_باج_كوفيراج_تيل_كوفيراج_تيل": "html_page.coverage_tile.CoverageTile",
    "هتمل_باج_كوفيراج_تيل_كوفيراج_تيل_ريبلاك": "html_page.coverage_tile.CoverageTile.replace",
    "هتمل_باج_كوفيراج_تيل_كوفيراج_تيل_فورمات": "html_page.coverage_tile.CoverageTile.format",
    "هتمل_باج_كوفيراج_رو_كوفيراج_رو": "html_page.coverage_row.CoverageRow",
    "هتمل_باج_كوفيراج_رو_كوفيراج_رو_ريبلاك": "html_page.coverage_row.CoverageRow.replace",
    "هتمل_باج_كوفيراج_رو_كوفيراج_رو_فورمات": "html_page.coverage_row.CoverageRow.format",
    "هتمل_باج_لوجس_نوتيك_لوجس_نوتيك": "html_page.logs_notice.LogsNotice",
    "هتمل_باج_لوجس_نوتيك_لوجس_نوتيك_ريبلاك": "html_page.logs_notice.LogsNotice.replace",
    "هتمل_باج_لوجس_نوتيك_لوجس_نوتيك_فورمات": "html_page.logs_notice.LogsNotice.format",
    "هتمل_باج_يكون_ستيليس_يكون_ستيليس": "html_page.icon_styles.icon_styles",
    "هتمل_باج_ينف_رو_ينف_رو": "html_page.env_row.EnvRow",
    "هتمل_باج_ينف_رو_ينف_رو_ريبلاك": "html_page.env_row.EnvRow.replace",
    "هتمل_باج_ينف_رو_ينف_رو_فورمات": "html_page.env_row.EnvRow.format",
    "هتمل_باج_ينف_لينك_ينف_لينك": "html_page.env_link.EnvLink",
    "هتمل_باج_ينف_لينك_ينف_لينك_ريبلاك": "html_page.env_link.EnvLink.replace",
    "هتمل_باج_ينف_لينك_ينف_لينك_فورمات": "html_page.env_link.EnvLink.format",
}

HTML_PAGE_CONSTS = {
}

IMPORT_MODULES = ['html_page', 'html_page.analytics_fault', 'html_page.analytics_move', 'html_page.analytics_owner', 'html_page.analytics_row', 'html_page.analytics_tile', 'html_page.archive_body', 'html_page.archive_row', 'html_page.assets', 'html_page.attachment_body', 'html_page.attachment_item', 'html_page.attachment_meta', 'html_page.attachment_part', 'html_page.coverage_chip', 'html_page.coverage_row', 'html_page.coverage_tile', 'html_page.env_link', 'html_page.env_row', 'html_page.floating_error', 'html_page.icon_styles', 'html_page.logs_notice', 'html_page.page_decor', 'html_page.report_link', 'html_page.screenshot_details', 'html_page.step_badge', 'html_page.step_body', 'html_page.step_fact', 'html_page.step_line', 'html_page.step_link', 'html_page.step_phase', 'html_page.step_scenario', 'html_page.step_suite', 'html_page.step_test', 'html_page.suite_row', 'html_page.template', 'html_page.test_attempt', 'html_page.test_attempts', 'html_page.test_log', 'html_page.test_log_section', 'html_page.test_row', 'html_page.test_shot']
IMPORT_CHECK = r"(?<![\w.])(?:html_page)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTML_PAGE_HELP = [
    "# html_page - مكتبة html_page للغة APL",
]

_HTML_PAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _html_page_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTML_PAGE_CONSTS:
        return HTML_PAGE_CONSTS[word]
    if word in HTML_PAGE_FUNCS:
        return HTML_PAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTML_PAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTML_PAGE_TOKEN.sub(_html_page_replace, text)
