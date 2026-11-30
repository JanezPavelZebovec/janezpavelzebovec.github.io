import csv
import copy
import re
from pathlib import Path
from lxml import etree

SVGNS = "http://www.w3.org/2000/svg"

BARVE = {
    "N": "#00ff00",
    "V": "#ff0000",
    "I": "#b2b2b2",
}
PRIVZETA_BARVA = "#007dff"

HTML = True # ali naj ustvari seznam prijemov v preprostem HTML

# ===========================================

with open("prijemi.csv", "r", newline="", encoding="UTF-8") as PRIJEMI:
    prijemi = list(csv.reader(PRIJEMI))[1:]

kl_drevo = etree.parse("slike/klarinet-poenostavljen.svg")

#os.makedirs("slike_prijemov", exist_ok=True)
mapa = Path("slike_prijemov")
mapa.mkdir(exist_ok=True)
for datoteka in mapa.glob("*.svg"):
    datoteka.unlink() # Izbrišemo vse datoteke SVG, ki so v mapi že od prej

def primi(gradnik, barva):
    slog = gradnik.get("style", "")
    if re.search(r"fill:[^;]*", slog):
        slog = re.sub(r"fill:[^;]*", f"fill:{barva}", slog)
    else:
        slog += f";fill:{barva}"
    gradnik.set("style", slog)

ime_prej = ""

if HTML:
    seznam = open(f"seznam_prijemov.html", "a", encoding="UTF-8")
    seznam.truncate(0)
    
prvi = True
for v in prijemi:
    if len(v) < 2:
        continue
    ime = v[0]
    tipke = v[1].split("-")

    if not tipke:
        print(f"Opozorilo: prijem za {ime} ni vpisan. Preskočen.")
        continue

    ime_stand = ime.replace(" ", "_").replace("/", "-")

    if HTML:
        if ime == ime_prej:
            stevec_ime += 1
        elif ime != ime_prej:
            stevec_ime = 0
            if not prvi:
                seznam.write("\t</div>\n")
                seznam.write(f"\t<figcaption>{ime_prej}</figcaption>\n")
                seznam.write("</figure>\n")
            prvi = False
            seznam.write(f"<figure id='{ime_stand}'>\n")
            seznam.write(f"\t<div class='slike'>\n")
        ime_prej = ime

    kl2_drevo = copy.deepcopy(kl_drevo) # ustvarimo dvojnik klarineta
    kl2_koren = kl2_drevo.getroot()

    if tipke != [""]:
        for t in tipke:
            barva = BARVE.get(t[0], PRIVZETA_BARVA)
            if t[0] in BARVE:
                t = t[1:]

            tipka = kl2_koren.xpath(f".//*[@id='T{t}']")
            if not tipka:
                print(f"Opozorilo: tipke T{t} ni bilo mogoče najti ({ime})")
                continue
            primi(tipka[0], barva)

    ime_datoteke = "slike_prijemov/" + ime_stand + "-" + str(stevec_ime) + ".svg"

    if HTML:
        seznam.write(f"\t\t<img src='{ime_datoteke}' alt='{ime} - {stevec_ime}' />\n")

    kl2_drevo.write(ime_datoteke, xml_declaration=True, encoding="UTF-8")

if HTML:
    seznam.write("\t</div>\n")
    seznam.write(f"\t<figcaption>{ime_prej}</figcaption>\n")
    seznam.write("</figure>\n")

    seznam.close()
