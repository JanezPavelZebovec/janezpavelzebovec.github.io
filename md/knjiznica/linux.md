---
title: Linux
date: 2026-12-09
description: Priročnik za uporabo Linuxa, posebno skozi terminal
keywords: Linux, terminal, operacijski sistem
author: Janez Pavel Žebovec
---

Glej [Vodič skozi namestitev Linuxa](/moj_linux) za namestitev in ureditev
okolja, kot ga imam jaz in na katerega se ta priročnik tesno navezuje.

# Priročnik za Linux

Ta priročnik temelji na [Linux Debianu](https://www.debian.org/), v obliki,
kakršnega uporabljam jaz (glej tudi [Vodič skozi namestitev
Debiana](/moj_linux/), kjer je moje okolje podrobno opisano).

## *Struktura* shrambe

- **~/** = **/home/uporabniskoime/** – domača mapa: tu praviloma hraniš vse
  osebne datoteke
    - **.config/** – tu so praviloma nastavitvene datoteke programov
        - **sxhkd/sxhkdrc** – datoteka z osebnimi bližnjicami (da stopijo v
            veljavo spremembe v tej datoteki izvedi `pkill -usr1 -x sxhkd` ali znova
            zaženi sistem)
    - **.local/**
        - **bin/** – tu so praviloma osebni programčki
        - **/share/applications/** – tu so datoteke za slovarske datoteke programov
    - **.xinitrc** – datoteka z ukazi, ki se izvedejo ob zagonu računalnika
    - **.cache/dmenu_run** seznam programov v pasici [DMenuja](#DMenu)
    - **bash_history** – datoteka z zgodovino izvedenih ukazov v terminalu
- **/usr/share/doc/ncmpcpp/** primeri nastavitvenih datotek (z navodili in razlagami) za [NCMPCPP](#NCMPCPP)

## *Terminal* (jezik Bash)

- `cd ime_mape` = *change directory* -  premakni se v mapo
    - `cd ..` = premakni se v mapo višje, v starševsko mapo (dve višje: `cd
      ../..` itd.)
- `cp pot/do/kopirane_datoteke_mape pot/do/ciljne_datoteke_mape` = *copy* -
  kopiraj
    - `-r` = *recrusive* - kopiraj vključno s podmapami in datotekami/mapami v
      njih (pri kopiranju mape)
- `mv izvorna/pot ciljna/pot` = *move* - premakni/preimenuj
- `ls`= *list* -  izpiši vsebino mape
    - `-a` = *all* -  prikaži tudi skrite datoteke
    - `-v` - razvrsti po naravnih številih (npr. *a1, a2, a10, a21, ...*;
      namesto privzeto leksikografskega reda, npr. *a1, a10, a2, a21, ...*);
      prezre skrite datoteke z začetnim `.` ali `..`
- `ln ciljna_datoteka gledana datoteka` = *link*- ustvari povezavo med dvema
  datotekama, oz. preusmeritev na ciljno datoteko
    - `-s` = *soft* - datoteka kaže na drugo datoteko (ne pa na same podatke
      ciljne datoteke, kot to počne *hard link*)
- `/iskalni_niz` -  išče po iskalnem nizu po zapisu
- `mkdir ime_nove_mape` = *make directory* -  ustvari mapo
- `touch ime_nove_datoteke` -  ustvari novo datoteko
- `rm ime_datoteke` = *remove* -  odstrani predmet
    - `rm -r ime_mape` -  odstrani mapo z njeno vsebino
- `cat ime_datoteke` - izpiši vsebino datoteke
- `find -name ime_datoteke` - poišči datoteko
    - `find -type d -name ime_mape` = *directory* - poišči mapo
    - `find / -name ime_datoteke` - poišči v korenski mapi

Nadomestne oznake:

- `..` -  mapa eno raven višje, v kateri je trenutna mapa (`../..` pomeni mapo
  dve ravni navzgor itd.)
- `*` -  nadomesti karkoli (npr. `abc*`pomeni vsak niz znakov, ki se začne z
  *abc*)

Dodatno:

- `$(ukaz)` - uporabi izpis ukaza v ukazu

## *Sistemski* ukazi

- `sudo shutdown` - ugasni se
- `sudo reboot` - ponovno se zaženi
    - `sudo shutdown -r now` - potem, ko se ugasneš, se znova prižgi (precej
      enako zgornjemu)
- `startx` - zažene strežnik X, oz. privzeti grafični prikaz (to je lahko DWM,
  GNOME, KDE,...); prebere datoteko `~/xinitrc`, kjer so ukazi, ki naj se
  izvršijo med zagonom, tudi ukaz za zagon grafičnega okolja (`startx &`)
- `locale` - preveri lokalizacijo sistema (jezik, enote, ...)
- `chmod` - spreminjanje dovoljenj datotek
    - `chmod +x datoteka` - dodeli datoteki izvšilne pravice, da jo lahko recimo
      zaženeš kot ukaz v terminalu
- `man ime-programa` = *manuals* -  prikaži navodila programa
- `sudo dmidecode -t system` - izpiše lastnosti računalniške opreme (diski,
  spomin, model računalnika, ...)

### Zunanje naprave

- `lsblk` - izpiše vse priklopljene naprave (tudi npr. ključke USB)
- `xrandr` – izpiše ime zaslona in njegove možne povečave
    - `xrandr --output "ime-zaslona" --mode širinaxvišina` – izberi povečavo za
      določen zaslon
- `udisksctl`
    - `mount`/`unmount` - namesti/odmesti zunanji pogon (npr. `udisksctl mount
      -b /dev/sda1` namesti pogon);
- MTP (*Media Transfer Protocol*; vrsta povezave za prenos datotek med napravami, tudi med računalnikom in
  dlančnikom z Androidom):
    - `aft-mtp-mount /pot/do/datoteke` - namesti (vzpostavi povezavo) dlančnik,
      ga poveže na izbrano datoteko
    - `umount /pot/do/dlančnika` – odmesti (prekine povezavo) dlančnik
    - `pkill -f aft-mtp-mount` – ubije vse povezave MTP?

### Upravljanje programov

- `sudo apt install ime-programa` - namesti program
- `sudo apt update` - posodobi seznam nameščenih paketov
- `sudo apt upgrade` - posodobi programe
- `dpkg -l | grep ime-programa` - izpiše seznam vseh paketov, katerih ime
  ustreza izbranemu
- `ime-programa --version` -  izpiše različico programa
- `which ime-programa` -  izpiše kraj shrambe programa (običajno /usr/bin/)
- `sudo apt remove ime-programa` -  odstrani program, a ohrani nastavitvene
  datoteke (npr. /etc)
- `sudo apt purge ime-programa` -  odstrani program z vsemi nastavitvenimi
  datotekami
- `apt purge --remove ime-programa` -  odstrani program z vsemi nastavitvenimi
  datotekami
- `sudo apt clean` -  čiščenje predpomnilnika paketov, ki ga APT ustvari pri
  nameščanju ali posodabljanju programske opreme
- `sudo apt autoremove` - očisti nepotrebne pakete, ki so bili nameščeni kot
  odvisnosti

#### Nameščanje programov iz vira

- `make` - izvozi program, oz. prebere datoteko *makefile*
- `sudo make install` - izvozi in naloži program
        - `sudo make clean install` - naloži program in odstrani namestitvene
          datoteke (datoteke *build*) – običajno je priporočljivo uporabiti tega

**Primer Sucklessa**:

Priporočljivo je imeti vse programe nameščene iz vira v ločeni mapi, npr.
~/viri/.

`git clone` prenese v trenutno mapo, zato se pred prenašanjem premakni v ~/viri/
(ali kamorkoli, kjer hočeš to imeti shranjeno).

1. `git clone https://git.suckless.org/program` – prenos programa (za natančen
   naslov poglej na spletno stran)
2. `cd ~/viri/program` – pojdi v mapo programa, ki si ga prenesel in ga hočeš
   namestiti
3. `sudo make clean install` – namesti program, kot opisano [zgoraj](#Nameščanje
   iz vira)

Nastavitvena datoteka programa je config.h, config.def.h pa je varnostna kopija
te nastavitvene datoteke.

**Dodatki** (*Patches*):

1. Sledi povezavi na spletni strani "dodatka" in shrani datoteko dodatek.diff v
   ~/viri/program/patches/dodatek.diff
2. Prestavi se v mapo programa, ki mu "dodajaš" zadeve: `cd ~viri/program/`
3. Dodaj zadevo programu: `patch -i patches/dodatek.diff`
4. Ponovno namesti program z dodatkom: `sudo make clean install`

Odstranitev dodatka: ponovno zaženi ukaz za dodajanje, saj te nato vpraša, če
hočeš dodatek odstraniti.

### Ustvarjanje zagonskega ključka
(ang. *bootable USB drive*)

Zagonski ključek je običajno potreben pri nameščanju operacijskega sistema.

- Prenesi operacijski sistem. Privzeli bomo, da se prenešena datoteka ISO nahaja
  pod *pot/do/datoteke.iso*.
- Z uporabo `lsblk` ugotovi naziv ključka. Tu bom privzel, da se imenuje *sdb*
  (najpogostejše za USB), oz. se nahaja na /dev/sdb (pogosto pa se imenuje tudi
  *sda*).
- `sudo umount /dev/sdb*` – odklopi USB
- `sudo dd if=pot/do/datoteke.iso of=/dev/sdb` Dodatne možnosti (*parametri*)
  ukaza:
    - `status='progres` – sproti kaže napredek pri zapisovanju operacijskega
      sistema an ključek
    - `oflag=sync`

#### Ventoy

- `sudo bash VentoyWeb.sh`
- v brskalniku odpri <http://127.0.0.1:24680> in namesto Ventoy na izbrani
  zunanji pogon
- `sudo partprobe /dev/sda` (sda oz. kakršno ime ima tvoj pogon) – znova preveri
  *particijsko* preglednico pogona, da izpiše tudi novo ustvarjene *particije*
- kopiraj sliko v eno od dveh particij, ki se imenuje *Ventoy*
- odklopi pogon

## Omrežna povezava

- `ip link show` - preveri omrežni vmesnik(wlp2s0 je brezžično omrežje, enp1s0
  je kabelsko)
- `ip link set ime-vmesnika up` - omogoči vmesnik
- `ip route` - preveri prehod/vrata
- `sudo iwlist ime-vmesnika scan | grep ESSID` - preglej razpoložljiva omrežja
- `ping naslov_gostitelja_ali_naslov_IP` - s *pingom* preveri, če ti omrežje
  odgovarja - če si povezan (*8.8.8.8* oz. *google.com* je Google)

### NetworkManager

- `systemctl enable NetworkManager` -  omogoči upravitelja omrežja
- `systemctl start NetworkManager` - zaženi NetworkManager
- `systemctl status NetworkManager` - preglej stanje NetworkManagerja
- `systemctl restart NetworkManager` - znova zaženi NetworkManager

#### NMCLI
(Network Manager Client)

- `nmcli` - prikaže podroben seznam razpoložljivih omrežij;
    - `nmcli con` = `nmcli connection show` - prikaže seznam shranjenih omrežij;
        - `nmcli connection show --active` - prikaže seznam omrežij, na katera
          si trenutno povezan;
    - `nmcli connection up ime-omrežja` - poveže se na omrežje;
    - `nmcli connection down ime-omrežja` - prekine povezavo z omrežjem;
    - `nmcli device` > `nmcli device status` - prikaže strnjen seznam
      razpoložljivih omrežij
        - `nmcli device wifi` = `nmcli dev wifi` > `nmcli device wifi list` -
          pokaže razpožljiva brezžična omrežja (WiFi)
            - `nmcli device wifi connect ime_omrežja` - poveži se na brezžično
              omrežje (če nima gesla ali je to že shranjeno, ne rabiš podati
              gesla - če ne, glej spodaj)
                - `nmcli device wifi connect ime-omrežja password geslo` -
                  poveže se na brezžično omrežje, ki je zaščiteno z geslom
                  (geslo se nato po prvem uspešnem povezovanju shrani - glej
                  ukaz zgoraj);
            - `nmcli device wifi rescan` - znova išče za razpoložljivimi
              omrežji;
            - `nmcli device wifi show-password` = `nmcli device wifi show`  -
              pokaže kodo QR omrežja;
            - `nmcli device show`prikaže podroben seznam razpoložljivih omrežij;
    - `nmcli radio wifi` - preveri, če je omogočeno brezžično omrežje (WiFi),
      oz. naprava za brezžično omrežje;
        - `nmcli radio wifi on` - vklopi/omogoči napravo za povezovanje s
          brezžičnim omrežjem;

### Eduroam

1. Prenesi namestitveni program (ta program je v Pythonu) na strani
[cat.eduroam.org](https://cat.eduroam.org/).
2. Naredi datoteko izvršljivo z `sudo chmod +x ime_datoteke.py`.
3. Namesti odvisnosti (če tega ne narediš pred zagonom programa ti bo pač
program sam povedal, da moraš):
    - `python3`
    - `python3-dbus` <small>(vmesnik za sporazumevanje Pythona z D-Busom, ki
      omogoča pogovarjanje s programi kot je Network Manager)</small>
    - `network-manager`
    - če uporabljaš GUI tudi `network-manager-gnome`
4. Zaženi program `ime_datoteke.py`.

## Upravljanje datotečnih oblik

### Združevanje datotek

- `convert {imena_slik} ime_PDF-ja` - združi več slik JPG v en PDF
- `pdfjam {imena_PDF-jev} -o ime_nove_datoteke.pdf` -  združi več PDF-jev v
  enega
    - `-o` - ugane vrsto datotek za pretvorbo po končnicah teh datotek
    - `--paper velikost_strani` -  določi velikost strani v PDF-ju (npr.
      `--paper a4paper` za A4)
- `qpdf --empty {imena_PDF-jev} -- ime_nove_datoteke.pdf` -  združi PDF-je, pri
  čemer ohrani izvorne velikosti strani
    - `--empty` -  velikost strani ni opredeljena - vsem stranem določi enako
      najprimernejšo velikost
    - `--pages` - ohrani izvorne velikosti strani (?)

### Pretvarjanje datotek

- `mogrify -format vrsta-datoteke ime_datoteke` -  pretvori datoteke (z ustrezno
  končnico) v želeni vrsto datoteke (npr. pretvori sliko JPG v PDF: `mogrify
  -format pdf datoteka.jpg`)
    - `-format [vrsta-datoteke]` -  določi vrsto (*format*) datoteke (npr.
      `-format pdf` za PDF)
- `pandoc` - pretvornik *strukturiranih* besedilnih dokumentov
    - `-o izhodna_datoteka` -  ugane vrsto izhodne datoteke za pretvorbo po
      končnici te datoteke
    - `-f vrsta_datoteke` = *from* -  opredeli vrsto (*format*) vhodne datoteke
      (npr. `-f markdown`, `-f html`)
    - `-t vrsta_datoteke` = *to* -  opredeli vrsto (*format*) izhodne datoteke
    - `-s` = *standalone* - ustvari samostojen dokument (ne pretvori datoteke le
      kot del dokumenta; pri npr. HTML tako npr. doda še `<!DOCTYPE>`,
      `<html>`na začetku, ustvari `<head>`, metapodatke,`<body>`, ...)
    - ` pandoc predstavitev.md -t beamer -o predstavitev.pdf` - pretvorba v PDF
      s prosojnicami
    - `--toc` - v novem dokumentu ustvari kazalo
    - `--lua-filter=datoteka.lua` - pravila za pretvorbo (npr. za ustvarjanje
      ID-jev naslovov v ustrezni obliki)
    - `--metadata metapodatek="vrednost"` - doda metapodatek
        - `--metadata title="Naslov"` - doda izbrani naslov
        - `--metadata lang=sl` - doda slovenščino za jezik dokumenta
    - Za pretvorbo v HTML:
        - `--template=predloga.html` - novo datoteko ustvari po predlogi, kar
          omogoča popolen nadzor nad sestavo izhodnega HTML-ja (sicer pandoc
          uporabi svojo privzeto)
        - `-c slog.css` - doda povezavo do datoteke CSS sloga v datoteko HTML
          (torej vrstico `<link rel="stylesheet" href="slog.css" />`)
        - `-B dodatek.html` - doda na začetek `<body>`v izhodnem HTML (npr. za
          kazalno pasico, začeten Javascript, ...)
        - `-A dodatek.html` = *append* - doda na konec `<body>` v izhodnem HTML
          (uporabno npr. za nogo strani, dodajanje Javascripta za *analitiko*,
          ...)
        - `-H dodatek.html` = *head* - doda na začetek `<head>` v izhodnem HTML
          (uporabno za dodajanje metapodatkov `<meta>`, CSS-ja, JS-a, ...)
- `ffmpeg` - orodje za obdelavo posnetkov - pretvarjanje, obrezovanje,
  izrezovanje, združevanje, spreminjanje kakovosti, ločljivosti, dodajanje
  podnapisov, ...
    - `ffmpeg -i posnetek.mp3 -ss 00:00 -t 00:20 -c copy izsek.mp3` - obreži
      posnetek

### Stiskanje datotek

- `sudo apt install zip gzip tar`
- `zip -r moja_mapa.zip moja_mapa` – ustvari stisnjen (*.zip*) dvojnik mape
  *moja_mapa*# NCMPCPP

r               *repeat mode* - način ponavljanja
z               naključni način
y               način ene skladbe (po eni sladbi prekine predvajanje)
u               *update* - posodobi knjižnico
:               izvrši ukaz
i               pokaže podatke o skladbi


- `unzip moja_mapa.zip` – razširi stisnjeno mapo *moja_mapa.zip* v navadno mapo
  *moja_mapa*
- `tar -cvzf moja_mapa.tar.gz moja_mapa` – navadno mapo *moja_mapa* stisne v
  *moja_mapa.tar.gz* (c = *create*, v = *verbose*, z = uporaba (GNU)zip, f = za
  opredelitev imena izhodne datoteke); dvojna končnica je zaradi orodij TAR in
  GZIP
- `tar -xvzf moja_mapa.tar.gz` – razširi stisnjeno mapo *moja_mapa.tar.gz*
  (*.tar* - arhivska; *.gz* - stisnjena)

## Upravljanje sprememb datotek

- `diff izvorna_datoteka spremenjena_datoteka > spremembe.diff` - ustvari
  datoteko s spremembami (*patch*)
    - `-u` = *unified diff* - bolj berljiva oblika datoteke s spremembami
- `git diff > spremembe.patch` - ustvari datoteko s spremembami
- `patch < spremembe.diff` - uporabi popravke iz datoteke `.patch` ali `.diff`
  na izvirni datoteki v trenutni mapi
    - običajno je priporočljivo uporabiti *argument* `-p`, ki poskrbi za začetne
      poševnice pri imenih datotek za spremembo, torej: `patch -p1 <
      spremembe.diff`

### Git

[Git](https://git-scm.com/) je program za sledenje, upravljanje s spremembami
datotek. Uporablja se tudi v [Codebergu](https://codeberg.org/),
[Gitlabu](https://about.gitlab.com/), [GitHubu](https://github.com/) ...

- `git config --global` ... – uredi *globalne* nastavitve Gita (z zastavico
  `--global` velja za vsa skladišča, sicer pa privzeto le za *lokalno* –
  `--local`)
    - ... `user.name "up. ime"` – uporabniško ime
    - ... `user.email "el.pošta@domena"` – el. poštni naslov
    - ... `init.defaultBranch main` – privzeta veja se imenuje *main*
- `git clone URL` – prenese celotno oddaljeno skladišče na URL-ju z vso
  zgodovino na svojo napravo (ustvari *lokalen* dvojnik skladišča)
- `git init` – v trenutni *mapi* ustvari novo skladišče Git in skrito *mapo*
  **.git**, da lahko začne slediti spremembam v tem skladišču
- `git status` – preveri stanje Gita – ugotovi, katere datoteke so bile
  spremenjene, zbrisane, katerim datotekam Git še ne sledi
- `git add datoteke` – doda izbrane datoteke v Git, zabeleži njihove spremembe
  za nadaljne ustvarjanje sklopa sprememb z `commit` (`git add .` doda vse v
  *mapi* – imena *map*/datotek, za katere ne želiš, da sledi njihovim
  spremembam, dodaj v datoteko **.gitignore**) 
