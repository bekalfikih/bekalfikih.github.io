from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Frame, Spacer, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
from PIL import Image
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for n,w in (('J','400'),('JM','500'),('JB','700')): pdfmetrics.registerFont(TTFont(n,'/tmp/jakarta-%s.ttf'%w))
pdfmetrics.registerFontFamily('J',normal='J',bold='JB',italic='J',boldItalic='JB')
W,H=A4; GREEN=HexColor('#0F5C4A'); GOLD=HexColor('#FAC775'); INK=HexColor('#1F2A37'); MUTE=HexColor('#5B6573')
cv=canvas.Canvas(os.path.join(ROOT,'qr','panduan-singkat-bekal-fikih-mian.pdf'),pagesize=A4); cv.setTitle('Panduan Singkat Bekal Fikih MIAN'); cv.setAuthor('Bekal Fikih MIAN')
# header
HB=118
cv.setFillColor(GREEN); cv.rect(0,H-HB,W,HB,stroke=0,fill=1)
lg=Image.open(os.path.join(ROOT,'tools','logo-r.png')).convert('RGBA'); lh=78; lw=lg.width*lh/lg.height
cv.drawImage(ImageReader(lg),W-34-lw,H-HB+(HB-lh)/2,lw,lh,mask='auto')
cv.setFillColor(GOLD); cv.setFont('JM',9); cv.drawString(34,H-30,'DAURAH AKBAR MIAN  ·  28–29 NOVEMBER 2026')
cv.setFillColor(white); cv.setFont('JB',25); cv.drawString(34,H-62,'Panduan Bekal Fikih MIAN')
cv.setFont('J',10.5); cv.drawString(34,H-80,'Pendamping belajar al-Mukhtashar al-Lathif bersama Ustadz Abu Husain Agus Waluyo')
cv.setFont('JM',9.5); cv.setFillColor(GOLD); cv.drawString(34,H-100,"Ma'had Imam An-Nawawi  ·  bekalfikih.github.io")
# styles
h=ParagraphStyle('h',fontName='JB',fontSize=11,leading=13.5,textColor=GREEN,spaceBefore=9,spaceAfter=2)
b=ParagraphStyle('b',fontName='J',fontSize=9.1,leading=12,textColor=INK)
li=ParagraphStyle('li',parent=b,leftIndent=9,bulletIndent=0,spaceAfter=0.8)
def sec(t,items,num=False):
    out=[Paragraph(t,h)]
    for i,x in enumerate(items,1): out.append(Paragraph(x,li,bulletText=(str(i)+'.' if num else '•')))
    return out
L=[]; R=[]
L+=sec('1. Mulai (cukup sekali, saat ada sinyal)',[
 'Buka <b>bekalfikih.github.io</b> atau pindai QR di bawah.',
 'Tulis <b>nama panggilan</b>. Tanpa akun dan tanpa kata sandi; data hanya di HP Anda.',
 '<b>Pasang ke layar utama:</b> iPhone (Safari): Bagikan, lalu Tambah ke Layar Utama. Android (Chrome): menu titik tiga, lalu Instal / Tambahkan ke layar utama.',
 'Setelah terbuka sekali, aplikasi <b>bisa dipakai tanpa sinyal</b>.'],True)
L+=sec('2. Empat menu di bawah',[
 '<b>Beranda:</b> progres, peta perjalanan, <b>Lanjutkan terakhir dibuka</b>, dan daftar 8 bahasan menurut urutan kitab.',
 '<b>Peta kitab:</b> enam bab (Thaharah, Shalat, Zakat, Shiyam, Hajj, Buyu\'). Ketuk wilayah untuk membuka.',
 '<b>Kunci warna:</b> arti warna: syarat, rukun, wajib, sunnah, makruh, pembatal.',
 '<b>Profil:</b> nama, ganti pengguna, cadangan, Catatanku, Tentang.'])
L+=sec('3. Belajar per bahasan (ketuk salah satu dari 8 bahasan)',[
 '<b>Pohon:</b> cabang fasal beserta halaman al-Bayan. Tombol <b>Buka</b> membuka rincian dan matan.',
 '<b>Kartu:</b> kartu angka, diagram <b>Alur</b>, dan <b>Kembar tapi beda</b>.',
 '<b>Kuis:</b> soal latihan. <b>Ulang:</b> kartu hafalan.'])
