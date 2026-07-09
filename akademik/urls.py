from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.daftar_kelas, name='daftar_kelas'),

    path('kelas/<int:kelas_id>/', views.detail_kelas, name='detail_kelas'),
    path('kelas/<int:kelas_id>/tambah-siswa/', views.tambah_siswa, name='tambah_siswa'),
    path('kelas/<int:kelas_id>/tambah-tugas/', views.tambah_tugas, name='tambah_tugas'),
    path('kelas/<int:kelas_id>/export-excel/', views.export_nilai_excel, name='export_nilai_excel'),
    path('kelas/<int:kelas_id>/export-pdf/', views.export_nilai_pdf, name='export_nilai_pdf'),

    path('siswa/<int:siswa_id>/', views.detail_siswa, name='detail_siswa'),
    path('siswa/<int:siswa_id>/edit/', views.edit_siswa, name='edit_siswa'),
    path('siswa/<int:siswa_id>/hapus/', views.hapus_siswa, name='hapus_siswa'),
    path('siswa/<int:siswa_id>/catat-absensi/', views.catat_absensi, name='catat_absensi'),
    path('siswa/<int:siswa_id>/input-nilai/', views.input_nilai, name='input_nilai'),

    path('tugas/<int:tugas_id>/edit/', views.edit_tugas, name='edit_tugas'),
    path('tugas/<int:tugas_id>/hapus/', views.hapus_tugas, name='hapus_tugas'),

    path('absensi/<int:absensi_id>/edit/', views.edit_absensi, name='edit_absensi'),
    path('absensi/<int:absensi_id>/hapus/', views.hapus_absensi, name='hapus_absensi'),

    path('nilai/<int:nilai_id>/edit/', views.edit_nilai, name='edit_nilai'),
    path('nilai/<int:nilai_id>/hapus/', views.hapus_nilai, name='hapus_nilai'),
]
