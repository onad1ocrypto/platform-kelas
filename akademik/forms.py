from django import forms
from .models import Siswa, Tugas, Absensi, Nilai

class SiswaForm(forms.ModelForm):
    class Meta:
        model = Siswa
        fields = ['nama', 'nis', 'nama_orang_tua', 'email_orang_tua']
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama lengkap siswa'}),
            'nis': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nomor Induk Siswa'}),
            'nama_orang_tua': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama orang tua (opsional)'}),
            'email_orang_tua': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email orang tua (opsional)'}),
        }


class TugasForm(forms.ModelForm):
    class Meta:
        model = Tugas
        fields = ['judul', 'deskripsi', 'deadline']
        widgets = {
            'judul': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Judul tugas'}),
            'deskripsi': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Detail soal / instruksi tugas'}),
            'deadline': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}, format='%Y-%m-%dT%H:%M'),
        }


class AbsensiForm(forms.ModelForm):
    class Meta:
        model = Absensi
        fields = ['tanggal', 'status']
        widgets = {
            'tanggal': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }


class NilaiForm(forms.ModelForm):
    class Meta:
        model = Nilai
        fields = ['tugas', 'skor', 'catatan']
        widgets = {
            'tugas': forms.Select(attrs={'class': 'form-select'}),
            'skor': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': '0 - 100'}),
            'catatan': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Catatan (opsional)'}),
        }

    def __init__(self, *args, **kwargs):
        kelas = kwargs.pop('kelas', None)
        super().__init__(*args, **kwargs)
        if kelas:
            self.fields['tugas'].queryset = Tugas.objects.filter(kelas=kelas)
