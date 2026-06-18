# hubungkan modul
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QWidget, QPushButton, QLabel,
   QRadioButton, QGroupBox, QVBoxLayout, QHBoxLayout, QButtonGroup)
from PyQt5.QtGui import QFont
from random import shuffle

#buat app dan jendela
app = QApplication([])
jendela = QWidget()
jendela.setFixedSize(1000,550)
jendela.setWindowTitle('MEMORY CARD')

# ubah jenis dan ukuran font nya
app.setFont(QFont("Arial Black", 15))

# buat  widgwt
soal = QLabel('ini soalnya')
tombol = QPushButton("JAWAB")
tombol_r1 = QRadioButton("jawaban 1")
tombol_r2 = QRadioButton("jawaban 2")
tombol_r3 = QRadioButton("jawaban 3")
tombol_r4 = QRadioButton("jawaban 4")
grup_radio = QGroupBox("PILIHAN JAWABAN")
benarsalah = QLabel("BENAR/SALAH")
jawaban_benar = QLabel("JAWABAN BENAR")
grup_jawaban = QGroupBox("HASILNYA")

# buat grupbutton
kelompok_radio = QButtonGroup()
kelompok_radio.addButton(tombol_r1)
kelompok_radio.addButton(tombol_r2)
kelompok_radio.addButton(tombol_r3)
kelompok_radio.addButton(tombol_r4)

# buat layout 
""" MEMBUAT TAMPILAN GRUP JAWABAN """
garis_v_grupjawaban = QVBoxLayout()
garis_v_grupjawaban.addWidget(benarsalah)
garis_v_grupjawaban.addWidget(jawaban_benar, alignment=Qt.AlignHCenter)
grup_jawaban.setLayout(garis_v_grupjawaban) ## tampilan utama grup jawaban


""" MEMBUAT TAMPILAN GRUP RADIO """
garis_v_grupradio = QVBoxLayout() ## garis utama grup radio
garis_h1_grupradio = QHBoxLayout()
garis_h2_grupradio = QHBoxLayout()
garis_h1_grupradio.addWidget(tombol_r1)
garis_h1_grupradio.addWidget(tombol_r2)
garis_h2_grupradio.addWidget(tombol_r3)
garis_h2_grupradio.addWidget(tombol_r4)
garis_v_grupradio.addLayout(garis_h1_grupradio)
garis_v_grupradio.addLayout(garis_h2_grupradio)
grup_radio.setLayout(garis_v_grupradio) ## tampilkan garis utama grup radio


""" MEMBUAT TAMPILAN UTAMA """
garis_v_utama = QVBoxLayout() ## garis untuk tampilan utama
garis_v_utama.addWidget(soal, alignment=Qt.AlignHCenter) ## perataan tengah
garis_v_utama.addWidget(grup_radio) ## untuk grup radio
garis_v_utama.addWidget(grup_jawaban) ## ini untuk grup jawaban
garis_v_utama.addWidget(tombol)
jendela.setLayout(garis_v_utama)

grup_radio.show()
grup_jawaban.hide()

# buat kelas pertanyaan
class question():
   def __init__(self,tanya , benar, salah1, salah2, salah3):
      self.tanya = tanya 
      self.benar = benar
      self.salah1 = salah1
      self.salah2 = salah2
      self.salah3 = salah3
# buat objek
list_soal = list()
q1 = question('SIAPA PRESEDEN PERTAMA INDONESIA??', 'IR. SUKARNO', 'BAPAK JOKOWI', 'Drs. M HATTA', 'IBU MEGAWATI')
q2 = question('APA MAKNA SEMBOYAN BANGSA INDONESIA??', 'BHINEKA TUNGGAL IKA', 'INDONESIA RAYA', 'PANCASILA', 'HARUS BERSAMA')
q3 = question('MENGAPA INDONESIA DISEBUT SEBAGAI NEGARA KEPULAUAN??', 'KARENA INDONESIA MEMILIKI \n 17.000 PULAU', 'KARENA INDONESIA MAKMUR', 'KARENA TANAH YANG SUBUR', 'KARENA MEMILIKI PULAU \n YANG SEDIKIT')
q4 = question('APA NAMA IBU KOTA INDONESIA??', 'JAKARTA', 'SURABAYA', 'JOGJA', 'SEMARANG')
q5 = question('APA WARNA BENDERA INDONESIA??', 'MERAH & PUTIH', 'BIRU & PUTIH', 'HITAM, KUNING & MERAH', 'HIJAU & MERAH')
list_soal.append(q1)
list_soal.append(q2)
list_soal.append(q3)
list_soal.append(q4)
list_soal.append(q5)

# buat fungsi event handler
acak = [tombol_r1, tombol_r2, tombol_r3, tombol_r4]
def ask(Pertanyaan):
   shuffle(acak)
   acak [0].setText(Pertanyaan.benar)
   acak [1].setText(Pertanyaan.salah1)
   acak [2].setText(Pertanyaan.salah2)
   acak [3].setText(Pertanyaan.salah3)
   soal.setText(Pertanyaan.tanya)
   jawaban_benar.setText(Pertanyaan.benar)

jendela.nomor_soal = -1

def tes(question):
   if tombol.text() == 'JAWAB':
      grup_radio.hide()
      grup_jawaban.show()
      tombol.setText('SOAL BERIKUT')
      # periksa jawaban benar atau salah
      if acak[0].isChecked():
         benarsalah.setText('BENAR SEKALI')
      else:
         benarsalah.setText('ANDA SALAH')
   else:
      jendela.nomor_soal += 1 #index soal
      if jendela.nomor_soal >= len(list_soal):
         jendela.nomor_soal= 0 #balik ke soal pertama
      ask(list_soal[jendela.nomor_soal])
      grup_radio.show()
      grup_jawaban.hide()
      tombol.setText('JAWAB')
      # RESET 
      kelompok_radio.setExclusive(False)
      tombol_r1.setChecked(False)
      tombol_r2.setChecked(False)
      tombol_r3.setChecked(False)
      tombol_r4.setChecked(False)
      kelompok_radio.setExclusive(True)

tombol.clicked.connect(tes)

# BUAT PERTANYAAN 
ask(q1)
# jalankan app dan tampilkan jendela 
jendela.show()
app.exec_()