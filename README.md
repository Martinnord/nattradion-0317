# Nattradion 03.17

*Malmö, 14 november 1998. Sista natten på din piratradio. Din syster Lo försvann för sju år sen. Nu ringer hon in och önskar tre minuter tystnad.*

**[Hämta radion](https://github.com/Martinnord/nattradion-0317/raw/refs/heads/main/spela.html)** och öppna filen i en webbläsare. Om du ser källkod på GitHub, välj **Download raw file**. Hela spelet finns i [spela.html](spela.html) och fungerar offline.

[![Nattradions mottagare med Los första samtal på ruta 0317](radio.png)](spela.html)

## Hitta Lo

Börja på **0317**. Lyssna genom att läsa. Varje ledtråd i Los berättelse ger fyra siffror. Skriv in dem och tryck på **Ratta in**. Fastnar du finns en ledtråd under repliken.

De första två siffrorna väljer kanal. Kanal 00 är 90,0 MHz, kanal 01 är 90,1 MHz och så vidare upp till 99,9 MHz. De sista två siffrorna väljer en sekund från 00 till 99. På 0317 hör du alltså 90,3 MHz, 17 sekunder in på bandet.

Du kan alltid ta en omväg. **Slumpa** letar upp ett av nattens andra program. På **0000** börjar Sunes taxibok. Lyssnarloggen minns de senaste 50 olika rutorna lokalt om din webbläsare tillåter det. Knappljud är valfria och alla gåtor går att lösa utan ljud.

## Spela i Git

Varje version av `signal.txt` är en inspelning. En fullständig klon och Python 3.9 eller senare räcker. Börja här.

```sh
git clone https://github.com/Martinnord/nattradion-0317.git
cd nattradion-0317
python3 radio.py 0317
```

Byt ut `0317` mot den ruta du vill höra. Lägg till `--tips` om du behöver hjälp. När det blir dags för en bildsändning, kör `python3 radio.py bild` i ett terminalfönster som är minst 100 tecken brett.

Du kan också leta direkt i Git. Det här visar första samtalet utan extratipset.

```sh
git log -1 --fixed-strings --grep='[0317] ' --format=%B -- signal.txt | sed '/^Tips → /,$d'
```

## Hur bandet fungerar

100 kanaler × 100 sekunder ger 10 000 rutor. I Git ligger de i ordning från 0000 till 9999. Varje commit innehåller en replik och ett ljusvärde från 0 till 3. Bilden består av alla 10 000 värden med en kanal per rad.

Historiken är ett maskinellt sammanställt radioverk, skapat med hjälp av Codex. Tolv scener berättar om Lo, tio kvitton berättar om Sune och i de övriga rutorna kombineras 100 program med 100 föremål. Alla öppningsrepliker är olika. Klockslagen i berättelsen är fiktiva. Git-datumen visar när arkivet byggdes.

`python3 radio.py kontroll` jämför spelaren med inspelningarna i Git. Med `python3 radio.py bygg > kopia.html` kan du fylla spelarens mall med bandet från historiken igen. Använd ett annat filnamn än `spela.html` eftersom det är där mallen finns.
