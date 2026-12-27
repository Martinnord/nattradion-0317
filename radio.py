#!/usr/bin/env python3
"""Läs Nattradion direkt ur Git. Kräver Python 3.9+ och ett komplett klonat repo."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PATTERN = re.compile(
    r"\[([0-9]{4})\] (.+)\n\n(.+)\n([0-9]{2},[0-9]) MHz · \+([0-9]{2}) s · Ljus ([0-3])"
    r"(?:\n\n([\s\S]+?))?(?:\n\nTips → ([^\n]+))?"
)
START = '<script id="band" type="application/json">'
END = '</script>'

def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT).decode('utf-8')

def read(text):
    match = PATTERN.fullmatch(text.strip())
    if not match:
        raise ValueError('Kan inte tolka en signal.')
    code, line, source, freq, seconds, value, note, hint = match.groups()
    if freq != '9' + code[0] + ',' + code[1] or seconds != code[2:]:
        raise ValueError('Fel frekvens eller tid på ' + code)
    return int(code), [int(value),source,line,note or '',hint or '']

def signals():
    # Varje commit som skrev signal.txt är en ruta. Även efterföljande
    # ändringar av spelaren kan därmed göras utan att flytta på rutorna.
    out = git('log','--reverse','--format=%B%x00','--','signal.txt')
    data = []
    for msg in out.split('\0'):
        if not msg.strip():
            continue
        n,entry = read(msg)
        if n != len(data):
            raise ValueError('Rutorna ligger i fel ordning eller så saknas historik.')
        data.append(entry)
    if len(data)!=10000:
        raise ValueError('Alla 10 000 rutor behövs. Använd en fullständig git clone.')
    return data

def render(template, data):
    before, _, suffix = template.partition(START)
    _, end, after = suffix.partition(END)
    if not end:
        raise ValueError('Spelaren saknar plats för bandet.')
    encoded = json.dumps(data, ensure_ascii=False, separators=(',',':')).replace('<',r'\u003c')
    return before + START + encoded + end + after

def picture(data):
    for y in range(0,100,2):
        print(''.join(' ▀▄█'[(data[100*y+x][0]>=2)+2*(data[100*(y+1)+x][0]>=2)]
                      for x in range(100)).rstrip())

def play():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ruta', nargs='?', default='0317', help='0000–9999, bild, kontroll eller bygg')
    parser.add_argument('--tips', action='store_true', help='Visa även ledtråden för denna ruta.')
    args = parser.parse_args()
    if re.fullmatch('[0-9]{4}',args.ruta):
        rev = git('log','-1','--format=%H','--fixed-strings','--grep=['+args.ruta+'] ',
                  '--','signal.txt').strip()
        if not rev:
            raise ValueError('Rutan saknas. Har du klonat hela historiken?')
        text = git('show',rev+':signal.txt').strip()
        n, row = read(text)
        if n != int(args.ruta):
            raise ValueError('Fel signal på bandet.')
        print(text if args.tips else text.partition('\n\nTips → ')[0])
        if not row[3]:
            print('\nSidokanal. Första samtalet hörs på 0317. Sunes taxibok börjar på 0000.')
        print('\nGit · ' + rev[:12])
    elif args.ruta in ('bild','bygg','kontroll'):
        data = signals()
        if args.ruta=='bild':
            picture(data)
            return
        player = ROOT/'spela.html'
        template = player.read_text(encoding='utf-8')
        page = render(template,data)
        if args.ruta=='kontroll':
            if len({r[2] for r in data})!=10000 or template!=page:
                raise ValueError('Kontrollera att alla repliker är olika och att spelaren matchar bandet.')
            print('10 000 olika repliker i ordning. Spelaren stämmer med hela Git-bandet.')
        else:
            sys.stdout.buffer.write(page.encode('utf-8'))
    else:
        parser.error('Välj fyra siffror, bild, bygg eller kontroll.')

if __name__=='__main__':
    try:
        play()
    except (ValueError,subprocess.CalledProcessError) as error:
        sys.exit(str(error))