L+=sec('4. Alur (diagram keputusan)',[
 'Jawab pertanyaan satu per satu sesuai keadaan Anda sampai muncul hasil beserta halaman rujukan.',
 'Ini alat bantu belajar, <b>bukan fatwa</b>. Kasus nyata yang rumit: tanyakan ke ustadz.'])
L+=sec('5. Catatanku',[
 'Di bawah halaman bahasan atau fasal, ketuk <b>+ Catatanku</b>. Pilih: Tambahan, Pertanyaan, atau Pengingat.',
 'Semua catatan ada di <b>Catatanku</b> (Beranda atau Profil). Ada tombol <b>Salin semua catatan</b>.'])
R+=sec('6. Kuis: lulus bila 80% atau lebih',[
 '<b>Benar/Salah:</b> ketuk tombol atau geser kartu (kiri salah, kanan benar).',
 '<b>Pilihan ganda:</b> pilih satu jawaban. <b>Susun urutan</b> dan <b>Pilah keranjang:</b> isi lalu ketuk Periksa.',
 'Setelah menjawab, baca penjelasan dan rujukan halamannya, lalu <b>Lanjut</b>.',
 'Yang tersimpan adalah <b>skor terbaik</b>. Boleh diulang sampai lulus; wilayah bab itu lalu menyala di peta.'])
R+=sec('7. Ulang (kartu hafalan)',[
 'Ketuk kartu untuk membalik. Pilih <b>Sudah hafal</b> (naik kotak) atau <b>Belum hafal</b> (kembali ke kotak 1).',
 'Kotak 1 paling sering muncul; <b>kotak 3 = sudah dikuasai</b>. Cukup 10 menit sehari.'])
R+=sec('8. Satu HP dipakai bergantian & cadangan',[
 'Profil, lalu <b>Ganti pengguna (keluar)</b>. Progres tiap orang tersimpan terpisah. Hati-hati dengan tombol <b>Hapus</b>.',
 'Ganti HP? Profil, lalu <b>Salin kode</b> di HP lama, lalu <b>Pulihkan dari kode</b> di HP baru.'])
R+=sec('9. Ada yang keliru atau kurang jelas?',[
 'Isi disusun dari rekaman kajian dan al-Bayan, jadi salah dengar atau salah tangkap mungkin ada. <b>Penjelasan ustadz dan kitab cetak selalu didahulukan.</b>',
 'Ketuk <b>Masukan</b> (Beranda) atau <b>Kirim masukan</b> (bawah halaman). Email terbuka dengan halaman sudah terisi.',
 'Tulis yang keliru dan yang menurut Anda benar. Email tidak terbuka? Ketuk <b>Salin email</b>: <b>ciseaoux@gmail.com</b>.',
 'Butir yang belum pasti ada di <b>Tanyakan ke ustadz</b>: jadikan bahan bertanya.'])
R+=sec('10. Masalah umum',[
 '<b>Tidak terbuka tanpa sinyal:</b> buka sekali saat online dulu.',
 '<b>Tampilan belum berubah:</b> tutup aplikasi, buka lagi saat online.',
 '<b>Terlalu gelap/terang:</b> mengikuti pengaturan tampilan HP.'])
ytop=H-HB-14; fh=ytop-120
Frame(34,110,(W-68-22)/2,fh,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0,showBoundary=0).addFromList(L,cv)
Frame(34+(W-68-22)/2+22,110,(W-68-22)/2,fh,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0).addFromList(R,cv)
print('sisa kiri',len(L),'sisa kanan',len(R))
# footer
cv.setFillColor(HexColor('#EAF3EF')); cv.rect(0,0,W,98,stroke=0,fill=1)
qr=Image.open(os.path.join(ROOT,'qr','qr-peserta.png')).convert('RGB'); cv.drawImage(ImageReader(qr),34,12,74,74)
cv.setFillColor(GREEN); cv.setFont('JB',11); cv.drawString(120,66,'Pindai untuk membuka aplikasi')
cv.setFillColor(INK); cv.setFont('J',9); cv.drawString(120,51,'bekalfikih.github.io  ·  Masukan: ciseaoux@gmail.com')
cv.setFillColor(MUTE); cv.setFont('J',8); cv.drawString(120,36,"Aplikasi pendamping Daurah Akbar MIAN (Ma'had Imam An-Nawawi), 28–29 November 2026.")
cv.drawString(120,25,'Rujukan utama tetap penjelasan ustadz di kelas dan kitab cetaknya.')
cv.setFillColor(GREEN); cv.setFont('JB',9); cv.drawRightString(W-34,14,'v0.41')
cv.save()
