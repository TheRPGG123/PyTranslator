import xml.etree.ElementTree as ET
import os

def prevajalnik(pot_do_datoteke):
    if not os.path.exists(pot_do_datoteke):
        print(f"Napaka: Datoteka '{pot_do_datoteke}' ne obstaja.")
        return

    try:
        # Preberemo XML datoteko
        tree = ET.parse(pot_do_datoteke)
        root = tree.getroot()
    except Exception as e:
        print(f"Napaka pri branju XML: {e}")
        return

    # Poiščemo vse vnose, ki potrebujejo prevod
    vsi_vnosi = root.findall(".//message")
    za_prevajanje = []

    for msg in vsi_vnosi:
        source = msg.find("source")
        translation = msg.find("translation")
        
        if translation is not None:
            # POGOJI ZA PRESKOK:
            # 1. Če ima translation besedilo IN nima atributa "unfinished", ga preskočimo
            ima_besedilo = translation.text is not None and translation.text.strip() != ""
            je_dokoncan = translation.get("type") != "unfinished"
            
            if ima_besedilo and je_dokoncan:
                continue
            
            za_prevajanje.append(msg)

    skupaj = len(za_prevajanje)
    if skupaj == 0:
        print("Vsi vnosi so že prevedeni!")
        return

    print(f"Najdenih vnosov za prevod: {skupaj}")
    print("Navodila: Vpišite prevod in pritisnite Enter. Za izhod vpišite 'q'.\n")

    stevilka = 1
    try:
        for msg in za_prevajanje:
            source_text = msg.find("source").text
            translation = msg.find("translation")
            
            print(f"[{stevilka}/{skupaj}]")
            print(f"Original: {source_text}")
            nov_prevod = input("Prevod: ").strip()

            if nov_prevod.lower() == 'q':
                print("Izhod iz programa...")
                break

            if nov_prevod:
                # Nastavimo novo besedilo
                translation.text = nov_prevod
                # Odstranimo atribut 'type="unfinished"', če obstaja
                if "type" in translation.attrib:
                    del translation.attrib["type"]
                
                # SPROTNO SHRANJEVANJE:
                # Takoj zapišemo v datoteko, da ne izgubimo napredka
                tree.write(pot_do_datoteke, encoding="utf-8", xml_declaration=True)
                print("Shranjeno.")
            else:
                print("Preskočeno (prazno).")
            
            print("-" * 30)
            stevilka += 1

    except KeyboardInterrupt:
        print("\n\nProgram prekinjen. Napredek je varno shranjen.")

    print(f"Končano. Datoteka '{pot_do_datoteke}' je posodobljena.")

if __name__ == "__main__":
    # Tukaj vpišite ime vaše datoteke
    prevajalnik('Internationalization_sl.ts')