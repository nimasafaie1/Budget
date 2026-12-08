# قرارداد طراحی رجیستری هویت مؤسسه و رشته — Entity Code Registry v1

وضعیت: طراحی پیشنهادی S5.4-B؛ هنوز رجیستری اجرایی یا کد مصوب ایجاد نشده است.
نسخه طراحی: 1.0-draft
دامنه موجودیت‌ها: institution و field
مصرف‌کننده اصلی: Adapter از Pilot v0.1 به Schema v1

## 1. هدف و جداسازی مسئولیت

این رجیستری مرجع هویت پایدار موجودیت‌های «مؤسسه برگزارکننده آزمون» و «رشته تحصیلی» است. این سند از رجیستری نگاشت فیلدهای Adapter جداست.

- `FIELD_MAPPING_REGISTRY.md` نگاشت مسیرهای JSON مبدأ به مقصد را تعریف می‌کند.
- Entity Code Registry هویت، کد، نام مرجع، aliasهای مستند و چرخه عمر موجودیت را نگه می‌دارد.
- Adapter حق ساخت کد، حدس alias یا انتخاب موجودیت بر اساس شباهت متنی را ندارد.
- Schema v1 همچنان ساختار `{code,name}` را الزام می‌کند؛ اعتبار عضویت کد باید علاوه بر JSON Schema توسط کنترل معنایی رجیستری بررسی شود.

هیچ کدی در این سند تخصیص یا تصویب نمی‌شود.

## 2. فایل‌های پیشنهادی آینده

پس از تصویب جداگانه، پیاده‌سازی رجیستری می‌تواند شامل این فایل‌ها باشد:

1. `research/konkurstudy/registry/entity-code-registry.v1.json` — داده ماشینی رجیستری.
2. `research/konkurstudy/registry/ENTITY_CODE_REGISTRY_V1_CONTRACT.md` — قرارداد اجرایی و سیاست تغییر.
3. `research/konkurstudy/tests/registry-v1/REGISTRY_V1_TEST_PLAN.md` — برنامه آزمون.

این مسیرها در این مرحله فقط پیشنهادند؛ فایل ماشینی یا کد تولید نشده است.

## 3. مدل داده پیشنهادی

ریشه سند:
- `registry_schema_version`: نسخه قالب رجیستری، مستقل از نسخه Schema آزمون.
- `registry_version`: نسخه محتوای رجیستری.
- `entities`: آرایه رکوردهای مؤسسه و رشته.
- `change_log`: تاریخچه تغییرات مصوب.

هر رکورد پیشنهادی:

| فیلد | نوع | قاعده |
|---|---|---|
| entity_id | string | شناسه داخلی پایدار و یکتا؛ مستقل از کد بیرونی |
| entity_type | enum | فقط institution یا field |
| code | string یا null | تا زمان تصویب null؛ پس از تصویب غیرخالی و immutable |
| canonical_name_fa | string | نام مرجع؛ نامزد تا تصویب، قطعی پس از تصویب |
| status | enum | proposed، approved، deprecated |
| aliases | array | فقط نام‌های جایگزین دارای شاهد و تأیید |
| evidence | array | شاهد نام مرجع و هر alias |
| confidence | enum | high، medium، low، unknown |
| created_in_version | string | نسخه ایجاد رکورد |
| approved_by | string یا null | مرجع تصویب؛ پیش از تصویب null |
| approved_at | date یا null | تاریخ واقعی تصویب؛ پیش از تصویب null |
| deprecated_at | date یا null | فقط برای رکورد منسوخ |
| replacement_entity_id | string یا null | فقط در صورت جایگزینی مصوب |
| notes | array | توضیح و محدودیت مستند |

هر evidence حداقل باید این موارد را نگه دارد:
- `evidence_id` یکتا
- `source_type` (مثلاً pilot_json، official_site، official_document، project_scope)
- `source_ref` (مسیر فایل/URL/شناسه سند)
- `locator` (JSON Pointer، صفحه، خط یا بخش)
- `observed_value` (عبارت دقیق منبع)
- `observed_at` یا null
- `confidence`
- `supports` (canonical_name یا alias)

مقادیر evidence باید قابل بازگشت به منبع باشند. خلاصه تحلیلگر به‌جای عبارت دقیق منبع ثبت نشود.

## 4. وضعیت رکورد و امکان استفاده