- `git commit` – ustvari sklop sprememb (*commit*)
    - ... `-m "opomba"` = *message* - opomba/povzetek sprememb (brez `-m` odpre
      urejevalnik besedila)
- `git log` – izpiše zgodovino sklopov sprememb (*commitov*)
    - ... `--oneline` – izpiše sklope sprememb strnjeno vsakega v svojo vrstico
- `git diff` – izpiše nezabeležene (pred `add`) spremembe sledenih datotek
    - ... `--staged` – izpiše že zabeležene spremembe (z `add`), ki še
      čakajo na svoj sklop sprememb (`commit`)
    - ... `> spremembe.patch` – spremembe shrani v posebno datoteko
- `git restore ime_datoteke` – prekliče spremembe izbrane datoteke po zadnjem
  sklopu sprememb (`commit`; preklic je nepovraten)
    - `git restore --staged ime_datoteke` – prekliče `add` (datoteko odstrani iz
      zabeleženih sprememb, vsebine ne spreminja)
- `git branch` – izpiše vse *lokalne* veje, trenutna je označena z zvezdico (\*)
    - `git branch -a` – izpiše vse veje, tudi oddaljene
- `git switch ime_veje` – preklopi na drugo vejo
- `git checkout -b ime_nove_veje` = `git branch main` + `git checkout main` – ustvari
  novo vejo in se nanjo priklopi 
