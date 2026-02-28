#!/usr/bin/env fontforge
import fontforge
import os

pairs = [
    ("Explex35ConsoleNF-Regular.ttf", "IBMPlexSansKR-Regular.otf", "MuxJK-Regular"),
    ("Explex35ConsoleNF-Bold.ttf", "IBMPlexSansKR-Bold.otf", "MuxJK-Bold"),
    ("Explex35ConsoleNF-Italic.ttf", "IBMPlexSansKR-Regular.otf", "MuxJK-Italic"),
    ("Explex35ConsoleNF-BoldItalic.ttf", "IBMPlexSansKR-Bold.otf", "MuxJK-BoldItalic"),
]

base_dir = "/tmp/font-merge/Explex_NF_v0.0.3/Explex35Console_NF/"
kr_dir = "/Users/juhyeonlee/Library/Fonts/"
out_dir = "/tmp/font-merge/output/"
os.makedirs(out_dir, exist_ok=True)

# Korean unicode ranges
kr_ranges = [
    (0x1100, 0x11FF),   # Hangul Jamo
    (0x3130, 0x318F),   # Hangul Compatibility Jamo
    (0xAC00, 0xD7AF),   # Hangul Syllables
    (0xA960, 0xA97F),   # Hangul Jamo Extended-A
    (0xD7B0, 0xD7FF),   # Hangul Jamo Extended-B
]

for base_file, kr_file, out_name in pairs:
    print(f"\n=== Merging {out_name} ===")

    base = fontforge.open(base_dir + base_file)

    # Use mergeFonts to bring in Korean glyphs
    base.mergeFonts(kr_dir + kr_file)

    # Now remove non-Korean glyphs that came from KR font
    # that would override the base Explex glyphs (ASCII, Latin, etc.)
    # We want to keep: Explex for everything EXCEPT Korean ranges
    # Since mergeFonts overwrites, we need a different approach

    base.close()

    # Better approach: open base, then for each Korean codepoint,
    # copy from KR font individually
    base = fontforge.open(base_dir + base_file)
    kr = fontforge.open(kr_dir + kr_file)

    # Re-encode KR font to Unicode BMP if CID-keyed
    if kr.is_cid:
        kr.cidFlatten()
    kr.encoding = "UnicodeBMP"

    for start, end in kr_ranges:
        print(f"  Copying range U+{start:04X}-U+{end:04X}...")
        kr.selection.select(("ranges",), start, end)
        kr.copy()
        base.selection.select(("ranges",), start, end)
        base.paste()

    # Update font metadata
    base.fontname = out_name.replace("-", "")
    base.familyname = "MuxJK"
    base.fullname = out_name.replace("-", " ")

    new_sfnt = []
    for lang, key, val in base.sfnt_names:
        if key in ("Family", "Preferred Family", "Compatible Full"):
            val = "MuxJK"
        elif key == "Fullname":
            val = out_name.replace("-", " ")
        elif key == "PostScriptName":
            val = out_name.replace("-", "")
        elif key == "UniqueID":
            val = "MuxJK-" + out_name.split("-")[1]
        new_sfnt.append((lang, key, val))
    base.sfnt_names = tuple(new_sfnt)

    outpath = out_dir + out_name + ".ttf"
    base.generate(outpath)
    print(f"  -> {outpath}")

    base.close()
    kr.close()

print("\n=== All done! ===")