| status | code | قابلیت استفاده در تبدیل نهایی |
|---|---|---|
| proposed | null | ممنوع |
| proposed | غیرnull | ممنوع؛ وضعیت ناسازگار و خطای رجیستری |
| approved | غیرخالی | مجاز، مشروط به تطبیق entity_type و نام |
| approved | null/خالی | خطای رجیستری؛ ممنوع |
| deprecated | هر مقدار تاریخی | برای رکورد جدید ممنوع؛ فقط بازخوانی تاریخی با قاعده مهاجرت مصوب |

رکورد proposed می‌تواند برای مستندسازی نامزدها وجود داشته باشد؛ اما کد آن باید null بماند. وجود code در رکورد proposed خطای ساختاری/معنایی است.

## 5. سیاست کدگذاری پیشنهادی

پیشنهاد برای تصویب:
- فضای نام institution و field جدا باشد.
- کد از حروف بزرگ ASCII، ارقام و underscore تشکیل شود.
- پیشوند نوع موجودیت اجباری باشد؛ الگوی کلی `INST_<TOKEN>` و `FIELD_<TOKEN>`.
- token کوتاه، پایدار، خوانا و مستقل از نام نمایشی باشد.
- transliteration یا slug خودکار از فارسی در زمان اجرا ممنوع باشد.
- کد پس از تصویب immutable است؛ تغییر نام canonical کد را تغییر نمی‌دهد.
- کد منسوخ‌شده هرگز به موجودیت دیگری تخصیص داده نشود.
- کدها در فضای نام هر entity_type یکتا باشند؛ برای سادگی عملیاتی، یکتایی سراسری کد نیز توصیه می‌شود.
- هیچ کد نمونه یا رزروشده‌ای نباید در خروجی Schema-valid استفاده شود.

این الگو هنوز تصویب نشده است. انتخاب TOKENهای واقعی تا تصمیم انسانی متوقف می‌ماند.

## 6. قواعد canonical name و alias

1. نام canonical فقط با تصمیم ثبت‌شده و شاهد معتبر تصویب می‌شود.
2. صورت دقیق نام مبدأ در Manifest حفظ می‌شود؛ canonical جایگزین مقدار خام منبع نمی‌شود.
3. تطبیق alias باید exact پس از normalization محدود و نسخه‌دار باشد؛ fuzzy matching، شباهت معنایی یا حدس مجاز نیست.
4. normalization صرفاً برای تطبیق می‌تواند شامل یکسان‌سازی Unicode NFC و حذف فاصله ابتدا/انتها باشد؛ متن خام بدون تغییر حفظ شود.
5. تبدیل «ي/ی»، «ك/ک»، نیم‌فاصله، علائم نگارشی، اعراب یا فاصله‌های داخلی تنها وقتی مجاز است که قاعده مشخص و آزمون‌شده داشته باشد و collision ایجاد نکند.
6. alias باید به یک entity_id فعال و یکتا اشاره کند؛ alias مشترک بین دو موجودیت ممنوع است مگر با قاعده disambiguation صریح و خارج از این نسخه.
7. نام دامنه، نام سایت میزبان، ناشر فایل یا عنوان آزمون به‌تنهایی alias مؤسسه نیست.
8. رشته با درس اشتباه نشود: زیست، شیمی، فیزیک، حسابان، تاریخ و مانند آن‌ها subject هستند، نه field.
9. هیچ alias بدون evidence مستقل و تأیید انسانی وارد وضعیت approved نمی‌شود.

## 7. قواعد resolve در Adapter

ورودی resolver:
- entity_type مورد انتظار
- مقدار خام مبدأ
- نسخه مشخص رجیستری

ترتیب تصمیم:
1. فقط رکوردهای status=approved بررسی شوند.
2. تطبیق exact با canonical_name_fa یا alias تأییدشده پس از normalization مجاز انجام شود.
3. دقیقاً یک رکورد باید match شود.
4. صفر match: `unknown_entity` و blocking.
5. بیش از یک match: `ambiguous_entity` و blocking.
6. match با entity_type متفاوت: `entity_type_mismatch` و blocking.
7. رکورد deprecated برای داده جدید: `deprecated_entity` و blocking.
8. کد خروجی فقط از رکورد approved خوانده شود؛ از نام یا شناسه داخلی مشتق نشود.
9. `name` مقصد مطابق قرارداد Adapter از نام canonical مصوب پر شود؛ مقدار خام مبدأ در Manifest باقی بماند. اگر حفظ نام خام در فیلد مقصد برای یک مورد خاص لازم باشد، تصمیم مستقل لازم است.
10. هر resolve باید entity_id، registry_version، matched_by (canonical/alias)، source_value و code نهایی را در Manifest ثبت کند.

