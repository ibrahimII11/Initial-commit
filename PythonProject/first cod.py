f = open(r"C:\Users\User\Downloads\Zootopia 2 2025 1080p TS EN-RGB.ar arabic.srt", 'r', encoding='utf-8')

# كلمات الإعلانات اللي تبي تحذفها
bad_words = ["Sub", "Enjoy", "Twitter", "ترجمة"]

for line in f:
    if "-->" in line:
        print(line, end="")
    elif line.strip().isdigit():
        print(line.strip())
    else:
        # فحص: هل السطر يحتوي على أي كلمة من القائمة؟
        is_bad = False
        for word in bad_words:
            if word in line:
                is_bad = True
                break  # إذا لقينا كلمة واحدة تكفي، نوقف فحص

        # إذا السطر "نظيف" (مو إعلان)، اطبعه
        if not is_bad:
            print(line, end="")

f.close()