- `git branch -d ime_veje` – izbriše izbrano vejo

Povezovanje z oddaljenim skladiščem:

- `git remote add origin URL` – opredeli mesto oddaljenega skladišča (to je
  potrebno le prvič)
- `git push -u origin main` – poveže *lokalno* vejo *main* z vejo *main* v
  oddaljenem skladišču in objavi *lokalne* spremembe v oddaljeno skladišče
    - `-u` = `--set-upstream` – nastavi nadrejeno vejo
    - `main` – nastavi vejo, na kateri objavljamo (*main* je ime glavne veje)
- `git fetch` – prenese spremembe (nove sklope sprememb) iz oddaljenega
  skladišča, a jih še ne vključi v *lokalno* vejo
- `git merge ime_veje` – združi vejo v trenutno
- `git pull` = `git fetch` + `git merge` – prenese spremembe, narejene v
  oddaljenem skladišču in združi z *lokalno* vejo
- `git remote -v` – izpiše, kateri URL-ji se uporabljajo za `remote`

Povezava SSH z oddaljenim strežnikom:

- `ssh -T git@github.com` – preveri overitev s ključem prek SSH
- `ssh-add ~/.ssh/id_ed25519` – doda ključ
- `ssh-add -l` – preveri ključe, dodane v `ssh-agent`

## Ključi in gesla

### GPG

- `gpg --list-keys` – izpiše vse ključe GPG
- `gpg --full-generate-key` – ustvarjanje novega ključa GPG 
- `gpg --edit-key ime_ključa` – uredi ključ
    - `save` – shrani spremembe in konča z urejanjem ključa
    - `list` – izpiše ključ in morebitne podključe
    - `passwd` – sprememba gesla
    - `expire` – uredi rok veljavnosti
    - `adduid` – doda nov UID (to je potrebno tudi, če želiš spremeniti starega)
    - `uid stevilka_uid` – razveljavi UID z določeno številko
- `gpg --passwd ime_ključa` – spremeni geslo ključa
- `gpg --import ime_ključa_za_preklic` – prekliči ključ GPG z datoteko za
  preklic
