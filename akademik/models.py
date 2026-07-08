from django.db import models

class Guru(models.Model):
    nama = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    no_telepon = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.nama


class Kelas(models.Model):
    nama_kelas = models.CharField(max_length=50)
    guru = models.ForeignKey(Guru, on_delete=models.SET_NULL, null=True, related_name='kelas_diampu')

    def __str__(self):
        return self.nama_kelas


class Siswa(models.Model):
    nama = models.CharField(max_length=100)
    nis = models.CharField(max_length=20, unique=True, verbose_name="NIS")
    kelas = models.ForeignKey(Kelas, on_delete=models.SET_NULL, null=True, related_name='siswa_kelas')
    nama_orang_tua = models.CharField(max_length=100, blank=True)
    email_orang_tua = models.EmailField(blank=True)

    def __str__(self):
        return f"{self.nama} ({self.nis})"


class Absensi(models.Model):
    STATUS_CHOICES = [
        ('hadir', 'Hadir'),
        ('sakit', 'Sakit'),
        ('izin', 'Izin'),
        ('alpha', 'Alpha'),
    ]
    siswa = models.ForeignKey(Siswa, on_delete=models.CASCADE, related_name='absensi_siswa')
    tanggal = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='hadir')

    class Meta:
        unique_together = ('siswa', 'tanggal')

    def __str__(self):
        return f"{self.siswa.nama} - {self.tanggal} - {self.status}"


class Tugas(models.Model):
    kelas = models.ForeignKey(Kelas, on_delete=models.CASCADE, related_name='tugas_kelas')
    judul = models.CharField(max_length=200)
    deskripsi = models.TextField(blank=True)
    deadline = models.DateTimeField()
    dibuat_pada = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.judul


class Nilai(models.Model):
    tugas = models.ForeignKey(Tugas, on_delete=models.CASCADE, related_name='nilai_tugas')
    siswa = models.ForeignKey(Siswa, on_delete=models.CASCADE, related_name='nilai_siswa')
    skor = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    catatan = models.TextField(blank=True)

    class Meta:
        unique_together = ('tugas', 'siswa')

    def __str__(self):
        return f"{self.siswa.nama} - {self.tugas.judul}: {self.skor}"
