import sys, json
from pathlib import Path
from render import render

n = int(sys.argv[1])
k = f"{n:02}"
titles = "عنوان فاز|چکیده|مقدمه|بیان مسئله|ضرورت انجام آزمایش|اهداف پژوهش|سؤالات پژوهش|فرضیه‌های مرتبط|مبانی نظری|پیشینه علمی مرتبط|مدل ریاضی|تشریح معادلات|مفروضات|روش تحقیق|طراحی آزمایش|متغیرهای پژوهش|جزئیات پیاده‌سازی|پارامترهای آزمایش|داده‌های تولیدشده|نتایج واقعی|نمودارها و جداول|تحلیل عددی و آماری|تفسیر علمی نتایج|ارزیابی فرضیه‌ها|شواهد مخالف|یافته‌های غیرمنتظره|محدودیت‌های پژوهش|تهدیدهای اعتبار پژوهش|ارتباط با فازهای قبلی|نتیجه‌گیری|پیشنهادهای فاز بعد|منابع|راهنمای بازتولید نتایج".split(
    "|"
)
a = Path(f"reports/{k}.txt").read_text().strip().splitlines()
(
    title,
    problem,
    goal,
    h,
    theory,
    ref,
    eq,
    explain,
    assume,
    design,
    variables,
    params,
    result,
    analysis,
    interpret,
    assessment,
    counter,
    limit,
    prior,
    future,
) = a
folder = Path("reports/phase_" + k)
folder.mkdir(exist_ok=True)
p = folder / f"PHASE_{k}_REPORT.md"
table = "|مجموعه|تعداد|\n|---|---|\n|پرسش|۲۴|\n|فرضیه|۱۶|"
cmd = "python scripts/register.py"
if n:
    cmd = f"python scripts/run.py {n}"
    rows = json.loads(Path(f"results/phase_{k}/summary.json").read_text())
    table = (
        "|شناسه|سنجه|مقدار|\n|---|---|---|\n"
        + "".join(f"|{r['id']}|{r['metric']}|{r['value']:.6g}|\n" for r in rows)
        + f"\n![شکل {n}، مقایسه در واحدهای مدل](../../figures/{k}.png)"
    )
sections = [
    title,
    result + " " + limit,
    prior,
    problem,
    counter,
    goal,
    problem,
    h,
    theory,
    ref,
    eq,
    explain,
    assume,
    "مقایسهٔ کنترل‌شده در مدل محدود. " + design,
    design,
    variables,
    "کد پایتون، ثبت مستقل از برچسب رخداد. " + cmd,
    params,
    (
        "دادهٔ خام در " + f"data/raw/{k}.json"
        if n
        else "دفتر فرضیه‌ها و پرسش‌ها در پوشهٔ research"
    ),
    result,
    table,
    analysis,
    interpret,
    assessment,
    counter,
    "نتیجهٔ غیرمنتظرهٔ مستقلی ادعا نمی‌شود.",
    limit,
    "تغییر تعریف مشاهده یا دامنهٔ حالات می‌تواند نتیجه را عوض کند. " + assume,
    prior,
    interpret,
    future,
    ref + " ارجاعات اولیه در SOURCE_REGISTRY، بدون تأیید متن کامل.",
    "`" + cmd + f" && python scripts/report.py {n}`",
]
out = "# FSR–TRSI · " + title + "\n\n"
for i, (t, s) in enumerate(zip(titles, sections), 1):
    out += f"## {i}. {t}\n\n{s}\n\n"
out += "## به زبان ساده\n\n"
for q, s in zip(
    "چه چیزی را آزمودیم؟|چرا؟|چه رخ داد؟|علت چه بود؟|چه چیزی ثابت شد؟|چه چیزی ثابت نشد؟|رابطه با زمان چیست؟|وضعیت فرضیه چیست؟|پرسش بعدی چیست؟".split(
        "|"
    ),
    [goal, problem, result, explain, interpret, limit, theory, assessment, future],
):
    out += f"**{q}** {s}\n\n"
p.write_text(out)
render(p)