- `gpg --export --armor ime_ključa` – vrne javni ključ ključa GPG
    - `--armor` – zagotovi, da izpiše v besedilni obliki, ne binarni
    - `--output izhodna_datoteka.gpg.pub` – zapiše ključ še v datoteko

**Šifriranje in odšifriranje datotek/sporočil**:

- `gpg --recipient javni_ključ_prejemnika --encrypt izbrana_datoteka`
  – zašifrira izbrano datoteko s tujim javnim ključem in shrani v novo (binarno) datoteko
  s končnico *.gpg*.
  - `gpg --armor --recipient javni_ključ_prejemnika --encrypt izbrana_datoteka` – zašifrira
    v nebinarno datoteko (golo besedilo)
- `gpg --decrypt datoteka.gpg` – odšifrira datoteko s tvojim zasebnim ključem
  (ki je v paru z uporabljenim javnim ključem za šifriranje); če je bilo izvorno
  zašifrirano v binarno datoteko, bo tudi odšifriralo v binarno datoteko

**Podpisovanje**:

- `gpg --local-user zasebni_ključ_pošiljatelja --detach-sign izbrana_datoteka` – iz izbrane
  datoteke ustvari pripadajoči *hash*, ki ga združi z zasebnim ključem in ustvari novo
  podpisano datoteko s končnico *.sig*
- `gpg --verify podpisana_datoteka.sig datoteka` – preveri, ali je datoteka
  podpisana z zasebnim ključem pošiljatelja in je vsebina datoteke nespremenjena

**Hkratno zašifriranje in podpisovanje**

- `gpg --local-user zasebni_ključ_pošiljatelja ime_ključa --recipient javni_ključ_prejemnika --sign --encrypt datoteka` –
    zašifrira in podpiše datoteko/sporočilo v novi datoteki s končnico *.gpg*
- `gpg --decrypt datoteka.gpg` – odšifrira in preveri podpis

### Pass