## 8. قواعد تغییر و نسخه‌بندی

- تغییر ساختار JSON رجیستری، افزایش registry_schema_version می‌خواهد.
- افزودن یا تصویب موجودیت/alias، تغییر registry_version را می‌خواهد.
- نسخه رجیستری مصرف‌شده در هر تبدیل باید در Manifest ثبت شود.
- رکورد approved حذف فیزیکی نمی‌شود؛ برای توقف استفاده status=deprecated می‌گیرد.
- کد approved تغییر یا بازیافت نمی‌شود.
- تغییر canonical name باید در change_log ثبت شود و سابقه قبلی قابل ممیزی بماند.
- اصلاح شاهد یا alias باید دلیل، مرجع تصویب و تاریخ داشته باشد.
- تغییرات رجیستری پس از تأیید صریح کاربر و در commit مستقل ثبت می‌شوند.

## 9. قرارداد Semantic Validator

Validator رجیستری باید دست‌کم کنترل کند:
- نسخه قالب پشتیبانی‌شده است.
- entity_idها یکتا هستند.
- ترکیب entity_type و code طبق سیاست یکتا است.
- status فقط یکی از مقادیر مجاز است.
- proposed دارای code=null و approved دارای code غیرخالی است.
- code با الگوی مصوب و پیشوند entity_type سازگار است.
- canonical_name_fa غیرخالی است.
- alias تکراری یا collisionدار وجود ندارد.
- alias فقط به یک entity فعال متصل است.
- هر canonical و alias تأییدشده شاهد کافی دارد.
- approved_by و approved_at برای approved موجودند.
- deprecated_at و replacement_entity_id با قواعد وضعیت سازگارند.
- replacement_entity_id به موجودیت موجود و سازگار از نظر entity_type اشاره می‌کند.
- هیچ کد deprecated مجدداً استفاده نشده است.
- نام یا کد تکراری ناخواسته در رجیستری شناسایی می‌شود.
- همه رکوردها و تغییرات change_log قابل ردیابی‌اند.

JSON Schema می‌تواند شکل داده را کنترل کند؛ کنترل‌های یکتایی، روابط و وضعیت‌های متقاطع باید در Semantic Validator باشند.

## 10. برنامه آزمون پیشنهادی

### 10.1 تست‌های ساختاری و نسخه

| ID | سناریو | انتظار |
|---|---|---|
| R01 | رجیستری معتبر با رکوردهای proposed بدون code | PASS |
| R02 | registry_schema_version پشتیبانی‌نشده | FAIL |
| R03 | فیلد ناشناخته با additionalProperties=false | FAIL |
| R04 | entity_type خارج از enum | FAIL |
| R05 | status خارج از enum | FAIL |
| R06 | entity_id تکراری | FAIL |
| R07 | code تکراری در یک entity_type | FAIL |
| R08 | code تکراری بین دو نوع موجودیت، اگر سیاست یکتایی سراسری تصویب شود | FAIL |

### 10.2 تست‌های وضعیت و کد

| ID | سناریو | انتظار |
|---|---|---|
| R09 | proposed با code=null | PASS ساختاری؛ غیرقابل resolve |
| R10 | proposed با code غیرnull | FAIL |
| R11 | approved با code=null یا خالی | FAIL |
| R12 | approved با code معتبر و evidence و approval metadata | PASS |
| R13 | deprecated برای ورودی جدید | BLOCK |
| R14 | استفاده مجدد از code منسوخ‌شده | FAIL |
| R15 | code با پیشوند نوع اشتباه | FAIL |
| R16 | code دارای حروف کوچک/کاراکتر خارج از الگو | FAIL |

### 10.3 تست‌های نام و alias

| ID | سناریو | انتظار |
|---|---|---|
| R17 | canonical exact match | resolve یکتا |
| R18 | alias approved exact match | resolve یکتا |
| R19 | alias بدون evidence | FAIL |
| R20 | alias تکراری در دو entity | FAIL یا BLOCK در صورت تعارض منبع |
| R21 | fuzzy/typo مشابه canonical | no match؛ BLOCK |
| R22 | اختلاف فقط در normalization مجاز و نسخه‌دار | resolve فقط در صورت عدم collision |
| R23 | collision پس از normalization | BLOCK |
| R24 | alias رشته‌ای که در واقع نام درس است | no field match؛ BLOCK |
| R25 | مقدار مؤسسه با resolver نوع field | BLOCK entity_type_mismatch |

### 10.4 تست‌های Manifest و تکرارپذیری

