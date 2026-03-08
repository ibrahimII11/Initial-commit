import pysubs2
import os


def optimize_subtitle(input_path):
    """
    Optimizes SRT files by fixing long lines, adjusting reading speed (CPS),
    and preventing time overlaps.
    """
    try:
        # Load the subtitle file
        subs = pysubs2.load(input_path, encoding='utf-8')

        # Sort subtitles by start time to ensure logical processing
        subs.sort()

        for i in range(len(subs)):
            line = subs[i]

            # 1. FIX LONG LINES (The "Orange Line" Issue)
            # If the line is longer than 36 characters, we split it using \N
            if len(line.text) > 36 and "\\N" not in line.text:
                words = line.text.split()
                if len(words) > 2:
                    mid = len(words) // 2
                    line.text = " ".join(words[:mid]) + "\\N" + " ".join(words[mid:])

            # 2. FIX READING SPEED (CPS - Characters Per Second)
            # We calculate the ideal duration based on character count
            clean_text = line.text.replace("\\N", "").strip()
            char_count = len(clean_text)

            if char_count > 0:
                # 15 characters per second is the industry standard for comfort
                ideal_duration = (char_count / 15) * 1000

                if line.duration < ideal_duration:
                    new_end = line.start + int(ideal_duration)

                    # Prevent Overlap: Ensure end time doesn't hit the next line
                    if i + 1 < len(subs):
                        next_start = subs[i + 1].start
                        # Leave a small gap (50ms) between subtitles
                        line.end = min(new_end, next_start - 50)
                    else:
                        line.end = new_end

        # Generate Output Path
        folder = os.path.dirname(input_path)
        base_name = os.path.basename(input_path)
        output_path = os.path.join(folder, f"OPTIMIZED_{base_name}")

        # Save the result
        subs.save(output_path, encoding='utf-8')
        print("\n" + "=" * 40)
        print(f"✅ SUCCESS: Subtitle Optimized!")
        print(f"📦 Saved as: OPTIMIZED_{base_name}")
        print("=" * 40)

    except Exception as e:
        print(f"❌ ERROR: {e}")


if __name__ == "__main__":
    print("--- Subtitle Optimizer & Fixer v1.0 ---")
    file_path = input("Drag and drop your SRT file here: ").strip().strip('"').strip("'")

    if os.path.exists(file_path):
        optimize_subtitle(file_path)
    else:
        print("❌ File not found! Please check the path.")

    input("\nPress Enter to exit...")