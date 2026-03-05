import xml.etree.ElementTree as ET
import os
from deep_translator import GoogleTranslator

sourceLang = 'en'
targetLang = 'sl'

filepath = ''


def get_translation(text):
    try:
        # Brezplačen prevod preko Google Translate motorja
        prevod = GoogleTranslator(source='en', target='sl').translate(text)
        return prevod
    except Exception as e:
        return f"Error wne translating: {e}"

def prevajalnik(filepath):
    if not os.path.exists(filepath):
        print(f"Error: file '{filepath}' doesn't exist.")
        return

    tree = ET.parse(filepath)
    root = tree.getroot()

    translations_all = root.findall(".//message")
    translations_unfinished = []

    for msg in translations_all:
        translation = msg.find("translation")
        if translation is not None:
            translation_has_text = translation.text is not None and translation.text.strip() != ""
            translation_is_done = translation.get("type") != "unfinished"
            if translation_has_text and translation_is_done:
                continue
            translations_unfinished.append(msg)

    translation_unfinished_count = len(translations_unfinished)
    if translation_unfinished_count == 0:
        print("All entried are already done!")
        return

    print(f"items found: {translation_unfinished_count}")
    print("Instructions: 'q' = exit | 'a' = accept google translate suggestion | 'Enter' without text = skip\n")

    try:
        for i, msg in enumerate(translations_unfinished, 1):
            source_text = msg.find("source").text
            translation = msg.find("translation")
            
            print(f"[{i}/{translation_unfinished_count}] Original: {source_text}")
            
            # Getting Google translate text
            translation_suggestion = get_translation(source_text)
            print(f"Google suggestion: {translation_suggestion}")
            
            input = input("Translation ('a' = accept suggestion, 'q' = quit): ").strip()

            if input.lower() == 'q':
                break
            
            translation_translated = ""
            if input.lower() == 'a':
                translation_translated = translation_suggestion
            elif input:
                translation_translated = input
            
            if translation_translated:
                translation.text = translation_translated
                if "type" in translation.attrib:
                    del translation.attrib["type"]
                
                tree.write(filepath, encoding="utf-8", xml_declaration=True)
                print("Saved.")
            
            print("-" * 30)

    except KeyboardInterrupt:
        print("\nCanceled. See you next time!")

    print(f"Finished! the file has been updated.")

if __name__ == "__main__":
    prevajalnik('Internationalization_sl.ts')