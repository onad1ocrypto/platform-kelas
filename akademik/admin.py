from django.contrib import admin
from .models import Guru, Kelas, Siswa, Absensi, Tugas, Nilai

@admin.register(Guru)
class GuruAdmin(admin.ModelAdmin):
    list_display = ('nama', 'email', 'no_telepon')
    search_fields = ('nama', 'email')


@admin.register(Kelas)
class KelasAdmin(admin.ModelAdmin):
    list_display = ('nama_kelas', 'guru')
    search_fields = ('nama_kelas',)


@admin.register(Siswa)
class SiswaAdmin(admin.ModelAdmin):
    list_display = ('nama', 'nis', 'kelas', 'nama_orang_tua')
    search_fields = ('nama', 'nis')
    list_filter = ('kelas',)


@admin.register(Absensi)
class AbsensiAdmin(admin.ModelAdmin):
    list_display = ('siswa', 'tanggal', 'status')
    list_filter = ('status', 'tanggal')
    search_fields = ('siswa__nama',)


@admin.register(Tugas)
class TugasAdmin(admin.ModelAdmin):
    list_display = ('judul', 'kelas', 'deadline')
    list_filter = ('kelas',)


@admin.register(Nilai)
class NilaiAdmin(admin.ModelAdmin):
    list_display = ('tugas', 'siswa', 'skor')
    list_filter = ('tugas',)
    search_fields = ('siswa__nama',)
