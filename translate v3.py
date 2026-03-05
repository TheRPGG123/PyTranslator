import xml.etree.ElementTree as ET
import os
from deep_translator import GoogleTranslator

def pridobi_ai_predlog(tekst):
    try:
        # Brezplačen prevod preko Google Translate motorja
        prevod = GoogleTranslator(source='en', target='sl').translate(tekst)
        return prevod
    except Exception as e:
        return f"Napaka pri prevodu: {e}"

def prevajalnik(pot_do_datoteke):
    if not os.path.exists(pot_do_datoteke):
        print(f"Napaka: Datoteka '{pot_do_datoteke}' ne obstaja.")
        return

    tree = ET.parse(pot_do_datoteke)
    root = tree.getroot()

    vsi_vnosi = root.findall(".//message")
    za_prevajanje = []

    for msg in vsi_vnosi:
        translation = msg.find("translation")
        if translation is not None:
            ima_besedilo = translation.text is not None and translation.text.strip() != ""
            je_dokoncan = translation.get("type") != "unfinished"
            if ima_besedilo and je_dokoncan:
                continue
            za_prevajanje.append(msg)

    skupaj = len(za_prevajanje)
    if skupaj == 0:
        print("Vsi vnosi so že prevedeni!")
        return

    print(f"Najdenih vnosov: {skupaj}")
    print("Navodila: 'q' = izhod | 'a' = sprejmi AI predlog | 'Enter' brez besedila = preskoči\n")

    try:
        for i, msg in enumerate(za_prevajanje, 1):
            source_text = msg.find("source").text
            translation = msg.find("translation")
            
            print(f"[{i}/{skupaj}] Original: {source_text}")
            
            # Pridobivanje AI predloga
            ai_predlog = pridobi_ai_predlog(source_text)
            print(f"AI predlog: {ai_predlog}")
            
            vnos = input("Tvoj prevod ('a' = AI, 'q' = quit): ").strip()

            if vnos.lower() == 'q':
                break
            
            koncni_prevod = ""
            if vnos.lower() == 'a':
                koncni_prevod = ai_predlog
            elif vnos:
                koncni_prevod = vnos
            
            if koncni_prevod:
                translation.text = koncni_prevod
                if "type" in translation.attrib:
                    del translation.attrib["type"]
                
                tree.write(pot_do_datoteke, encoding="utf-8", xml_declaration=True)
                print("Shranjeno.")
            
            print("-" * 30)

    except KeyboardInterrupt:
        print("\nPrekinjeno.")

    print(f"Končano. Datoteka je posodobljena.")

if __name__ == "__main__":
    prevajalnik('Internationalization_sl.ts')