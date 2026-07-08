import polib

# Kamus terjemahan: Indonesia -> Inggris
terjemahan = {
    "Daftar Kelas": "Class List",
    "Belum ada kelas nih": "No classes yet",
    "siswa": "students",
    "Wali Kelas": "Homeroom Teacher",
    "Lihat Detail": "View Details",
    "Kembali ke Daftar Kelas": "Back to Class List",
    "Daftar Siswa": "Student List",
    "Belum ada siswa di kelas ini": "No students in this class yet",
    "Daftar Tugas": "Assignment List",
    "Tidak ada deskripsi tambahan": "No additional description",
    "Belum ada tugas untuk kelas ini": "No assignments for this class yet",
    "Kelas": "Class",
    "Riwayat Absensi": "Attendance History",
    "Tanggal": "Date",
    "Status": "Status",
    "Belum ada catatan absensi": "No attendance records yet",
    "Daftar Nilai": "Grade List",
    "Tugas": "Assignment",
    "Skor": "Score",
    "Belum ada nilai": "No grades yet",
    "Logout": "Logout",
}

po = polib.POFile()
po.metadata = {
    'Content-Type': 'text/plain; charset=utf-8',
}

for asli, inggris in terjemahan.items():
    entry = polib.POEntry(msgid=asli, msgstr=inggris)
    po.append(entry)

po.save('locale/en/LC_MESSAGES/django.po')
po.save_as_mofile('locale/en/LC_MESSAGES/django.mo')

print("Selesai! File terjemahan Inggris berhasil dibuat.")
