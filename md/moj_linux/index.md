---
title: Vodič skozi namestitev Linuxa
date: 2026-12-08
description: Namestitev Linux Debiana, kot ga uporabljam jaz sam
keywords: Linux, namestitev operacijskega sistema
author: Janez Pavel Žebovec
---

# Moj Linux

To je vodič skozi namestitev okolij Linux Debian, kakršne imam jaz (svojega
strežnika trenutno sicer nimam, sem ga pa že vzpostavil po navedenih korakih v
preteklosti – spet bo zaživel enkrat v prihodnosti v nadgrajeni različici).

Glej tudi [Priročnik za Linux](/knjiznica/linux), ki podrobneje razloži samo
uporabo tega okolja, ne toliko vzpostavitev. Tudi tu je razloženih nekaj
osnovnih načinov uporabe, ki pa se praviloma nanašajo na tisto, kar je pogosto
potrebno vedeti za uspešno vzpostavitev.

## Vodič skozi namestitev uporabniškega okolja

Nekatere moje stare nastavitvene in druge datoteke Linuxa se še nahajajo na
[Codebergu: My Linux Configs](https://codeberg.org/JanezPavelZebovec/My_Linux_configs).
Sicer pa je tu seznam najnovejših datotek, ki so na tem spletišču:

- etc/systemd/system/
    - [log-halt.service](/moj_linux/etc/systemd/system/log-halt.service)
    - [log-poweroff.service](/moj_linux/etc/systemd/system/log-poweroff.service)
    - [log-reboot.service](/moj_linux/etc/systemd/system/log-reboot.service)
    - [log-startup.service](/moj_linux/etc/systemd/system/log-startup.service)
- home/janezpavel/
    - .config/
        - [aerc/aerc.conf](moj_linux/home/janezpavel/.config/aerc/aerc.conf)
        - [lf/lfrc](moj_linux/home/janezpavel/.config/lf/lfrc)
        - matplotlib/stylelib/
            - [a4leze.mplstyle](moj_linux/home/janezpavel/.config/matlpotlib/stylelib/a4leze.mpstyle)
            - [a4pokonci.mplstyle](moj_linux/home/janezpavel/.config/matlpotlib/stylelib/a4pokonci.mpstyle)
            - [fpr.mplstyle](moj_linux/home/janezpavel/.config/matlpotlib/stylelib/fpr.mpstyle)
            - [latex.mplstyle](moj_linux/home/janezpavel/.config/matlpotlib/stylelib/latex.mpstyle)
            - [rof.mplstyle](moj_linux/home/janezpavel/.config/matlpotlib/stylelib/rof.mpstyle)
        - [mpd/mpd.conf](moj_linux/home/janezpavel/.config/mpd/mpd.conf)
        - ncmpcpp/
            - [bindings](moj_linux/home/janezpavel/.config/ncmpcpp/bindings)
            - [config](moj_linux/home/janezpavel/.config/ncmpcpp/config)
        - [sxhkd/sxhkdrc](moj_linux/home/janezpavel/.config/sxhkd/sxhkdrc)
        - [vim/vimrc](moj_linux/home/janezpavel/.config/vim/vimrc)
        - [mimeapps.list](moj_linux/home/janezpavel/.config/mimeapps.list)
    - .local/bin/
        - [johm](/moj_linux/home/janezpavel/.local/bin/johm)
        - [modrozob](/moj_linux/home/janezpavel/.local/bin/modrozob) –
          upravljanje z Bluetoothom (DMenu)
        - [namesti-usb](/moj_linux/home/janezpavel/.local/bin/namesti-usb) –
          nameščanje ključka (DMenu)
        - [posnetki](/moj_linux/home/janezpavel/.local/bin/posnetki) –
          ustvarjanje posnetkov zaslona (DMenu)
        - [raba](/moj_linux/home/janezpavel/.local/bin/raba) – ročno beleženje
          uporabe računalnika
        - [raba-izbira](/moj_linux/home/janezpavel/.local/bin/raba-izbira) –
          izbira rabe računalnika za beleženje z **raba** (DMenu)
        - [raba-statistika](/moj_linux/home/janezpavel/.local/bin/raba-statistika) –
          ustvarjanje statistike uporabe računalnik
        - [status-bar](/moj_linux/home/janezpavel/.local/bin/status-bar)
        - [ugasni](/moj_linux/home/janezpavel/.local/bin/ugasni) – ugašanje,
          pošiljanje v spanje, ponovno zaganje računalnika (DMenu)
    - viri/
        - [dwm/config.h](/moj_linux/home/janezpavel/viri/dwm/config.h)
        - slock/
            - [config.h](/moj_linux/home/janezpavel/viri/slock/config.h)
            - [slock.c](/moj_linux/home/janezpavel/viri/slock/slock.c)
        - slstatus/
            - [config.h](/moj_linux/home/janezpavel/viri/slstatus/config.h)
            - [Makefile](/moj_linux/home/janezpavel/viri/slstatus/Makefile)
            - [components/raba.c](/moj_linux/home/janezpavel/viri/slstatus/raba.c)
        - [st/config.h](/moj_linux/home/janezpavel/viri/st/config.h)
        - surf/
            - [config.h](/moj_linux/home/janezpavel/viri/surf/config.h)
            - [surf.c](/moj_linux/home/janezpavel/viri/surf/surf.c)
    - [.bashrc](/moj_linux/home/janezpavel/.bashrc)
    - [.profile](/moj_linux/home/janezpavel/.profile)
    - [.xinitrc](/moj_linux/home/janezpavel/.xinitrc)

Tukaj so navedeni koraki, po katerih prideš do skoraj enakega okolja kot je moje:

## Ustvarjanje zagonskega ključka in dostop do zagonskega *menija*

- [Debian.org](https://www.debian.org/)
    > [Other downloads](https://www.debian.org/distrib/)
    > [small installation image](https://www.debian.org/distrib/netinst)
    > prenesi **amd64**. S tem si prenesil datoteko ** \*.iso**
- Ustvari zagonski ključek (ang. *bootable flash USB*) s to datoteko. V ta namen
  na Windowsu uporabi npr. [Rufus](https://rufus.ie/sl/) ali
  [Balena Etcher](https://etcher.balena.io/).
- V programu izberi datoteko \*.iso in napravo (najpogosteje je to ključek USB),
  ki jo boš uporabil za nameščanje. Pri tem bo izbrisano vse, kar je bilo prej
  na tej napravi (npr. USB)
- Zaženi računalnik in pritiskaj **F12** ali **F9** (odvisno od računalnika,
  lahko je tudi kaj tretjega, pogosto pa piše, kaj naj bi pritiskal)
- Odpre se zagonski *meni*, kjer izbereš svojo zagonsko napravo (ključek USB)

## Namestitev *operacijskega sistema*

Izberi **Graphical install** ali **Install**

- Jezik nastavi na angleščino (čeprav je na voljo tudi v slovenščini), ker je
  tako mnogo lažje razhroščevati morebitne napake
- Državo lahko izbereš svojo (*Slovenia*, predvidevam)
- Tipkovnico izbereš tako kot jo imaš (*Slovenian*, predvidevam)
- Izberi *hostname*, kar je ime tvoje naprave (kot bo vidno v omrežju in tebi)
- Ime domene (*Domain name*) pusti prazno (razen če vzpostavljaš strežnik – pa
  tudi v tem primeru se da to nasataviti kasneje)
- Geslo skrbnika (*Root password*) pusti prazno, če hočeš biti edini uporabnik
  in s pravicami skrbnika (*root*a)
- Izberi svoje uporabniško ime (*Full name for the new user*)
- Izberi geslo (tega novoustvarjenega uporabnika, ki bo imel skrbniške pravice,
  če nisi predhodno izbral gesla skrbnika)
- *Partitioning method* izberi *Guided – use entire disk*, če hočeš imeti na
  napravi le Linux (ostale podatke na disku bo izbrisalo!)
- Pazljivo izberi pravi disk, na katerega boš namestil Linux (da ne izbereš
  recimo zagonskega ključka, ker bo potem Linux namestilo na ključek)
- Izberi ločena *particija* za ** \home** (to pomeni, da ločiš svoje datoteke –
  hranjene v \home – od datotek operacijskega sistema, ki jih praviloma ne
  urejaš neposredno)
- Potrdi
- Zdaj bo namestilo *operacijski sistem*, ter preneslo in maestilo vse potrebne
  *pakete/programe*
- Zavrni *Scan extra installation media*, če nočeš namestiti Linuxa na dodatno
  napravo
- Izberi svojo državo za *archive mirror*
- Izbereš lahko privzet strežnik (*archive mirror*) *deb.debian.org* za prejem
  posodobitev, razen če veš, kjer ti je najbljižje, oz. je zate najhitrejši
- *HTTP proxy* pusti prazno
- Prikaže se seznam razpoložljivih uporabniških vmesnikov (GNOME, Xfce, GNOME
  Flashback, KDE Plasma, Cinnamon, MATE, LXDE, LXQt) oz. spletni/SSH strežnik.
  Odizberi privzeto izbran uporabniški vmesnik GNOME in *Debian desktop
  environment*, ker bomo v nadaljevanju namestili DWM (če pa tega nočeš, se naše
  poti tu razidejo in je nadaljevanje Vodiča skoraj brezpredmetno) in pusti
  izbrano *standard system utilities*
- Če si izbral katerega izmed uporabniških vmesnikov, se bo zdaj prenesel
- *Install the GRUB boot loader* potrdi (to je zagonski *meni*)
- Izberi napravo, kamor želiš namestiti GRUB (to je skoraj zagotovo disk
  naprave, na katero trenutno nameščaš Linux) – običajno **/dev/sda** ali
  **/dev/vda**
- Namestitev Linuxa je končana, nadaljuj na ponovni zagon

Zagon novega *operacijskega sistema*:

- Ob ponovnem zagonu v zagonskem *meniju* izberi **Debian GNU/Linux**
- Zdaj si v Linuxu brez uporabniškega vmesnika (ker ga moramo še namestiti,
  poleg še nekaterih drugih zadev)
- Prijavi se, kot zahtevano, z uporabniškim imenom in geslom, ki si ju
  nastavil

## Urejanje *operacijskega sistema*

- `sudo apt update` – posodobi seznam nameščenih *paketov programov*
- `sudo apt install` ... – namesti orodje ...
    - `xorg` – namesti strežnik X
    - `xinit` – *program*, ki se izvede ob zagonu; lahko tudi nastavimo, kaj vse
      naj se še zažene ob zagonu *sistema*
    - `git` – [Git](https://git-scm.com/), orodje za upravljanje z izvorno
      *kodo* (tako tudi prenos datotek s spletišč kot SO GitHub, GitLab in
      Codeberg)
    - `curl` – [Curl](https://curl.se/), orodje za en izmed načinov prenosa
      datotek s spleta
    - `make` – program za "izgradnjo", prevajanje orodij iz "nastavitvenih
      datotek" v *binarne* za uporabo
    - `build-essential` – namesti potrebne pakete za izgradnjo z ukazom `make`
    - `network-manager` – orodje za upravljanje z omrežjem

Povezovanje z brezžičnim omrežjem:

- `sudo systemctl start NetworkManager` – zažene NetworkManager
- `sudo systemctl enable NetworkManager`
- `nmcli device wifi` – izpiše razpoložljiva brezžična omrežja (*WiFi*)
- `nmcli device wifi connect ime_omrežja password geslo_omrežja` – poveže se z
  omrežjem za kar je potrebno poznati ime omrežja in geslo, če je zaščiteno z
  geslom

### Nameščanje Sucklessovih orodij iz vira

Prenašanje orodij:

- `mkdir viri` – ustvari *mapo*, v katero bomo shranili programe, prenešene iz vira
- `cd viri` – premakni se v to *mapo*
- `git clone` ... – prenese zadevo (*repozitorij*) s spleta
    - `https://git.suckless.org/dwm` – 
        [Dynamic Windows Manager (DWM)](https://dwm.suckless.org/), upravitelj oken
    - `https://git.suckless.org/dmenu` – 
        [Dynamic Menu (DMenu)](https://tools.suckless.org/dmenu/),
        orodna (*statusna*) vrstica
    - `https://git.suckless.org/st` –
        [Simple terminal (ST)](https://st.suckless.org/),
        *terminal*
    - `https://git.suckless.org/slock` –
        [Simple X display locker (SLock)](https://tools.suckless.org/slock/),
        zaklenjen zaslon
    - `https://git.suckless.org/slstatus` –
        [SLStatus](https://tools.suckless.org/slstatus/), prikazovalnik stanja
        v orodni vrstici, kot je ura, *baterija*, omrežna povezava, ...
        (če ne ustvariš kar svojega)
    - `https://git.suckless.org/surf` – [Surf](https://surf.suckless.org/),
        spletni brskalnik

Nameščanje orodij:

- `sudo apt install` ... – namesti odvisnosti za DWM (morda te potrebujeta tudi
  ST in Dmenu, ker zanju ne potrebujemo dodatnih odvisnostih) ...
    - `libx11-dev` – za osnovno sporazumevanje s strežnikom X
    - `libxft-dev` – za prikaz pisav
    - `libxinerama-dev` – za podporo več zaslonov Morda je dobro imeti še (tega
      sam še nisem potreboval):
    - `libxrandr-dev` – za dinamično spreminjanje ločljivosti in usmeritve zaslona
    - `libxcb-res-dev` – omogoča dostop do določenih *sistemskih* podatkov za
      npr. *statusno* vrstico
- `sudo apt install libxrandr-dev` –  dodatna odvisnost za Slock
- `cd ~/viri/ime_programa/` – pojdi v mapo prenešenega orodja
- prilagodi nastavitveno datoteko **config.h** svojim željam (to lahko storiš
  tudi kasneje in ponoviš sledeči korak)
- `sudo make clean install` – pretvori orodje v uporabni *binarni* zapis in
  namesti orodje

### Zagon *sistema*

- `echo "exec dwm" > ~/.xinitrc` – v nastavitveno datoteko
  [**~/.xinitrc/**](/moj_linux/home/janezpavel/.xinitrc) zagonskega *programa*
  doda vrstico, ki zažene DWM ob zagonu strežnika X
- `startx` – zažene strežnik X (torej tudi DWM, a le, če si pred tem ustrezno
  uredil **~/.xinitrc**
- terminal ST lahko zdaj odpreš z bližnjico **Shift+Alt+Enter**

### Tipkovnica

Zdi se mi, da če si izbral pravo tipkovnico med postopkom nameščanja
*operacijskega sistema*, bi moral imeti nastavljeno že pravo tipkovnico (vsaj
jaz ob zadnji namestitvi z njo nisem imel težav?), sicer pa je postopek tak
(morda je treba namestiti še kakšen *program*):

- `sudo dpkg-reconfigure keyboard-configuration` – zaženi programček za
  nastavitev tipkovnice
    - izberi *model* svoje tipkovnice
    - izberi slovensko tipkovnico "*Slovenian*"
    - izberi *Default* (privzeto) tipko za **AltGr**
    - za *Compose key* pa *Right Alt (AltGr)* (ali pa nič, če ne rabiš)
- `sudo systemctl restart keyboard-setup.service` – znova zaženeš *sistem* za
  uporabo tipkovnice
- nastavi slovensko tipkovnico v terminalu s `setxkbmap si`in to dodaj v
  **~./xinitrc**, da se ob zagonu vedno nastavi prava tipkovnica

### Čas

- `timedatectl` – izpiše podatke o nastavljenem časovnem pasu, oz. trenutnem času
- `sudo timedatectl set-timezone Europe/Ljubljana` – nastavi časovni pas na Slovenijo
- trenutni čas lahko bolj strnjeno preveriš tudi z `date`

### Zunanji pogoni

#### USB
- `sudo apt install udisks2` – namesti udisksctl za upravljanje z USB-ji
- `udisksctl mount -b /dev/sda1` – priključi napravo (najpogostje je ime naprave
  *sda1*, kot v tem primeru, oz. *sda2* itd. če je naprav več, oz. *sdb1*)
- `udisksctl unmount -b /dev/sda1` – varno izvrže napravo

Za nekoliko bolj priročno uporabo zunanjih pogonov:

- `mkdir -p ~/usb` – ustvari *mapo* usb v domači mapi
- `ln -s /media/janezpavel ~/usb` – ustvari simbolno povezavo med *mapo*, kamor
  zgornji ukaz priklaplja naprave in novo ustvarjeno *mapo* v domači *mapi*

#### Dlančnik

**Android File Transfer**

- `sudo apt install android-file-transfer` – namesti android-file-transfer za
  prenos datotek med Androidom in Linuxom
- na dlančniku dovoli prenos podatkov
- `aft-mtp-mount ~/mapa_za_priklop` – poveži dlančnik na
  izbrano mapo na Linuxu

Če ne deluje, najprej poskusi obidi razdelilec USB (ang. *USB hub*), če ga
uporabljaš; sicer poskusi sledeče:

- `echo -1 | sudo tee /sys/module/usbcore/parameters/autosuspend` – prepreči, da
  bi jedro Linuxa napravam USB po nekaj sekundah mirovanja zmanjšalo porabo
  (*autosuspend*; to je privzeto delovanje); nekateri dlančniki se iz tega
  stanja tudi ne prebudijo pravilno in ne odgovarjajo več na zahtevke?
- če to težavo odpravi, spremembo uveljavi za stalno – v datoteki
  **etc/default/grub** zamenjaj vrstico `GRUB_CMDLINE_LINUX_DEFAULT="quiet"` z
  vrstico `GRUB_CMDLINE_LINUX_DEFAULT="quiet splash usbcore.autosuspend=-1"`
- `sudo update-grub` – to bo zagotovilo delovanje tudi po naslednjem zagonu
  *sistema* (za trenutno sejo zadostuje prvi ukaz)

**JMTPFS**

- `sudo apt install jmtpfs` – namesti jmtpfs
- `jmtpfs ~/mapa_za_priklop` – poveže dlančnik na izbrano mapo
- `fusermount -u ~/mapa_za_priklop` – (varno) prekine povezavo z dlančnikom

### Zvok

- `sudo apt install` ...
    - `alsa-utils`
    - `pulseaudio`
    - `pulseaudio-utils` – (je tale sploh res potreben?)
    - `pulsemixer` – orodje za uravnavanje glasnosti, izbiranje izhodov)
- `pulseaudio --start`

Lahko ne uporablja želenih zvočnih *kartic* (izhodov; značilno se to zgodi, ko
na HDMI priključimo dodaten zaslon z lastnimi zvočniki). To rešimo takole:

- `pactl list short sinks` – izpiše seznam izhodov
- `pactl set-default-sink ime_s_seznama.analog-stereo` – nastavi zvočno kartico
  vgrajenih zvočnikov, oz. ne zvočnikov priključenega zaslona (je to vedno
  *.analog-stero*?). Tako potem delujejo tudi slušalke (ker delujejo na zvočni
  *kartici* računalnika, ne povezanega zaslona).

### Odstranitev nadležnega piskanja

Za piskanje je odgovoren *modul* **pcspkr**.

- `sudo rmmod pcspkr` – onemogoči ga začasno (do ponovnega zagona *sistema*)
- `echo "blacklist pcspkr" | sudo tee /etc/modprobe.d/nobeep.conf` – onemogoči
  piskanje za vedno (tudi po ponovnem zagonu *sistema*)- to še ne onemogoči
  piskanja v trenutni seji (za to uporabi zgornji ukaz), ampak šele ob ponovnem
  zagonu
    - enakovredno: v datoteko
      [**/etc/modprobe.d/nobeep.conf**](/moj_linux/etc/modprobe.d/nobeep.conf)
      dodaj `blacklist pcspkr`
- `lsmod | grep pcspkr` – preveri, če je *modul* trenutno dejaven/omogočen

### Sistemski temni način

Da lahko v programih nastavimo *sistemsko* privzeto temo (v našem primeru
temno), jim moramo to nekako povedati. To storimo s sledečima datotekama:

- `mkdir -p ~/.config/gtk-3.0`
- `mkdir -p ~/.config/gtk-4.0`
- `printf "[Settings]\ngtk-application-prefer-dark-theme=1\n" > ~/.config/gtk-3.0/settings.ini`
- `printf "[Settings]\ngtk-application-prefer-dark-theme=1\n" > ~/.config/gtk-4.0/settings.ini`

### Lastne bližnjice

- `sudo apt install sxhkd` – namesti program za dodajanje lastnih
    *sistemskih* bližnjic
- `sxhkd &` – zažene SXHKD; najlepše je to dodati v
  [**~/.xinitrc/**](/moj_linux/home/janezpavel/.xinitrc) (nekam pred `exec dwn`,
    da se zažene že samodejno ob zagonu sistema)
- `mkdir -p ~/.config/sxhkd/` – ustvari *mapo* za nastavitvene datoteke SXHKD
- `touch ~/.config/sxhkd/sxhkdrc` – ustvari datoteko
    [**sxhkdrc**](/moj_linux/home/janezpavel/.config/sxhkd/sxhkdrc)
    za določanje lastnih bližnjic
- `pkill -usr1 -x sxhkd` – s tem po urejanju nastavitvene datoteke ponovno
    zaženeš SXHKD (ne da bi znova zagnal ves *sistem*), da spremembe stopijo v
    veljavo


### Posnetki zaslona

- `sudo apt install imagemagick xclip`– programa potrebna za slikanje zaslona

### Ploščica na dotik

- `sudo apt install xinput`
- `xinput --set-prop 'MSFT0001:00 06CB:CE2D Touchpad' 'libinput Tapping Enabled'
  1` – omogoči klikanje z dotikom (*tapom*)
- `xinput --set-prop 'MSFT0001:00 06CB:CE2D Touchpad' 'libinput Natural
  Scrolling Enabled' 1` – drsenje v pravo smer s ploščico (drs gor premakne
  stran dol)
- zgornja ukaza je smiselno dodati v ~/.xinitrc, da se to nastavi samodejno ob
  vsakem zagonu

### Orodja za vsakdanjo rabo

- `sudo apt install` ...
    - `vim` – [Vim](https://www.vim.org/), urejevalnik golega besedila ([na GitHubu](https://github.com/vim/vim))
    - `lf` – [LF](https://github.com/gokcehan/lf), raziskovalec shrambe ([na GitHubu](https://github.com/gokcehan/lf), izpeljanka [Rangerja](https://ranger.fm/))
    - `mpv` – [MPV](https://mpv.io/), predvajalnik posnetkov
    - `vlc` – [VLC](https://www.videolan.org/vlc/), predvajalnik posnetkov
    - `zathura` – [Zathura](https://pwmt.org/projects/zathura/), ogledovalnik PDF ([na GitHubu](https://github.com/pwmt/zathura))
    - `nsxiv` – [NSXIV](https://codeberg.org/nsxiv/nsxiv), ogledovalnik slik 
    - `simple-scan` – *skeniranje*
    - `inkscape` – [Inkscape](https://inkscape.org/), urejevalnik SVG
    - `gimp` – [GIMP](https://www.gimp.org/), urejevalnik slik
    - `sc-im` – [SC-IM](https://github.com/andmarti1424/sc-im), preprost urejevalnik preglednic
    - `libreoffice` – [LibreOffice](https://www.libreoffice.org/), nadomestek
      Microsoft Offica
        Ali da namestiš le nekatere: `sudo apt install libreoffice-writer libreoffice-calc libreoffice-impress`

#### Brskalnik Brave

Ker [Brava](https://brave.com/) ni v uradni knjižnici Debiana, je treba dodati povezavo do Bravevove knjižnice (glej tudi [*Installing Brave on Linux – Debian, Ubuntu, Mint*](https://brave.com/linux/#debian-ubuntu-mint)):

- `sudo curl -fsSLo /usr/share/keyrings/brave-browser-archive-keyring.gpg https://brave-browser-apt-release.s3.brave.com/brave-browser-archive-keyring.gpg`
- `sudo curl -fsSLo /etc/apt/sources.list.d/brave-browser-release.sources https://brave-browser-apt-release.s3.brave.com/brave-browser.sources`
- `sudo apt update`
- `sudo apt install brave-browser`

Morda deluje tudi tole (?)
 
- `curl -fsS https://dl.brave.com/install.sh | sh`

#### NCMPCPP

[NCMPCPP](https://github.com/ncmpcpp/ncmpcpp) je orodje za poslušanje glasbe (po *avtorjih*, *albumih*, seznamih predvajanja, ...).

- `sudo apt install ncmpcpp`
- `sudo apt install mpd`
- `mkdir -p ~/.config/mpd`
- `cp /etc/mpd.conf ~/.config/mpd/mpd.conf` – *kopiraj sistemsko* nastavitveno
  datoteko
- v [**~/.config/mpd/mpd.conf**](moj_linux/home/janezpavel/.config/mpd/mpd.conf):
    - *zakomentiraj* vrstico `user "mpd"`
    - *odkomentiraj* vrstico `auto_update "yes"`, ki poskrbi, da se podatkovna  zbirka glasbe
      samodejno posodobi ob spremembi v mapi glasbe
    - `mkdir -p ~/.config/mpd/playlists` – ustvari imenik za sezname predvajanja
    - `touch ~/.config/mpd/tag_cache`
    - spremeni vrstice
        ```
        music_directory "/var/lib/mpd/music"
        playlist_directory "/var/lib/mpd/playlists"
        db_file	"/var/lib/mpd/tag_cache"
        state_file "/var/lib/mpd/state"
        sticker_file "/var/lib/mpd/sticker.sql"
        ```
        v npr.
        ```
        music_directory "/home/janezpavel/glasba"
        playlist_directory "/home/janezpavel/.config/mpd/playlists"
        db_file	"/home/janezpavel/.config/mpd/tag_cache"
        state_file "/home/janezpavel/config/mpd/state"
        sticker_file "/home/janezpavel/.config/mpd/sticker.sql"
        ```
    - v razdelek *Audio Output* dodaj
        ```
        audio_output {
            type "pulse"
            name "PulseAudio"
        }
        ```
- preveri delovanje MPD-ja z `mpd --no-daemon ~/.config/mpd/mpd.conf`. Če ne
  izpiše nobene napake, deluje. Ustavi z <kbd>Ctrl+C</kbd>.
- `systemctl --user start mpd` – zaženi storitev MPD
- `systemctl --user status mpd` – preveri stanje MPD-ja – mora pisati
  *active (running)*
- preveri še `ss -ltnp | grep 6600`, da MPD posluša na *127.0.0.1:6600*
- `ncmpcpp` – zaženi NCMPCPP
- `systemctl --user enable mpd` – da se bo MPD samodejno zagnal ob prijavi

#### Eduroam

- prenesi nameščevalnik Eduroam za Linux za svoje učilišče
- `sudo apt install python3-dbus` – prenesi D-Bus, ki ga nameščevalnik Eduroam zahteva (oz. ga bo, če ga ne namestiš)
- `python3 eduroam-linux-blablabla.py` – poženi prenešeni nameščevalnik
- vnesi uporabniško ime in geslo – in namestitev je uspela: zdaj naj bi se lahko povezal na omrežje Eduroam brez vpisa kakršnegakoli gesla

### Programski jeziki

#### Python

`sudo apt install pyton3` – namesti osnovni *interpretator* [Pythona](https://www.python.org/)

Knjižnice:

- `sudo apt install` ...
    - `python3-pandas` – [Pandas](https://pandas.pydata.org/), obdelava seznamov/preglednic podatkov
    - `python3-matplotlib` – [Matplotlib](https://matplotlib.org/), risanje grafov
    - `python3-uncertainties` – [Uncertainties](https://uncertainties.readthedocs.io/), računanje z negotovostmi
    - `python3-scipy` – [SciPy](https://scipy.org/), znanstveno računanje
    - `python3-requests-oauthlib` – za dokazovanje istovetnosti (recimo za povezovanje z OSM ali OHM)
    - `python3-osmapi` – za povezovanje s strežnikom OpenStreetMap / OpenHistoricalMap
    - `python3-isbnlib` – [isbnlib](https://pypi.org/project/isbnlib/) omogoča
      pridobivanje podatkov o knjigah glede na ISBN, preverjanje veljavnosti
      ISBN-ja, ...
    - `python3-ijson` – [ijson](https://pypi.org/project/ijson/), za obdelavo večjih datotek JSON
    - `python3-mariadb-connector` – za povezovanje Pythona s
      podatkovno zbirko MariDB

Micromamba

- `"${SHELL}" <(curl -L micro.mamba.pm/install.sh)` – namesti Micromambo
- `source ~/.bashrc` – ponoven zagon *terminala*
- `micromamba self-update` – posodobitev Micromambe
- `micromamba create -n moje_okolje python=3.11 ime_knjižnice -c conda-forge` – namestitev knjižnice znotraj novega okolja, preko conda-forge
    - Primer: `micromamba create -n okolje_sql python=3.11 mysql-connector-python pandas -c conda-forge`
- `micromamba activate moje_okolje` oz. `micromamba deactivate`
- `micromamba env list` – izpiše obstoječa okolja v Micromambi
- `micromamba env remove -n moje_okolje` – odstrani okolje
- `micromamba clean --trash` – počisti ostanke datotek izbrisanih okolij

#### Latex

[Latex](https://www.latex-project.org/) je označevalni jezik za pripravo *dokumentov* (zlasti znanstvenih)

- `sudo apt install` ...
    - `texlive-latex-base` – osnovni Latex
    - `texlive-latex-extra` – razširitev osnovnega Latexa
    - `texlive-fonts-recommended` – paket priporočenih pisav
    - `texlive-lang-european` – evropski jezikovni paket
    - `texlive-science` – znanstveni paket
    - `cm-super` – nek paket pisav, med drugim lahko potem uporabljaš LaTex v grafih Matplotlib
    - `dvipng`

### Dodatna orodja

- `sudo apt install` ...
    - `pandoc` – [Pandoc](https://pandoc.org/), pretvornik *dokumentov*
    - `abook` – [ABook](https://abook.sourceforge.io/), imenik/urejevalnik stikov
    - `calcurse` – [CalCurse](https://calcurse.org/) ([na GitHubu](https://github.com/lfos/calcurse)), *koledar*
    - `lftp` – [LFTP](https://lftp.yar.ru/), prenos datotek med napravami z različnimi *protokoli* (FTP, FTPS, SFTP, HTTP, HTTPS, BitTorrent, FISH)
    - `sshpass`
    - `htop` – [HTOP](https://htop.dev/), *statistika procesov sistema*
    - `fastfetch` – [FastFetch](https://github.com/fastfetch-cli/fastfetch), podatki o *sistemu* v *terminalu*
    - `solvespace` – [Solvespace](https://solvespace.com/), urejevalnik 3R (*3D*; [na GitHubu](https://github.com/solvespace/solvespace))
    - `fontforge` – [GontForge](https://fontforge.org/), urejevalnik pisav [na GitHubu](https://github.com/fontforge/fontforge)
    - `josm` – [JOSM](https://josm.openstreetmap.de/), urejevalnik OpenStreetMap
    - `gramps` – [Gramps](https://gramps-project.org/), rodoslovno orodje

#### JOSM

- v [~/.xinitrc](/moj_linux/home/janezpavel/.xinitrc) dodaj
  `export _JAVA_AWT_WM_NONREPARENTING=1`, da Java ve, kake vrste je upravljalec
  oken, da se preprečijo napake, povezane z okni (belo okno ob zagonu JOSM-a)

Če ti med urejanjem zemljevida zmanjkuje spomina, program zaženo z
`JAVA_OPTS="-Xmx2G" josm` (tu je dodeljen spomin 2G = 2 Gb, lahko pa je tudi
npr 256M). Kot trajno rešitev lahko npr. v **~/.bashrc** dodaš vzdevek
`alias josm='JAVA_OPTS="-Xmx2G" josm'`, ali pa z 
`java -Xmx2G -jar /usr/share/josm/josm.jar` urediš **/etc/default/josm**?

#### Merkaartor

[Merkaartor](https://merkaartor.be/) je orodje za urejanje [OpenStreetMap](https://www.openstreetmap.org/), ki pa ne deluje najbolje.

- `sudo apt install merkaartor`

#### QGIS

(Glej tudi [QGIS – Installation Guide](https://qgis.org/resources/installation-guide/#debian-ubuntu)

- `sudo apt install gnupg wget`
- `sudo mkdir -p /etc/apt/keyrings` – ustvari mapo **keyrings**, če še ne obstaja (skoraj zagotovo že obstaja)
- `sudo wget -O /etc/apt/keyrings/qgis-archive-keyring.gpg https://download.qgis.org/downloads/qgis-archive-keyring.gpg` – ključ GPG
- `sudo vim /etc/apt/sources.list.d/qgis.sources` – odpri datoteko **qgis.sources** v urejevalniku in dodaj sledečo vsebino (ime ditribucije *Suites* lahko preveriš tudi z ukazom `lsb_release -cs`):

    Types: deb deb-src
    URIs: https://qgis.org/debian
    Suites: trixie
    Architectures: amd64
    Components: main
    Signed-By: /etc/apt/keyrings/qgis-archive-keyring.gpg

- `sudo apt update`
- `sudo apt install qgis qgis-plugin-grass` – namesti QGIS
- po potrebi še `sudo apt install qgis-server`, kar namesti QGIS-ov strežnik (jaz tega še nisem nameščal)

#### Musescore

[Musescore](https://musescore.org/) je orodje za pisanje notnih zapisov

Debian ima precej staro različico, zato je bolje [prenesti AppImage](https://musescore.org/en/download) z Musescorove uradne strani.

- prenesi/shrani jo v ~/.local/bin/
- po želji preimenuj privzeto ime oblike *MuseScore-Studio-4.6.5.253511702-x86_64.AppImage* v *MuseScore.AppImage*, da ti ob posodobitvah ni treba spreminjati poti v .desktop, če jo imaš nastavljeno (preneseš novo različico in jo prav tako preimenuješ, staro pa izbrišeš)
- `chmod +x ~/.local/bin/MuseScore.AppImage` – naredi datoteko izvršljivo
- `~/.local/bin/MuseScore-4.4.2.AppImage` da poženeš orodje, oz. `~/.local/bin/MuseScore.AppImage install`, če želiš, da samodejno ustvari še datoteko ~/.local/share/applications/MuseScore.desktop, navodilno datoteko in *ikone*

##### Audiveris

(Glej tudi [Audiveris – Building from source (Windows, macOS, Linux)](https://audiveris.github.io/audiveris/_pages/tutorials/install/sources/))

`java -version` – če nimaš Jave vsaj 25, najverjetneje tega ne boš mogel namestiti (trenutna stabilna Java za Debian je 21, zato tega programa še nisem uspel namestiti).

- `git clone https://github.com/Audiveris/audiveris.git`
- `git checkout development`, `git pull --all` – zagotovi, da smo na najnovejši veji (je to sploh potrebno, če smo itak ravnokar prenesli?)
- `./gradlew build` – izgradi program iz vira

#### GPG

- `gpg --list-keys` – izpiše vse ključe GPG

#### Pass

[Pass](https://www.passwordstore.org/) je upravitelj gesel, ključev.

- `sudo apt install pass` – namestitev
- `pass init id_gpg_ključa`
- `pass git init` – omogoči beleženje zgodovine z GIT-om (izbirno)

#### NeoMutt

- `sudo apt install neomutt isync msmtp pass curl ca-certificates gettext` – Neomutt in njegove odvisnosti
    - Izpisalo se bo vprašanje, ali želiš omogočiti *profil* AppArmor za msmpt, kar je priporočeno potrditi.
- `sudo apt install notmuch lynx abook urlview` – priporočeni programi za zraven
- `gpg --full-generate-key` – ustvari ključ GPG
    - izberi privzeto vrsto: ECC (*sign and encrypt*; 9)
    - izberi privzeto krivuljo (*Curve 25519*, 1)
    - izberi privzeti čas poteka: ne poteče (*key does not expire*; 0)
    - vpraša te po imenu
    - vpraša te po el. naslovu
    - izbereš lahko še neko opombo ključa
    - potrdi izbire z **O**
    - zdaj ustvariš geslo za ta ključ
    - ključ je ustvarjen; lahko preveriš seznam svojih ključev z `gpg --list-secret-keys`
- `pass init moj@elektronski.naslov`
- `cd ~/viri/`

**Mutt-wizard** (glej [LukeSmith: mutt-wizard](https://github.com/LukeSmithxyz/mutt-wizard)):

- `git clone https://github.com/LukeSmithxyz/mutt-wizard`
- `cd mutt-wizard`
- `sudo make install`
- `mw -a moj@elektronski.naslov` – dodaj elektronski naslov

#### Aerc

[Aerc](https://aerc-mail.org/) je preprost poštni odjemalec

`sudo apt install aerc` – namestitev

Če nočeš imeti gesla shranjenega v golem besedilu (kar tudi ni priporočljivo),
najprej v
**~/.config/aerc/accounts.conf** odstrani morebitna gesla iz vrstic *source* in *outgoing* (uporabljena oblika
`protokol://naslov:geslo@strežnik:vrata`). Če uporabljaš Pass kot upravitelja
gesel, dodaj vrstici:

    source-cred-cmd = pass show pot/do/ime_gesla
    outgoing-cred-cmd = pass show pot/do/ime_gesla

Za Gmail (če ga nesrečnik ima) je priporočeno imeti ločeno geslo za aplikacije –
ustvariš ga na [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords).

Da dostopaš do stikov, shranjenih v Abook, v **~.config/aerc/aerc.conf**
odkomentiraj vrstico `address-book-cmd=` in dopolni v `address-book-cmd=abook --mutt-query "%s"`.

#### Chroncal

[Chroncal](https://github.com/DouglasdeMoura/chroncal) je preprosto
*terminalsko* orodje za
koledarje.

- `curl -fsSL https://raw.githubusercontent.com/DouglasdeMoura/chroncal/master/scripts/install.sh | sh` – namesti
- `chroncal` – odpre program (zaenkrat ni vnešenih še nobenih dogodkov, oz. ni
  povezanih koledarjev)

Primer povezovanja z Disrootovim koledarjem:

- `chroncal account add "Disroot" \
    --server "https://cloud.disroot.org/remote.php/dav/calendars/" \
    --username "moje_uporabnisko_ime" \
    --auth basic \
    --allow-plaintext`
- `chroncal account calendars list "Disroot" --allow-plaintext` – izpiše
  oddaljene koledarje
- `chroncal account calendars add "Disroot" --allow-plaintext --calendar "Moj koledar"`

#### Gramps

Uporabni vtičniki:

- [Ancestors Map](https://www.gramps-project.org/wiki/index.php/Addon:AncestorsMap)
- [Birth Order Tool](https://www.gramps-project.org/wiki/index.php/Addon:BirthOrderTool)
- Gramps Web Sync
- [House Timeline Gramplet](https://www.gramps-project.org/wiki/index.php/Addon:House_Timeline_Gramplet)
- [Life Line Chart View](https://www.gramps-project.org/wiki/index.php/Addon:Life_Line_Chart_View)
- [Photo Tagging Gramplet](https://www.gramps-project.org/wiki/index.php/Addon:Photo_Tagging_Gramplet)

#### *Live-server*

- `sudo apt install nodejs npm`
- `npm install -g live-server` – namesti live-server *globalno* (bi bilo bolje
  namestiti kam drugam, kot privzeto, npr. v **~/** ?)

##### Strežnik PHP

- `sudo apt install php`

Za uporabo SQL še:

- `sudo apt install php-pdo php-mysql`
- `sudo systemctl restart apache2`

#### Beekeeper Studio

**Namestitev ključa GPG**:
```
curl -fsSL https://deb.beekeeperstudio.io/beekeeper.key | sudo gpg --dearmor --output /usr/share/keyrings/beekeeper.gpg \
  && sudo chmod go+r /usr/share/keyrings/beekeeper.gpg \
  && echo "deb [signed-by=/usr/share/keyrings/beekeeper.gpg] https://deb.beekeeperstudio.io stable main" \
  | sudo tee /etc/apt/sources.list.d/beekeeper-studio-app.list > /dev/null
```

**Namestitev programa**: `sudo apt update && sudo apt install beekeeper-studio -y`

Glavna izvrščjiva datoteka je zdaj nameščena na **/opt/Beekeeper Studio/beekeeper-studio**

Za lažje zaganjanje:

`sudo ln -s "/opt/Beekeeper Studio/beekeeper-studio" /usr/local/bin/beekeeper`

#### DBeaver

(Glej [](https://dbeaver.io/download/#linux))

- `sudo wget -q -O - https://dbeaver.io/debs/dbeaver.gpg.key | sudo gpg --dearmor -o /usr/share/keyrings/dbeaver.gpg.key` – prenese ključ GPG 
- `echo "deb [signed-by=/usr/share/keyrings/dbeaver.gpg.key] https://dbeaver.io/debs/dbeaver-ce /" | sudo tee /etc/apt/sources.list.d/dbeaver.list` – doda repozitorij APT
- `sudo apt update && sudo apt install dbeaver-ce` – posodobi sezname nameščenih *paketov* in namesti DBeaver

#### Torrent

##### Aria2

- `sudo apt install aria2`
- `aria2c pot/do/datoteke.torrent`
    `--seed-ratio=1` – nastavi razmerje na 1 (lahko je katerakoli druga pozitivna številka)
    `--seed-time=5` – nastavi *sejalni* čas na 5 minut (lahko je drugo število minut)

#### YT-DLP

- odpri povezavo <https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp> (glej tudi [yt-dlp – Installation](https://github.com/yt-dlp/yt-dlp/wiki/Installation), GitHub) in se samodejno prenese različica za Linux, ki jo shrani v **~/.local/bin/**
- `yt-dlp -U` – posodobitev

#### Izbirnik barv na zaslonu

- potrebujemo [SXCS](https://codeberg.org/NRK/sxcs/) ([tudi na GitHubu](https://github.com/N-R-K/sxcs)):
    - `cd ~/viri/` – prenesli ga bomo v **viri**
    - `git clone https://codeberg.org/NRK/sxcs.git` – prenese SXCS s Codeberga
    - `cd ~/viri/sxcs/` – v *mapo* *programa*
    - `cc -o sxcs sxcs.c -O3 -s -l X11 -l Xrender` – izgradimo orodje/*program*
    - `sudo install -Dm755 sxcs /usr/local/bin/sxcs` – namestimo orodje na ustrezno mesto
    - `sudo install -Dm644 sxcs.1 /usr/local/share/man/man1/sxcs.1` – namestimo navodila na ustrezno mesto
    - `sudo mandb` – lahko še takoj osvežimo zbirko navodil
    - če zdaj poženemo orodje v *terminalu* (`sxcs`), lahko *klikamo* z miško naokoli in se v *terminalu* izpisujejo barve *poklikanih* točk

### Uporaba lastnih *skript*

- Na konec [**~/.profile**](/moj_linux/home/janezpavel/.config) dodaj to vrstico: `export PATH="$HOME/.local/bin:$PATH"`
- Vse mape, ki so v PATH lahko preveriš z `echo $PATH`
- Skripte dodaj v mapo **~/.local/bin/** in jih naredi izvršljive: `chmod +x ime-skripte`

#### Beleženje uporabe računalnika

- Dodaj datoteko [~/.local/bin/raba](/moj_linux/home/janezpavel/.local/bin/raba).
- Naredi datoteko izvršljivo: `sudo chmod +x ~/.local/bin/raba`.

Ta *programček* sprejme *argument* in v ~/uporaba.csv doda vrstico s časom v UTC in imenom dogodka (ki ga dobi iz podanega *argumenta*). Sprejme lahko še drugi *argument*, ki je kot opomba (če ta opomba vsebuje vejice, naj bo obdana z narekovaji).

Primer: ukaz `raba startup` zapiše dogodek v obliki `2026-05-03T12:38:00Z,startup,`

#### Zagon in zaustavitev *sistema*

V /etc/systemd/system/ dodaj:

- [log-halt.service](/moj_linux/etc/systemd/system/log-halt.service)
- [log-poweroff.service](/moj_linux/etc/systemd/system/log-poweroff.service)
- [log-reboot.service](/moj_linux/etc/systemd/system/log-reboot.service)
- [log.startup.service](/moj_linux/etc/systemd/system/log-startup.service)

V vsaki teh datotek je bistvena vrstica

    ExecStart=/home/uporabnik/.local/bin/raba argument

(kjer je *argument* ustrezen *halt, poweroff, reboot* ali *startup*), ki požene **raba** z ustreznim *argumentom*

##### Zaklepanje in odklepanja

Za zaklenjen zaslon uporabljamo SLock.

V [~/viri/slock/slock.c](/moj_linux/home/janezpavel/viri/slock/slock.c) takoj za

	/* did we manage to lock everything? */
	if (nlocks != nscreens)
		return 1;

dodaj

    if (fork() == 0) {
        execl("/home/uporabnik/.local/bin/raba",
              "raba",
              "lock",
              (char*)NULL);
    }

Tako ob po zaklepanju zaslona poženem *program* **raba** z *argumentom* "lock". Za beleženje odklepanja takoj za

	/* everything is now blank. Wait for the correct password */
	readpw(dpy, &rr, locks, nscreens, hash);

dodaj

    if (fork() == 0) {
        execl("/home/uporabnik/.local/bin/raba",
              "raba",
              "unlock",
              (char*)NULL);
    }

Tako po pravilno vnešenem geslu in torej odklepu požene **rabo** z *argumentom* "unlock".

##### Prikazovanje trenutne rabe

Dodaj [~/viri/slstatus/components/raba.c](/moj_linux/home/janezpavel/viri/slstatus/components/raba.c).

### Pošiljanje GIT

`git config --global user.name "MojeUporabniskoIme"` – nastavi *globalno* uporabniško ime za GIT
`git config --global user.email "moj.naslov@domena.si"` – nastavi *elektronski* *globalni* naslov za GIT

Če imaš oddaljene *repozitorije* z različnimi uporabniškimi imeni in/ali *elektronskimi* naslovi, ne uporabi oznake `--global`, ampak ime/naslov nastavi v mapi izbranega *lokalnega repozitorija*.

`git remote add github git@github.com:USER/REPO.git` / `git remote add codeberg git@codeberg.org:USER/REPO.git` – doda vzdevek oddaljenega *repozitorija* na GitHub/Codeberg, ker je "USER" uporabniško ime in "REPO" ime *repozitorija* 
`git remote rename origin github` – spremeni vzdevek oddaljenega *repozitorija*
- `git status` – če ta ukaz izvedeš v *repozitoiju projekta*, izpiše trenutno stanje gita za ta *projekt*

Preverjanje:

- `git config --global user.name` – preveri nastavljeno uporabniško ime za git
- `git config --global user.email` – preveri nastavljen *elektronski* naslov
- `ssh -T git@github.com` / `ssh -T git@codeberg.org` – preveri dostop SSH do GitHuba/Codeberga
- `git ls-remote ime-repozitorija` – preverjanje dostopa do oddaljenega *repozitorija*

### Prilagajanje orodij

(Glej tudi nastavitvene datoteke [na Codebergeu](https://codeberg.org/JanezPavelZebovec/My_Linux_configs), tu bom namreč pokril le nekatere bolj *tehnične* nastavitve, ne pa tudi slogovnih.)

Nastavitve spreminjaš v **config.h**. Ne spreminjaš config.def.h, ker je ta
namenjena *patchom*; spremembe config.def.h ob ponovni izgradnji z `make` ne
stopijo v veljavo, treba jih je prenesti v **config.h**.

**Uporaba *patchev*** (predvsem za Sucklessova orodja, oz. orodja nameščena iz vira):

- *patche* za določeno orodje shrani v **~/viri/orodje/patches/**
- Premakni se v *mapo* orodja
- `patch -p1 < patches/ime_patcha.diff` – datoteke orodja spremeni po navodilih
  iz datoteke *.diff*
- Če se kaj ponesreči (javi napako, da ni bilo mogoče uporabiti določenih
  *patchov*), shrani spodletele spremembe v **datoteka.rej**, datoteko pred
  spreminjanjem pa v **datoteka.orig**. Nato je treba spremembe opraviti ročno
  po navodilih v datoteki **datoteka.rej**.
- Če nisi ročno spreminjal privzetih nastavitev v **config.h**, potem to
  datoteko izbriši, sicer pa spremembe v **config.def.h** ročno prenesi v
  **config.h**.
- `sudo make clean install` – treba je ponovno "izgraditi" (datoteke se
  pretvorijo v binarno izvršljivo datoteko) orodje in ga
  spremenjenega namestiti

Uporabni *patchi*:

- **ST**:
    - [**Gruvbox**](https://st.suckless.org/patches/gruvbox/) – lepa barvna *tema*
    - [**Scrollback**](https://st.suckless.org/patches/scrollbacko/)
        - [st-scrollback-0.9.2.diff](https://st.suckless.org/patches/scrollback/st-scrollback-0.9.2.diff) – glavni del *scrollbacka*
        - [st-scrollback-reflow-0.9.1.diff](https://st.suckless.org/patches/scrollback/st-scrollback-reflow-0.9.2.diff) – za pričakovano obnašanje ob spreminjanju okna terminala: preširoke vrstice se prelomijo v novo vrstico, se ne odrežejo
        - [st-scrollback-mouse-0.9.2.diff](https://st.suckless.org/patches/scrollback/st-scrollback-mouse-0.9.2.diff) – drsenje po vsebini z koleščkom miške (**Shift+ScrollUp**/**Shift+ScrollDown**)
- **SLock**:
    - [**Message**](https://tools.suckless.org/slock/patches/message/) – sporočilo na zaklenjenem zaslonu
- **Surf**:
    - [**Homepage**](https://surf.suckless.org/patches/homepage/) – domača stran
    - [**Web Search**](https://surf.suckless.org/patches/web-search/) –
      bližnjica za brskanje z vnaprej izbrano brskalniško storitvijo (privzeto
      DuckDuckGo)
    - [**Simple Bookmarking**](https://surf.suckless.org/patches/bookmarking/) –
      zaznamki

#### VIM

- `sudo apt install vim-gtk3` – to je VIM z razširjenimi zmogljivostmi, za nas je bistveno odložišče (*kopiranje*/lepljenje iz VIM-a v druge programe in obratno) in uporaba miške; s tem sicer dobimo tudi nepotrebni *grafični* urejevalnik GVIM, a je to vseeno najboljša možnost
- `mkdir -p ~/.config/vim` – ustvari mapo za nastavitvene datoteke VIM-a
- `touch ~/.config/vim/vimrc` – ustvari nastavitveno datoteko [**vimrc**](/moj_linux/home/janezpavel/.config/vim/vimrc)
- `curl -fLo ~/.config/vim/autoload/plug.vim --create-dirs https://raw.githubusercontent.com/junegunn/vim-plug/master/plug.vim` – namesti [vim-plug](https://github.com/junegunn/vim-plug) za vtičnike v VIM-u

##### Gruvbox za VIM

[Gruvbox](https://github.com/morhetz/gruvbox), barvna tema Pavla Pertseva [za VIM](https://www.vim.org/scripts/script.php?script_id=4349)

Na začetek datoteke [**~/.vimrc**](/moj_linux/home/janezpavel/.config/vim/vimrc) dodaj:

```sh
call plug#begin('~/.config/vim/plugged')
Plug 'morhetz/gruvbox'
call plug#end()

syntax on
set background=dark
colorscheme gruvbox
```

Nato v odprtem VIM-u izvedi:

- `:source %` – da stopijo spremembe **vimrc** v veljavo v trenutni seji
  datoteke .vimrc brez zapiranja in ponovnega odpiranja (seje drugih datotek je
  potrebno znova odpreti?)
- `:PlugInstall` – namesti vtičnike, navedene v **vimrc**

#### DWM

V [**~/viri/dwm/config.h**](/moj_linux/home/janezpavel/viri/dwm/config.h):

- spremeni `static const int resizehints = 1;` v `static const int resizehints = 0;`
- spremeni `#define MODKEY Mod1Mask` v `#define MODKEY Mod4Mask`, da je glavna tipka bližnjic **Super**, ne **Alt**
- spremeni `{ MODKEY, XK_p, spawn, {.v = dmenucmd } },` v `{ MODKEY, XK_a, spawn, {.v = dmenucmd } },`, da *menijsko* vrstico odpreš z bližnjico **Super+a** namesto **Super+p**, ki je nepriročna
- opredeli novo barvo `static const char col_border[] = "#fca503";` in nato spremeni v `[SchemeSel] = { col_gray4, col_cyan, col_border },`, da je obroba *aktivnega* okna bolj vidno obrobljena (oranžna namesto privzete modre)

#### LF

- `mkdir -p ~/.config/lf/` – ustvari *mapo* za nastavitveno datoteko
- `touch ~/.config/lf/lfrc` – ustvari nastavitveno datoteko [**lfrc**](/moj_linux/home/janezpavel/.config/lf/lfrc) za LF

### Bluetooth

<small>Glej tudi [Debian – BluetoothUser](https://wiki.debian.org/BluetoothUser).</small>

- `sudo apt install bluez bluetooth`
- `sudo systemctl enable --now bluetooth` – če hočeš, da se zažene ob zagonu
- `systemctl start bluetooth.service` – zagon storitve Bluetooth
- `systemctl status bluetooth` – preverjanje stanja (npr. ali teče)
- `hciconfig -a` ali `bluetoothctl show` – preveri, da *kernel* zaznava tvoj vmesnik za Bluetooth
- `bluetoothctl`
    - `power on`/`power off`
    - `devices` – seznam že povezanih naprav
    - `scan on` – poišči novo napravo
    - `pair naslov_MAC` – seznani računalnik z novo napravo, naslov MAC je
      dvanajstmestni niz številk in črk z dvopičji (napišeš lahko le prvih nekaj
      znakov in samodopolniš s tipko <kbd>Tab</kbd>)
    - `info naslov_MAC` – podatki o zunanji napravi
    - `connect naslov_MAC` – poveži se z zunanjo napravo
    - `trust naslov_MAC` – če se z napravo uspešno povežeš, ji lahko takole
      zaupaš, oz. dodaš na seznam zaupanja vrednih naprav
    - `agent on`
    - `default-agent`
- `sudo apt install pulseaudio-module-bluetooth` – za podporo zvoka, oz.
  povezovanje Bluetootha z PulseAudio

Odpravljanje težav (npr. neuspešen `power on` v bluetoothctl):

- `rfkill list` ali `sudo /usr/sbin/rfkill list` (rfkill lahko namestiš z `sudo
  apt install rfkill`)
    - `sudo unblock bluetooth` ali `sudo /usr/sbin/rfkill unblock bluetooth`
- `pactl list short modules | grep bluetooth` – če ukaz ne vrne ničesar, podpora
  Bluetooth v PulseAudio še ni aktivirana
    - `pactl load-module module-bluetooth-discover` – naloži modul; če vrne
      številko, je modul uspešno naložen
- `systemctl --user status pulseaudio.service pulseaudio.socket` – preveri, če
  pulseaudio teče
    - `systemctl --user stop pulseaudio.socket pulseaudio.service`
  `pkill pulseaudio`
  `systemctl --user reset-failed pulseaudio.socket pulseaudio.service`
  `systemctl --user start pulseaudio.socket`
  - ali `systemctl --user restart pulseaudio.service`

---

## Še za narediti

- [Gökçehan Kara (gokcehan): LF](https://github.com/gokcehan/lf) (GitHub) 
    - [predogled slik](https://github.com/gokcehan/lf/wiki/Previews#full-preview-with-image-support) 
- Tor, firefox 
- Thunderbird
- FreeCAD
- Blender
- Libreoffice
- [QGIS](https://qgis.org/)
- [RapidRAW](https://www.getrapidraw.com/) za urejanje slik

---

## Namestitev strežnika na Linux Debianu

Vsi koraki razen "zadnjega" so enaki.
V *Software Selection* (med zadnjimi koraki) naj bosta izbrana le *Standard System Utilities* in *SSH server*. Za strežnik namreč ne potrebuješ namitnega okolja.

Po prvem zagonu novega *operacijskega sistema*:

- `sudo apt update && sudo apt upgrade`
- `sudo apt install htop` – nenujen program za pregled procesov, ki tečejo trenutno na računalniku
- `sudo apt install screenfetch` – nenujen program za pregled osnovnih lastnosti računalnika (OS,*kernel*, število nameščenih paketov, *disk*, CPU, GPU, RAM)
- `sudo apt install nginx` – namesti strežnik
    - `sudo systemctl enable nginx` – omogoči samodejni zagon strežnika ob zagonu operacijskega sistema
    - `sudo systemctl status nginx` – izpiše stanje strežnik (npr. ali teče / je omogočen)
- `sudo apt install ufw` – namesti požarni zid
    - `sudo ufw enable` – omogoči požarni zid
    - `sudo ufw status` – izpiše stanje požarnega zidu
    - `sudo ufw allow ssh` – dovoli SSH (*Secure Shell*, vrata 22; omogoči oddaljeno upravljanje strežnika)
    - `sudo ufw allow http` – dovoli HTTP (*HyperText Transfer Protocol*, vrata 80; protokol za nešifriran prenos spletnih strani)
    - `sudo ufw allow https` – dovoli HTTPS (*HTTP Secure*, vrata 443; šifriran/varen HTTP)
- `hostname -I` – izpiše naslove IP (IPv4 in IPv6; običajen IP je oblike *000.000.0.00* in je na začetku izpisa)
- `ssh up-ime@naslov-ip` oz. `ssh up-ime@ime-naprave` – tako se lahko povežeš s strežnikom z oddaljenega računalnika (recimo osebnega), zahtevalo bo geslo strežnika
- `sudo apt install git` – namesti git
- `git clone https://github.com/K0p1-Git/cloudflare-ddns-updater.git` – prenese program za posodabljanje dinamičnega IP-ja
- `cp cloudflare-template.sh cloudflare.sh` – podvoji predlogo programa in izpolni potrebna polja v novi datoteki
- `sudo apt install curl` – namesti curl (potrebuje ga program zgoraj)
- `./cloudflare.sh` – zaženi program
- `crontab -e` – uredi crontab (program za sinhronizacijo)
    - na konec datoteke ddodaj `*/1 * * * * /bin/bash /user/cloudflare.sh`, shrani in zapri
- `systemctl restart cron` – ponovno zažene cron

Še nekaj uporabnih ukazov:

- `nslookup moja-domena`

### SSH

- `sudo apt install openssh-server` – namesti strežnik SSH; če si že ob nameščanju *operacijskega
  sistema* izbral *SSH server*, imaš to že nameščeno
- `apt install openssh-client` – namesti odjemalca SSH; to je praviloma že privzeto nameščeno tudi na
  nestrežniškem *operacijskem sistemu*
- `sudo systemctl enable --now ssh` – če želiš zagotoviti, da SSH ostane dejaven
  in se samodejno zažene ob zagonu *sistema*, kar je sicer že privzeto obnašanje

### Podatkovna zbirka SQL

#### MariaDB

- `sudo apt install mariadb-server` – namesti [MariaDB](https://mariadb.com/)
- `sudo systemctl start mariadb.service` – zažene sroritev MariaDB (je to
  običajno sploh potrebno?)
- `sudo systemctl status mariadb` – preveri stanje

#### PostgreSQL

- `sudo apt install postgresql` – namesti [PostgreSQL](https://www.postgresql.org/)
- `sudo apt install postgresql-contrib`
- `sudo systemctl status postgresql` – preveri stanje (mora biti *enabled* in
  *active*)

#### Domača podatkovna zbirka OSM

- `sudo apt install postgresql-17-postgis-3 postgresql-17-postgis-3-scripts`
- `sudo apt install osm2pgsql` – namestitev osm2pgsql
- `sudo -u postgres psql -d osm_slovenia -c "CREATE EXTENSION postgis; CREATE
  EXTENSION hstore;"` – v podatkovno zbirko doda PostGIS (prostorske podatkovne
  vrste in *funkcije*) in hstore (podatkovna vrsta za shranjevanje parov
  ključ-vrednost znotraj enega stolpca
    - uspešnost lahko preveriš z `sudo -u postgres psql -d osm_slovenia -c
      "\dx"` (izpisana morata biti postgis in hstore)
- prenos datoteke PBF za Slovenijo z
  [Geofabrik Downloads](https://download.geofabrik.de/europe/slovenia.html)
```
wget https://download.geofabrik.de/europe/slovenia-latest.osm.pbf`
```
- `osm2pgsql --create --slim --hstore -d osm_slovenia slovenia-latest.osm.pbf` –
začetni uvoz podatkov iz datoteke PBF v podatkovno zbirko: prebere datoteko
PBF (z vsemi tremi *primitivi OSM*: točke, poti in zveze); ta korak traja
  kakih 10 *minut* (`--slim` je obvezen za kasnejše posodobitve)
- `osm2pgsql-replication init -d osm_slovenia` – *inicializacija* dvojnika
  podatkovne zbirke OSM, da se ve, kje smo trenutno
- `osm2pgsql-replication update -d osm_slovenia -- --slim --hstore` –
  posodobitev
- `osm2pgsql-replication status -d osm_slovenia` – preveri stanje

### Cronjob

- `sudo apt install cron`
- `crontab -l` – izpiše seznam načrtovanih opravil na napravi
- `crontab -e` – odpri **crontab** trenutnega uporabnika v urejevalniku (za
  točno določenega uporabnika `crontab -e -u uporabnik`)
- dodaj vrstico oblike
    ```
    * * * * * /pot/do/opravila
    ```
    oz.
    ```
    [min 0 – 59] [ure 0 – 23] [dan v mesecu 1 – 31] [mesec v letu 1 – 12 / jan – dec]
    [dan v tednu 0 – 7 / Mon – Sun] /pot/do/opravila
    ```
