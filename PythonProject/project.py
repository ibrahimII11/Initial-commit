import os


def clean_ads(file_path):
    # كلمات نبي نحذفها من الترجمة
    ads_keywords = ["OpenSubtitles", "Subsource", "Translated by", "اشترك الآن"]

    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    with open(file_path, 'w', encoding='utf-8') as f:
        for line in lines:
            # إذا السطر ما فيه كلمات إعلانية، نخليه
            if not any(word in line for word in ads_keywords):
                f.write(line)

    print("✅ Subtitles cleaned successfully!")


# اسحب ملف الـ SRT هنا
target_file = input("Drag and drop your .srt file here: ").strip('"')
clean_ads(target_file)