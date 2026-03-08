import pysubs2


def clean_and_fix_subtitles(input_file, output_file):
    # 1. تحميل ملف الترجمة
    subs = pysubs2.load(input_file, encoding="utf-8")

    # كلمات الإعلانات التي تريد حذفها (أضف ما شئت)
    bad_words = ["Sub", "Enjoy", "Twitter", "ترجمة", "إعلان"]

    new_subs = []
    for line in subs:
        # 2. تنظيف الإعلانات
        is_bad = any(word.lower() in line.text.lower() for word in bad_words)
        if is_bad:
            continue

        # 3. حل مشكلة "اللون البرتقالي" (الأسطر الطويلة)
        # إذا كان السطر أطول من 45 حرف، نقسمه لسطرين
        if len(line.text) > 45 and "\\" not in line.text:
            words = line.text.split()
            mid = len(words) // 2
            line.text = " ".join(words[:mid]) + "\\N" + " ".join(words[mid:])

        # 4. إصلاح التوقيت القصير (تجنب الوميض)
        # إذا كانت المدة أقل من 1.5 ثانية، نزيدها قليلاً
        if line.duration < 1500:
            line.end = line.start + 1500

        new_subs.append(line)

    # 5. حفظ الملف النظيف
    subs.save(output_file, encoding="utf-8")
    print(f"✅ تم التنظيف! الملف الجديد هنا: {output_file}")


# --- جرب الكود هنا ---
# حط مسار ملفك الأصلي هنا
input_path = r"D:\User\Documents\test.srt"
# اسم الملف الجديد اللي بيطلع لك
output_path = r"D:\User\Documents\test.srt"

clean_and_fix_subtitles(input_path, output_path)