[Pass](https://www.passwordstore.org/) je upravitelj gesel, ključev.

- `pass init id_gpg_ključa`
- `pass git init` – omogoči beleženje zgodovine z GIT-om (izbirno)
- `git fetch` – prenese spremembe iz oddaljenega imenika, a jih še ne vključi v
  *lokalno* vejo
- `git merge ime_veje` – združi vejo v trenutnoGIT-om (izbirno)
- `pass insert pot/do/ime_gesla` – dodaj geslo na določeno mesto v hierarhiji
  gesel
    - `pass insert -m pot/do/ime_gesla` – dodaj geslo in druge vrednosti (npr. up.
      ime, URL); `-m` = `--multiline`

      Primer vnosa v *standardni* obliki:

      ```
      moJEzapLEteNogeslo
      url: spletisce.com
      user: JanezNovak
      ```
- `pass show pot/do/ime_gesla` – izpiše shranjeno geslo
    - `pass show -c pot/do/ime_gesla` – kopira shranjeno geslo v odložišče, kjer
      se po 45 sekundah samodejno izbriše
- `pass edit pot/do/ime_gesla` – urejanje gesla

Če želiš uporabljati [DMenu](https://tools.suckless.org/dmenu/) za pridobivanje
gesel iz shrambe, kopiraj prrogramček, nameščen že skupaj s Passom, na svoj
*PATH*:

- `sudo cp /usr/share/doc/pass/examples/dmenu/passmenu ~/.local/bin/passmenu`

Passmenu izbrano geslo za 30 sekund *kopira* v odložišče.

### Aerc

[Aerc](https://aerc-mail.org/) je preprost poštni odjemalec

**Bližnjice**:

- <kbd>j</kbd> / <kbd>k</kbd> – pomikanje dol/gor po sporočilih
- <kbd>Shift+j</kbd> / <kbd>Shift+k</kbd> – pomikanje dol/gor po stranskem oknu
  map
- <kbd>Ctrl+n</kbd> / <kbd>Ctrl+p</kbd> – prehod med zavihki
- <kbd>Enter</kbd> – odpri izbrano sporočilo
    - <kbd>Ctrl+j</kbd> / <kbd>Ctrl+k</kbd> – premikaj po delih večdelnih
      sporočil (sem spada vsebina in npr. priponke)
    - <kbd>q</kbd> – zapri sporočilo
- <kbd>C</kbd> – sestavi novo sporočilo
- <kbd>rr</kbd> – odgovori vsem na sporočilo
- <kbd>rq</kbd> – odgovori vsem na sporočilo in samodejno dodaj citirano vsebino
  sporočila, na katerega odgovarjaš
- <kbd>Rr</kbd> – odgovori na sporočilo
- <kbd>Rq</kbd> – odgovori na sporočilo  in samodejno dodaj citirano vsebino
  sporočila, na katerega odgovarjaš

Glej tudi [aerc docs](https://aerc-docs.com/).

pgxw cuuj jruz qqux
Posta25ms06!
## Strežnik

### SSH

Do strežnika v lokalnem omrežju dostopaš z `ssh up_ime@ip`, po čemer moraš
vnesti še geslo. Povezavo SSH prekineš z `exit`.

Za olajšam dostop na osebnem računalniku:

- `ssh-keygen` – začni ustvarjanje para ključev SSH (zasebni in javni)
- `ssh-copy-id -i .ssh/ime_datoteke_javnega_kljuca.pub up_ime@ip` – deli javni
  ključ s strežnikom
- zdaj lahko dostopaš do strežnika s svojim ključem SSH: `ssh -i .ssh/ime_datoteke_zasebnega_kljuca 'up_ime@ip'`

Za še priročnejši dostop v **~/.ssh/config** dodaj:

    Host vzdevek
        HostName URL_ali_IP
        User up_ime_na_strezniku
        IdentityFile ~/.ssh/ime_datoteke_zasebnega_kljuca

Zdaj lahko do strežnika dostopaš zgolj z `ssh vzdevek` (ali `up_ime@vzdevek`).

### SCP

Datoteko lahko kopiraš v oddaljeni imenik z `scp pot/do/lokalne/datoteke up_ime@strežnik:pot/do/oddaljenega/imenika`.

### Hetzner

- `ssh-keygen -t ed25519 -C "tvoje_ime" -f pot/do/datoteke` - ustvari ključ SSH
  - javnega (daš ga Hetznerju) in zasebnega (ostane pri tebi);
    - `-t ed25519` - opredeli vrsto ključa, oz. *kriptografskega algoritma*
      (Ed25519 je med najvarnejšimi);
    - `-C "tvoje_ime` - opredeli opombo (*comment*), oz. ime ključa, ki si ga
      sam izbereš, da veš za katerega gre (posebno če jih imaš več);
    - `-f pot/do/datoteke` - določi mesto, kamor naj se ključ shrani in ime
      datoteke (privzeto je to `~/.ssh/id_ed25519`) - ta *parameter* sicer ni
      nujen, saj te po njem program sam vpraša, če ga ne navedeš
- `ssh-keygen -p -f ~/.ssh/id_ed25519` - spremeni geslo ključa (torej ga s tem
  lahko tudi odstraniš, če poznaš trenutno geslo);

`ssh-keygen` ustvari zasebni ključ *id_[vrsta]* in javni ključ *id_[vrsta].pub*.
Javni ključ moraš shraniti na strežniku v datoteko *.ssh/authorized_keys*.

- `ssh up_ime@tvoj_naslov_IP` - predstavi strežniku svojo napravo (za
  uporabniško ime uporabi tisto s K-jem, *K{deset števk}*)
- `ssh-add ~/.ssh/id_ed25519` - dodaj ključ v `ssh-agent`
- `curl {možnosti} URL` - pridobivanje podatkov od oddaljenega strežnika ali
  pošiljanje podatkov oddaljenemu strežniku
    - `-L` - sledi preusmeritvam, dokler ne dospe do cilja

*Lokalni* strežnik za npr. razvijanje spletišč:

- `python3 -m http.server 8000` – zagon Pythonovega strežnika
- odpri stran *localhost:8000* v brskalniku

### *Lokalni* strežnik

*Lokalni* strežnik se uporablja predvsem pri razvijanju spletnih strani.

- `python3 datoteka.py` - zaženi Python datoteko
- `live server` - zažene lokalni strežnik, brez dodatnih opredelitev odpre
  *index.html* v mapi, kjer je bil ukaz izveden
    - `live server --open=pot/do/datoteke` - zažene lokalni strežnik in odpre
      izbrano datoteko
- `php -S localhost:8000` – streže na *lokalnem* naslovu <http://localhost:8000>

## Podatkovne zbirke SQL

- `SELECT * FROM ime_preglednice` – izpiše vse v preglednici
    - `SELECT ime_stolpca FROM ime_preglednice` – izpiše podatke določenega
    stolpca v preglednici
    - `SELECT * FROM ime_preglednice ORDER BY ime_stolpca`

Primerjava skladnje:

</div>

| MariaDB | PostgreSQL |
| --- | --- |
| `sudo mariadb` | `sudo -u postgres psql` |
| `CREATE USER 'ime_up'@'localhost' IDENTIFIED BY 'geslo';` | `CREATE USER ime_up WITH PASSWORD 'geslo';` |
| `SHOW DATABASES;` | `\l` |
| `SHOW USERS;` | `\du` |
| `USE ime_zbirke;` | `\c ime_zbirke` |
| `exit;` | `\q` |

<div class="content">

### MariaDB

- `sudo apt install mariadb-server` – namesti strežnik
  [MariaDB](https://mariadb.com/) (različica MySQL?)
- `sudo systemctl status mariadb` – preveri stanje zbirke SQL
- `sudo systemctl start mariadb.service` – zažene storitev MariaDB (je to sploh
  potrebno?)
- `sudo mariadb` – tako vstopiš v zbirko (morda deluje tudi `sudo mariadb -u
  root`, da si uporabnik kot *root* in `mariadb -uuporabnik -pgeslo
  ime_zbirke`?)
    - `exit;` – izhod iz zbirke
    - `CREATE DATABASE moja_zbirka CHARACTER SET utf8mb4 COLLATE
      utfmb4_unicode_ci;` – ustvari zbirko z imenom *moja_zbirka* s polnim
      Unikodom (utf8mb4 – UTF8, ki vključuje tudi 4-bitne znake), kar prepreči
      težave s šumniki, posebnimi znaki; ter zagotovi pravilno
      slovensko/Unikodno razvrščanje besedila, ki ne razlikuje med velikimi in
      malimi črkami (*_ci* = *case insensitive*), dobra izbira bi bila tudi
      *utf8mb4_uca1400_as_ci* (utf8mb4 – kateri nabor znakov, uca1400 –
      algoritem za razvrščanje, *as* = *accent sensitive* – razlikuje npr. med
      sičniki in šumniki, *ci* – ne razlikuje med veliki in malimi črkami)
    - `CREATE USER 'uporabnik'@'localhost' IDENTIFIED BY 'geslo';` – ustvari
      uporabnika zbirke z up. imenom *uporabnik*, ki se sme povezati preko
      *lokalnega* strežnika (*localhost*); dodelimo mu še geslo za prijavo
    - `GRANT ALL PRIVILEGES ON moja_zbirka.* TO 'uporabnik'@'localhost';` –
      dodeli uporabniku vse pravice do vseh preglednic v zbirki (.\*)
    - `SHOW GRANTS FOR 'uporabnik'@'localhost';` – preglej dovoljenja za
      uporabnika
    - `ALTER USER 'uporabnik'@'localhost' IDENTIFIED VIA mysql_native_password
      USING PASSWORD('geslo');` – uporabnika izrecno nastavimo na geselno
      *avtentikacijo*
    - `FLUSH PRIVILEGES;` – MariaDB ponovno naloži, oz. osveži pravice in
      zagotovi, da začnejo veljati takoj
    - `ALTER USER 'uporabnik'@'localhost' IDENTIFIED BY 'novo_geslo';` –
      spremeni geslo uporabnika
    - `DROP USER 'uporabnik'@'localhost';` – izbriše uporabnika
    - `DROP DATABASE knjige_dev;` – izbriše zbirko
    - `USE moja_zbirka;` – vstopi v zbirko "moja_zbirka"
- `sudo mariadb` – prijava v mariadb kot *root*
- `mariadb -u uporabnik -p moja_zbirka` – prijava uporabnika v zbirko (v
  naslednjem koraku moraš vnesti še geslo uporabnik)
    - `CREATE TABLE moja_preglednica (` – ustvari preglednico z imenom
      *moja_preglednica* v zbirki
        - `id INT AUTO_INCREMENT PRIMARY KEY,`
        - `ime VARCHAR(255) NOT NULL,` – opredeli stolpec *ime* za nize, dolžine
          največ 255; vse vrstice rabijo imeti ime
        - `podime VARCHAR(255),` – opredeli stolpec *podime* za nize, dolžine
          največ 255, ki je lahko tudi prazen
        - `stevilke INT,` – opredeli stolpec *stevilke* številk
- `SHOW DATABASES;` – izpiše seznam podatkovnih zbirk

### PostgreSQL

Ukazi, ki jih izvedeš v okolju terminala, so označeni z dolarjem $, ukazi v
okolju PostgreSQL pa s ključnikom \#.

**Namestitev**:

- $ `sudo apt install postgresql` – namesti
  [PostgreSQL](https://www.postgresql.org/)
- $ `sudo apt install postgresql-contrib`
- $ `sudo systemctl status postgresql` – preveri stanje (mora biti *enabled* in
  *active*)

**Dostop**:

- $ `sudo -u postgres psql` – dostopaj do PostgreSQL kot privzeti vrhovni
  uporabnik (ang. *superuser*) *postgres*
- $ `sudo -u postgres createuser --superuser up_ime` – ustvari uporabnika z
  enakim imenom kot *root* v Linuxu, da ne potrebuješ vsakič `-u postgres`, ker
  PostgreSQL, če ni naveden uporabnik, preveri, če obstaja kakšen uporabnik z
  enakim imenom kot v Linuxu
- \# `CREATE USER uporabnik WITH PASSWORD 'geslo'` – ustvari uporabnika in mu
  dodeli geslo
- $ `psql -h localhost -d ime_podatkovne_zbirke -U ime_uporabnika` – prijava v
  določeno podatkovno zbirko
- vsakokratnemu navajanju `-h localhost` za naslov podatkovne zbirke se lahko izogneš, če v
  **~/.bashrc** ali **~/.profile** dodaš `export PGHOST=localhost`?

**Ukazi PostgreSQL**:

- \# `\i ime_datoteke` – izvedi ukaze iz datoteke
- \# `\l` – izpiše seznam podatkovnih zbirk z njihovimi lastnostmi
- \# `\connect ime_podatkovne_zbirke` = `\c ...` – poveži se s podatkovno zbirko
    - \# `\c ime_podatkovne_zbirke ime_uporabnika` – poveži se kot določen
      uporabnik
- \# `\dt` – izpiše vse preglednice podatkovne zbirke
- \# `\dn` – izpiše vse *sheme*
- \# `\du` – izpiše vse uporabnike z njihovimi pravicami in vlogami
    - \# `du ime_uporabnika` – izpiše podatke o uporabniku
- \# `\d ime_preglednice` – izpiše stolpce/*shemo* preglednice # `\d+
  ime_preglednice` – podrobnejši izpis
- \# `\df` – izpiše vse *funkcije*
- \# `\q` – izhod iz PostgreSQL

**Izgradnja podatkovne zbirke**:

- Ustvarjanje zbirke:
    - $ `psql -u postgres createdb ime_zbirke`
        - $ `psql -u postgres createdb -O uporabnik_lastnik ime_zbrike` – določitev
      lastnika ob ustvarjanju nove zbirke
    - \# `CREATE DATABASE ime_zbirke WITH OWNER ime_up ENCODING 'UTF8';`
- Ustvarjanje *sheme* (povezan moraš biti na zbirko, v kateri želiš *shemo*
  ustvrjati):
    - \# `CREATE SCHEMA ime_sheme;`
        - \# `CREATE SCHEMA ime_sheme AUTHORIZATION ime_vloge;` – določitev
          lastnika *sheme*
- Ustvarjanje preglednice:
    - \# `CREATE TABLE ime_preglednice ( ... )`
- Ustvarjanje zbirke z zagonom datoteke SQL:
    - $ `psql -U uporabnik -d postgres -f /absolutna/pot/do/datoteke.sql`
    - \# `\c postgres`, \# `\i /absolutna/pot/do/datoteke.sql` ?

**Spreminjanje zbirke**:

- Spreminjanje dovoljenj:
    - \# `GRANT ALL PRIVILEGES ON DATABASE zbirka TO uporabnik;` – da
      uporabniku vsa dovoljenja za zbirko
    - \# `GRANT ALL ON SCHEMA shema TO uporabnik;`
    - \# `GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA shema TO uporabnik;` –
      vsa dovoljenja za preglednice v shemi
    - \# `GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA shema TO uporabnik;`
    - \# `GRANT ALL PRIVILEGES ON ALL FUNCTIONS IN SCHEMA shema TO uporabnik;`
- Preimenovanje zbirke:
    - \# `ALTER DATABASE staro_ime_zbirke RENAME TO novo_ime_zbirke;`

**Brisanje**:

- Brisanje zbirke:
    - \# `DROP DATABASE ime_zbirke;`
    - $ `dropdb ime_zbirke`
- Brisanje *sheme* (povezan moraš biti na zbirko, v kateri brišeš *shemo*):
    - če ni prazna: \# `DROP SCHEMA ime_sheme CASCADE;`
    - če je prazna: \# `DROP SCHEMA ime_sheme;`

## Programi

### ST
(Simple Terminal)

Bližnjice:

- <kbd>Ctrl+c</kbd> - ustavi program, ki se izvaja v terminalu
- <kbd>Ctrl+Shift+c</kbd> = *copy* - kopira izbrano besedilo v odložišče
- <kbd>Ctrl+Shift+v</kbd> = <kbd>[sredinska tipka]</kbd> - prilepi iz odložišča
- <kbd>/</kbd> – v iskalni način

Ukazi:

- `clear` - počisti prejšnje ukaze in izpise v oknu;
- `ime-programa &` -  zažene program v ozadju (za delovanje brez izpisov v
  terminal, kjer je bil odprt)

### DWM
(Dynamic Window Manager)

Za tipko *Mod1* se običajno uporablja/nastavi tipka *Super*.

- <kbd>Ctrl+Shift+Q</kbd> =*quit* – zaustavi DWM
- <kbd>F11</kbd> -  celozaslonski način
- <kbd>Mod1+Shift+c</kbd> = *close* -  zapri trenutno okno
- <kbd>Mod1+Enter</kbd> -  nastavi prvo okno pod glavnim kot glavno
- <kbd>Mod1+j/k</kbd> -  premikni se po oknih naprej/nazaj
- <kbd>Mod1+Tab</kbd> -  premikaj se med okni
- <kbd>Mod1+l/h</kbd> -  povečaj/zmanjšaj širino stranskih oken
- <kbd>Mod1+i/d</kbd> = *increase*/*decrease* -  povečaj/zmanjšaj število oken kot glavna
- <kbd>Mod1+[0 - 9]</kbd> -  preklopi delovno površino (pod 0 so vsa odprta
  okna)
- <kbd>Mod1+Shift+[0 - 9]</kbd> -  dodeli oknu drugo oznako (tj. delovno
  površino; <kbd>Mod1+Shift+0</kbd> dodeli oknu vse oznake 1 - 9)
    - <kbd>Mod1+Shift+Ctrl+[0 - 9]</kbd> -  dodeli oknu dodatno oznako poleg
      trenutne
- <kbd>Mod1+b</kbd> = *bar* -  prikaži/skrij zgornjo pasico
- <kbd>Mod1+m</kbd> = *main* – v način enega vidnega okna
- <kbd>Mod1+t</kbd> = *tiles* -  pojdi v prikaz oken v mozaičnem načinu
- <kbd>Mod1+Tab</kbd> - premikaj se med okni
- <kbd>Mod1+a</kbd> - odpre meni
- <kbd>Mod1+Shift+Enter</kbd> - odpre terminal
- <kbd>Ctrl++/-</kbd> - povečaj/pomanjšaj velikost pisave

### VIM

**Ukazi**:

- `e` = *edit* -  urejaj datoteko (če ni opredeljena druga datoteka, posodobi
  trenutno, za primer, da je bila spremenjena drugje)
    - `e ime_datoteke` -  urejaj (odpri) datoteko
- `bd` -  preneha z urejanjem trenutno ogledovane datoteke (zapre za urejanje)
- `<` oz. `>` -  zamakni vse označene vrstice v levo oz. desno
- `s/niz/zamenjava` -  zamenja niz v trenutni vrsticii
    - `%s/niz/zamenjava/g` -  zamenja niz v vseh vrsticah
    - `%s/niz/zamenjavanew/gc` - za vsako zamenjavo vpraša
- `N` – skoči v vrstico številka N

Nastavitveni ukazi:

- `set wrap` / `set nowrap` – nastavi prelom, oz. odnastavi prelom prikaza
  vrstic glede na širino okna seje
- `set tabstop=4` – nastavi širino zamika vrstic (*taba*) na 4 znake
- `set textwidth=80 linebreak` – nastavi širino besedila na 80 znakov,
  `linebreak` omogoči samodejno prelamljanje vrstice, ko je dosežena ta meja.
- `set background=dark` / `set background=light` – spreminjaj barvni način
  (temen/svetel)
- `set foldmethod=metoda` – nastavi metodo zlaganja vrstic; metode, ki so na
  voljo: `manual`, `indent` (glede na zamike), `syntax`, `marker`, `expr`, `diff`

Tovrstni ukazi se uporabljajo tako v nastavitveni datoteki
[vimrc](/moj_linux/home/janezpavel/.config/vim/vimrc), kot tudi
znotraj seje, kjer v ukazni način vstopiš z bližnjico `:`.

**Bližnjice**:

- <kbd>:</kbd> – preklopi v ukazni način
- <kbd>i</kbd> = *insert* – preklopi v urejevalni način
- <kbd>v</kbd> = *visual* – preklopi v ogledovalni način, v katerem lahko
  izbiraš besedilo, uporabljaš vse bližnjice
    - <kbd>Shift+v</kbd> -  preklopi v ogledovalni način vrstic (za izbiranje
      celotnih vrstic)
- <kbd>Shift+2</kbd>, oz. <kbd>"</kbd> -  izberi register odložišča (odložišče
  moraš izbrati pred kopiranjem z npr. </kbd>y</kbd>)
    - <kbd>+</kbd> -  "običajen" register
    - <kbd>\*</kbd> -  register terminala
    - <kbd>0</kbd> -  register zadnjega kopiranja z <kbd>y</kbd> (*yank*, ne pa
      tudi izrezovanja z <kbd>d</kbd>)
- <kbd>y</kbd> = *yank* -  kopiraj
- <kbd>d</kbd> -  izreži (tj. kopiraj in izbriši)
- <kbd>p</kbd> = *paste* -  prilepi
- <kbd>u</kbd> = *undo* -  korak nazaj v zgodovini urejanja
- <kbd>r</kbd> = *redo* -  korak naprej v zgodovini urejanja
- <kbd>gg</kbd> -  na začetek datoteke
- <kbd>Shift+g</kbd>  -  na konec datoteke
- <kbd>0</kbd> -  na začetek trenutne vrstice (v urejevalnem načinu deluje le
  splošni <kbd>Home</kbd>, kar je običajno <kbd>Fn+levo</kbd>)
- <kbd>$</kbd> -  na konec trenutne vrstice (v urejevalnem načinu deluje le
  splošni <kbd>End</kbd>, kar je običajno <kbd>Fn+desno</kbd>)
- <kbd>Tab</kbd> – premikaj se med urejevanimi datotekami
- <kbd>gq</kbd> – prilagodi širine vrstic izbranega besedila na anstavljeno
  širino z `set textwidth=80` (glej nastavitvene ukaze zgoraj)
    - <kbd>gqip</kbd> – prilagodi širine vseh vrstic v trenutnem odstavku (ne da
      bi bile vse izbrane)

Zlaganje vrstic (*folding*):

- <kbd>zc</kbd> / <kbd>zo</kbd> zapri/odpri zavihek
- <kbd>za</kbd> preklopi odprtost trenutnega zavihka
- <kbd>zM</kbd> / <kbd>zR</kbd> zapri/odpri vse zavihke

Dodajanje niza v več vrstic hkrati (a navpično poravnano):

1. na mesto urejanja v prvi vrstici,
2. <kbd>Ctrl+v</kbd>
3. označi stolpec (gor/dol)
4. <kbd>Shift+i</kbd>, dodaj,
5. <kbd>Esc</kbd>, <kbd>Esc</kbd>

### LF

Uporablja podobne bližnjice kot VIM:

- <kbd>r</kbd> = *rename* -  preimenuj predmet
- <kbd>y</kbd> = *yank* -  kopiraj
- <kbd>d</kbd> -  izreži
- <kbd>p</kbd> = *paste* -  prilepi
- <kbd>c</kbd> = *clear* -  prekliči ukaze (kopiraj, izreži prilepi, ... za
  izbrane predmete)
- <kbd>Space</kbd> -  izberi/odizberi predmet
- <kbd>v</kbd> = *invert* -  obrni izbor
- <kbd>u</kbd> = *unselect* -  odizberi vse
- <kbd>gg</kbd> -  premakni se na vrh seznama predmetov
- <kbd>Shift+g</kbd> -  premakni se na dno seznama predmetov
- <kbd>s</kbd> = *sort* -  razvrsti
- <kbd>z</kbd> - nastavi
    - <kbd>**h**</kbd> = *hidden* -  skrij/prikaži skrite datoteke
    - <kbd>**r**</kbd> = *reverse* -  razvrsti predmete v obratnem vrstnem redu
    - <kbd>**t**</kbd> = *time* - prikaži čas datotek/map
    - <kbd>**s**</kbd> = *size* - prikaži velikost datotek
- <kbd>**Super+w**</kbd> - odpri trenutno mesto v terminalu
- <kbd>$</kbd> -  odpre ukazno vrstico, kjer lahko uporabljaš ukaze terminala
  (le tako lahko npr. brišeš) - **ta bližnjica ni privzeto nastavljena**
- `/iskalni_niz` - išči
    - <kbd>n</kbd> / <kbd>Shift+n</kbd> - premikaj se naprej/nazaj po zadetkih
      iskanja

### Pandoc

- `pandoc ime_vhodne_datoteke ime_izhodne_datoteke` – pretvori datoteko
    - `-f oblika` – opredelitev oblike vhodne datoteke (npr. `-f markdown`)
    - `-t oblika` – opredelitev oblike izhodne datoteke (npr. `-t html`, `-t
      beamer`)
    - `-o ime_izhodne_datoteke` – ugane obliko datotek po končnici
    - `-s` = *standalone* – pretvori v samostojno datoteko s potrebno „glavo“ in
      „nogo“ (npr. `<html>` in `</html>` pri datotekah HTML)
    - `-c pandoc.css`
    - `-A seznam_imen_datotek_ločen_s_presledki`
    - `--metadata title="Moj naslov"` – doda naslov v metapodatke
    - `--toc` – ustvari kazalo strani
    - `--template=moja-predloga.html` – pretvori datoteko v HTMl ob uporabi
      predloge HTML

### YT-DLP

Posodobitev: `yt-dlp -U`

Prenos posnetkov z YouTuba pa tudi številnih drugih spletnih mest

- `yt-dlp {možnosti} {--} URL-ji` - prenese posnetek na naslovu URL
    - `-x` - izvozi samo zvok
    - `-o pot/do/datoteke` - nastavi izhodno pot/ime datotek(e)
        - `%(playlist_index)s` - zaporedna številka posnetka v seznamu
          predvajanja
        - `%(playlist_title)s` - naslov seznama predvajanja
        - `%(title)s` - naslov posnetka
        - `%(ext)s` - končnica datoteke
    - `--restrict-filenames` – odstrani posebne znake in presledke v imenih
      datotek
    - `-f bestaudio` - izbere najboljši zvok (posebej če npr. itak prenašaš le
      zvok)
    - `-f bestvideo` - izbere najboljšo sliko (posebej če npr. itak prenašaš le
      sliko)
    - `-f bestvideo+bestaudio` - izbere ločeno najboljšo sliko in najboljši
      zvok, ter ju združi
    - `-f best` - izbere najboljšo datoteko
    - `--audio-format vrsta-datoteke` - pretvori v izbrano vrsto zvočne datoteke
      (npr. `--audio-format mp3` pretvori v `mp3`, lahko pa je tudi `wav`,
      `flac`, `opus`)
    - `--audio-quality 0` - izbere najboljšo možno kakovost zvoka
    - `--embed-metadata` -  doda metapodatke (naslov, avtor, datum, ...) v
      datoteko
    - `--ignore-errors` = `-i` - nadaljuje tudi ob napakah
    - `--progress` -  prikaz napredka prenosa (to počne tudi že privzeto, zato
      te možnosti ni potrebno izcrecno navajati)
    - `--cookies-from-browser BRSKALNIK[:profil]` –  pridobi piškotke (prej jih
      moraš prenesti) za strani, kjer je potrebna prijava, ali prihaja do s tem
      povezanih napak (npr. `--cookies-from-browser firefox`)
    - `--no-overwrites` – ne prepiši že obstoječih datotek
    - `--download-sections "*01:57:00-03:05:06"` - prenesi le odsek(e) (lahko pa
      obrežeš šele po prenosu - za to glej *ffmpeg*)
        - `--postprocessor-args "-ss 01:57:00 -t 03:05:06"` - obreži šele po
          prenosu z `ffmpeg`
        - `--force-keyframes-at-cuts "*01:57:00-03:05:06"` - zagotovi bolj
          natančno rezanje med sličicami (deluje le z nekaterimi oblikami
          datotek)

Primer za prenos zvočne datoteke:

    yt-dlp \
        -x \
        --restrict-filenames \
        -f bestaudio \
        --audio-format mp3 \
        --audio-quality 0 \
        --embed-metadata \
        --progress \
        --no-overwrites \
        "https://preostanek_url"

### NCMPCPP

- <kbd>1</kbd> -  na sezname predvajanja (*Playlist*)
- <kbd>2</kbd> -  na seznam vseh skladb (*Browse*)
- <kbd>3</kbd> -  na iskalnik (*Search engine*)
- <kbd>4</kbd> -  na knjižnico (*Media library*)
- <kbd>5</kbd> -  na urejevalnik seznamov predvajanja (*Playlist editor*)
- <kbd>6</kbd> -  na urejevalnik oznak skladb (*Tag editor*)
- <kbd>7</kbd> -  na izhodne programe za zvok (*Outputs*)
- <kbd>8</kbd> -  na prikazovalnik zvoka (*Music visualizer*)
- <kbd>=</kbd> -  na uro (*Clock*)
- <kbd>e</kbd> = *edit* -  odpri preprost urejevalnik oznak skladbe (*tiny tag
  editor*)
- <kbd>l</kbd> = *lyrics* -  naloži besedilo pesmi
- <kbd>></kbd> / <kbd><</kbd> -  pojdi na naslednjo/prejšnjo skladbo na seznamu
- <kbd>f</kbd / <kbd>b</kbd> = *forward*/*backward* -  išči naprej/nazaj v pesmi
- <kbd>r</kbd> = *repeat mode* -  preklopi na način ponavljanja
- <kbd>z</kbd> -  preklopi na naključni način
- <kbd>y</kbd> -  preklopi na način ene skladbe (po eni sladbi prekine
  predvajanje)
- <kbd>u</kbd> = *update* -  posodobi knjižnico
- <kbd>i</kbd> -  pokaži podatke o skladbi
- <kbd>:</kbd> -  odpri ukazno vrstico

### Zathura

- <kbd>J</kbd> – dol
- <kbd>K</kbd> – gor
- <kbd>Shift+J</kbd> – celo stran dol
- <kbd>Shift+K</kbd> – celo stran gor
- <kbd>Ctrl+D</kbd> – pol strani dol
- <kbd>Ctrl+U</kbd> – pol strani gor
- <kbd>[številka] Shift+G</kbd> – na določeno stran
- <kbd>Ctrl+N</kbd> – izklopi/vklopi spodnjo pasico
- <kbd>Ctrl+R</kbd> – preklopi barvni način
- <kbd>Shift+D</kbd> – pogled dveh strani
- <kbd>F11</kbd> – celozaslonski pogled
- <kbd>F5</kbd> – celozaslonski pogled za predstavitve (tudi brez spodnje
  pasice)
- <kbd>M</kbd> – označi odsek/stran
- <kbd>R</kbd> – sukaj
- <kbd>F</kbd> – pokaži povezave za izbiro
    - <kbd>[številka]</kbd> – odpiranje izbrane povezave
- <kbd>:</kbd> – v ukazni način
    - <kbd>:print</kbd> – natisni

### SXIV

- `sxiv ime_datoteke_ali_mape` – odpre sliko ali celotno mapo s slikami v SXIV

Bližnjice:

- <kbd>Enter<kbd> – preklopi med načinom pogleda vseh slik v trenutni mapi ali v
  način posamezne slike
- <kbd>n</kbd> = *next* – na naslednjo sliko
- <kbd>p</kbd> = *previous* – na prejšnjo sliko
- <kbd>r</kbd> = *rotate* – sukaj
- <kbd>R<7kbd> = *rotate* – sukaj
- <kbd>Ctrl+x</kbd> <kbd>Ctrl+l</kbd> – izbriše sliko

### SC-IM

- <kbd>|</kbd> – vstavi niz
- <kbd>=</kbd> – vstavi številsko vrednost
- <kbd>E</kbd> – uredi številko v trenutni celici
- <kbd>Shift+E</kbd> – uredi niz v trenutni celici

### Exiftool

- `exiftool -overwrite_original -Title="Novi naslov" ime_datoteke.pdf`
- `exiftool -overwrite_original -Author="Novi avtor" ime_datoteke.pdf`

### JOSM
(Java OpenStreetMap editor)

Urejevalnik zemljevida [Open Street Map](https://www.openstreetmap.org/) (OSM)

Uporabni vtičniki:

- [Account Manager](https://github.com/daishu0000/josm-account-manager/) – za
  preprosto prehajanje med različnimi računi (npr. za uvoz, za
  OpenHistoricalMap)
- [Reverter](https://wiki.openstreetmap.org/wiki/JOSM/Plugins/Reverter) –
  razveljavljanje sklopov sprememb
- [Review](https://github.com/DavidKarlas/JosmReviewPlugin) – pregled sprememb v
  trenutni seji (posebej uporabno pri uvozih)
- [TODO list](https://wiki.openstreetmap.org/wiki/JOSM/Plugins/TODO_list)
- [Undelete](https://wiki.openstreetmap.org/wiki/JOSM/Plugins/Undelete)
- [Urban Eye 3D](https://github.com/Zkir/UrbanEye3D) – trorazsežnostni pogled
  zgradb
- utilsplugin2

#### JOHM
(JOSM za *Open Historical Map*)

JOSM lahko uporabljaš tudi za urejanje [Open Historical
Map](https://www.openhistoricalmap.org/) (OHM), za to pa moraš spremeniti
nastavitve tako, da program uporablja ustrezen strežnik za prenos podatkov in
nalaganje sprememb.

Če JOSMa ne nameravaš uporabljati zgolj za urejanje OHM, je priporočeno
ustvariti ločeno datoteko z nastavitvami, da ti ni treba nastavitev spreminjati
vsakič, ko urejaš drug zemljevid (OSM/OHM). V nasprotnem primeru preskoči ta
korak.

- Nastavitvena datoteka se običajno nahaja na naslovu
  `~/.config/JOSM/preferences.xml`. Ustvari dvojnik teh nastavitev (npr.
  `~/.config/JOHM/preferences.xml`).
- Zaženi JOSM tako, da uporablja ta dvojnik nastavitev:
  `JAVA_OPTS="-Djosm.pref=$HOME/.config/JOHM" josm` (ob zagonu programu poveš,
  katere nastavitve naj uporabi).

Urejanje nastavitev za uporabo OHM (te nastavitve se bodo shranile v
nastavitveno datoteko, s katero s program odprl):

- V *Nastavitvah/Preferences* odkljukaj *"Use the default OSM server URL"* in
  pod *OSM Server URL* vnesi <https://www.openhistoricalmap.org/api>. Pritisni
  *Validate*. Tako nastaviš ustrezen strežnik.
- Prijavi se s svojim računom za OHM (pred tem se odstrani svoj račun za OSM, če
  si se pred tem prijavil z njim).
- Poljubno nastavi še *Overpass server* na
  <https://overpass-api.openhistoricalmap.org/api/>.
- Poljubno nastavi vzdevek za zagon JOHMa v terminalu: na konec datoteke
  `~/.bashrc`dodaj: `alias johm='JAVA_OPTS="-Djosm.pref=$HOME/.config/JOHM"
  josm'` (shrani in posodobi rabo te datoteke z `source ~/.bashrc`). Zdaj lahko
  program odpreš z ukazom `johm`.
    - Lahko še ustvariš skripto `~/.local/bin/johm` s sledečo vsebino:
        ```bash
        #!/bin/bash
        JAVA_OPTS="-Djosm.pref=$HOME/.config/JOHM" josm "$@"
        ```

Uporabni vtičniki za "JOHM":

- [ohm-date-filter](https://github.com/OpenHistoricalMap/ohm-date-filter/):
  zasenči elemente, ki niso znotraj izbranega obdobja
- [PicLayer](https://github.com/JOSM/PicLayer): prikaz slike zemljevida in nje
  umeščanje v prostor ([na
  *Wiki*ju](https://wiki.openstreetmap.org/wiki/JOSM/Plugins/PicLayer))

### Wireguard

- `sudo wg-quick up ime_okolja` oz. `sudo wg-quick down ime_okolja`

### MSGFMT

Za prevajanje programov

- `msgfmt --check --statistics -o /dev/null messages.po` – izpiše napake v
  datoteki PO prevoda in statistiko prevoda

---

## Zunanje povezave in viri

- [Luke Smith: The Voidrice](https://github.com/lukesmithxyz/voidrice) (GitHub)
- [Hetzner Community - Tutorials - Setting up an SSH
  key](https://community.hetzner.com/tutorials/howto-ssh-key) – ustvarjanje
  varnostnih ključev SSH
- [VIM Cheat Sheet](https://vim.rtorr.com/) – bližnjice v VIM-u
- [Codeberg Docs - Your First
  Repository](https://docs.codeberg.org/getting-started/first-repository/) – Git
  pri Codebergu, med drugim
- [Wiki OpenStreetMap –
  OpenHistoricalMap/JOSM](https://wiki.openstreetmap.org/wiki/OpenHistoricalMap/JOSM)
- [YT – Mashed – COMPLETE Beginners guide to Suckless (Dwm, Dmenu,
  ST)](https://www.youtube.com/watch?v=6MaTMuFVGck)
- [Debian – Subkeys](https://wiki.debian.org/action/show/Subkeys) – podključi
  GPG v OpenPGP
- [Red Hat – How to manage Linux passwords with the pass command](https://www.redhat.com/en/blog/management-password-store) –
  upravljanje z gesli s programom Pass

Drugo, povezano z Linuxom:

- [Software Galaxies](https://anvaka.github.io/pm/#/?_k=hl5p8n) – zemljevid
  odvisnosti med posameznimi paketi glede na upravitelja paketov