| ID | سناریو | انتظار |
|---|---|---|
| R26 | resolve موفق | entity_id، registry_version، matched_by و code ثبت شوند |
| R27 | resolve ناموفق | raw value حفظ و unresolved blocking ساخته شود |
| R28 | اجرای دوباره با ورودی و registry version یکسان | خروجی resolve یکسان |
| R29 | تغییر registry version | نسخه جدید در Manifest و diff قابل مشاهده باشد |
| R30 | حذف/تغییر بی‌ردپای کد یا alias approved | FAIL ممیزی تغییر |

### 10.5 تست‌های یکپارچه با چهار پایلوت

- هر چهار پایلوت باید نام خام «قلم‌چی» را بدون تغییر در Manifest نگه دارند.
- تا وقتی رکورد institution مربوطه approved و دارای کد مصوب نیست، هر چهار resolve باید blocked باشد.
- رشته‌های تجربی، ریاضی و انسانی نیز تا تصویب رکوردهای field باید blocked بمانند.
- هیچ نام subject مانند زیست، فیزیک، شیمی، حسابان، تاریخ یا فلسفه نباید به‌عنوان field resolve شود.
- نبود نمونه ماز و خیلی‌سبز در چهار پایلوت نباید باعث ساخته‌شدن داده آزمون یا resolve فرضی شود.
- تست‌های یکپارچه پس از تصویب رجیستری و با داده‌های مصوب اجرا شوند؛ نتیجه آن‌ها صحت استخراج PDF واقعی را اثبات نمی‌کند.

## 11. Gateها و معیار پذیرش

### Gate A — تصویب قرارداد
- تأیید مدل داده و وضعیت‌ها.
- تأیید سیاست کد و پیشوندها.
- تأیید normalization و سیاست alias.
- تعیین مرجع تصویب و ثبت تاریخ.
- تعیین سیاست یکتایی کد (درون نوع یا سراسری).

### Gate B — اجازه پیاده‌سازی
- تأیید جداگانه کاربر برای ایجاد فایل ماشینی و Validator.
- مسیر و نسخه فایل‌ها تثبیت شود.
- تست‌ها و fixtureها پیش از اجرای تبدیل آماده باشند.
- اجرای آزمایشی فقط در محیط و staging مجزا باشد.

### Gate C — اجازه تبدیل نهایی
- همه institution و fieldهای لازم دارای رکورد approved باشند.
- هیچ ambiguity، collision یا unresolved blocking باقی نماند.
- رجیستری و Validator PASS باشند.
- نسخه رجیستری در Manifest هر پایلوت ثبت شود.
- Schema و Semantic QA مقصد PASS شوند.
- بازبینی مستقل انسانی انجام شود.

PASS شدن رجیستری به‌تنهایی به معنی پذیرش پایلوت یا صحت استخراج PDF نیست.

## 12. تصمیم‌های باز برای کاربر

موارد زیر تا تصویب صریح باز می‌مانند:
1. تصویب یا رد پیشوندهای `INST_` و `FIELD_`.
2. تصویب یکتایی سراسری code یا یکتایی جداگانه در هر entity_type.
3. تصویب canonical nameهای فارسی و دامنه مؤسسات/رشته‌ها.
4. تعیین مرجع تصویب رکوردها و aliasها.
5. تصویب normalization محدود NFC و trim؛ هر تبدیل حروف/نیم‌فاصله نیازمند تصمیم صریح‌تر است.
6. تعیین اینکه نام مقصد در Schema از canonical_name مصوب پر شود یا نام خام منبع؛ پیشنهاد این سند canonical است و raw در Manifest حفظ شود.
7. تعیین سیاست مهاجرت داده‌های قدیمی هنگام deprecated شدن موجودیت.

## 13. وضعیت S5.4-B

این سند فقط قرارداد و برنامه آزمون پیشنهادی را طراحی می‌کند:
- فایل JSON رجیستری ایجاد نشده است.
- هیچ کدی تخصیص یا تصویب نشده است.
- هیچ Validator یا تست اجرایی رجیستری نوشته یا اجرا نشده است.
- Schema، Adapter، Validator فعلی و چهار پایلوت تغییر نکرده‌اند.
- هیچ PDF یا منبع عملیاتی پردازش نشده است.

گام بعدی، تصمیم‌گیری کاربر درباره موارد بخش 12 است. پس از آن می‌توان نسخه مصوب قرارداد و Test Plan را تثبیت کرد؛ پیاده‌سازی همچنان نیازمند تأیید مستقل خواهد بود.
