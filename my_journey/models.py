from django.db import models

# Create your models here.
class Komponen(models.Model):
    nama = models.CharField(max_length=100)
    fungsi = models.TextField()

    def __str__(self):
        return self.nama

class Pengalaman(models.Model):
    KATEGORI_CHOICES = [
        ('Akademik', 'Akademik (Praktikum, Tugas Besar)'),
        ('Organisasi', 'Organisasi (Himpunan, Kepanitiaan)'),
        ('Proyek', 'Proyek Pribadi/Tim'),
        ('Lainnya', 'Momen Berkesan Lainnya'),
    ]

    judul = models.CharField(max_length=200)
    kategori = models.CharField(max_length=20, choices=KATEGORI_CHOICES, default='Akademik')
    deskripsi = models.TextField()
    tanggal = models.DateField(null=True, blank=True)
    foto = models.ImageField(upload_to='momen_tele/', null=True, blank=True) # Untuk gambar momen

    def __str__(self):
        return self.judul

    class Meta:
        ordering = ['-tanggal'] # Urutkan dari yang terbaru