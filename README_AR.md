# ACE Music V1 Flash — نسخة معاذ (Colab T4)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/moaazroushdy/ACE-Music-V1-Flash/blob/main/colab/ACE_Music_Colab_T4.ipynb)

نوت‌بوك جاهزة: Runtime → T4 GPU → Run all → أغنية عربية اختبار + 3 نسخ seeds + تنزيل.
الكود Apache-2.0، الأوزان Community License (تجاري مجانًا تحت 500 ألف دولار إيرادات سنوية).
الموسيقى بأمر صاحب الشغل فقط، وممنوع خلطها بتلاوة القرآن.
السكيل: ace-music-production في ريبوز معاذ (برومبتات كلمات مصرية + ستايل + QC).

## ⚠️ بوابة التشكيل العربي (إلزامية — رفض مالك 2026-12-27)
لا توليد عربي من غير **تشكيل كامل كل حرف** حسب
[`skills/arabic-tashkeel-for-ace/SKILL.md`](skills/arabic-tashkeel-for-ace/SKILL.md):
قاف عامية همزة (قاف دينية صريحة)، ة هاء ساكنة، سكون وقف آخر السطر،
شدة بحركتها، سطر = نَفَس واحد. افحص قبل التوليد:
`python3 skills/arabic-tashkeel-for-ace/scripts/tashkeel_ace_lint.py lyrics.txt`
وبعد التوليد transcribe-back بـWhisper عربي، وأذن المالك هي الحكم.
