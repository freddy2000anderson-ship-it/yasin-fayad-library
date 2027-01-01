# مكتبة أبي عبد الله ياسين بن قاسم فياض

موقع مكتبة عربية متجاوبة متصل بقاعدة Supabase مستقلة. المشروع منفصل عن متجر مدى.

## النشر
فعّل GitHub Pages من Settings → Pages، واختر Deploy from a branch ثم main و /(root).

## الأمان
واجهة الموقع تستخدم Publishable Key للمتصفح فقط؛ صلاحيات الإضافة والتعديل والحذف محكومة بسياسات RLS في Supabase. لا تضع مفتاح service_role أو secret في ملفات الواجهة.
