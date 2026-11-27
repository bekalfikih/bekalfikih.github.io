#!/usr/bin/env python3
"""Poster QR A4 (300 dpi) -> qr/poster-qr-a4.png dan .pdf"""
import os, qrcode
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL='https://bekalfikih.github.io/'
W,H=2480,3508
GREEN,INK='#0F5C4A','#1F2A37'
F='/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'
def font(sz,b=False): return ImageFont.truetype(F%('-Bold' if b else ''),sz)
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
BAND=780
d.rectangle([0,0,W,BAND],fill=GREEN)
logo=Image.open(os.path.join(ROOT,'tools','logo-r.png')).convert('RGBA')
lh=360; lw=int(logo.width*lh/logo.height); logo=logo.resize((lw,lh),Image.LANCZOS)
im.paste(logo,((W-lw)//2,50),logo)
def center(t,y,f,fill):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
center('Bekal Fikih MIAN',50+lh+30,font(104,True),'white')
center('Daurah Akbar MIAN · 28–29 November 2026',50+lh+30+140,font(56,True),'#FAC775')
center('Pindai untuk membuka aplikasi',BAND+50,font(80,True),INK)
q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q,box_size=1,border=4)
q.add_data(URL);q.make(fit=True)
n=len(q.get_matrix()); bs=1400//n
qi=q.make_image(fill_color='black',back_color='white').convert('RGB').resize((n*bs,n*bs),Image.NEAREST)
qy=BAND+170
im.paste(qi,((W-qi.width)//2,qy))
y=qy+qi.height+40
center(URL.replace('https://','').rstrip('/'),y,font(62,True),GREEN)
steps=['1. Buka tautan ini saat ada sinyal (cukup sekali).',
 '2. Setelah terbuka, aplikasi bisa dipakai tanpa sinyal.',
 '3. Agar mudah dibuka lagi: pilih "Tambahkan ke layar utama"',
 '    (Chrome: menu ⋮ · Safari: tombol Bagikan).']
y+=130
for s in steps:
    d.text((300,y),s,font=font(64),fill=INK); y+=100
print('tinggi isi',y,'dari',H)
im.save(os.path.join(ROOT,'qr','poster-qr-a4.png'),dpi=(300,300))
im.save(os.path.join(ROOT,'qr','poster-qr-a4.pdf'),resolution=300)
