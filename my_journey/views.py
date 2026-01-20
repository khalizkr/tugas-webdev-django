from django.shortcuts import render
from .models import Komponen
from .models import Pengalaman

# Create your views here.

def home(request):
    semua_pengalaman = Pengalaman.objects.all()
    # Untuk foto momen berkesan, ambil satu foto saja atau yang paling baru
    momen_foto = Pengalaman.objects.filter(kategori='Lainnya', foto__isnull=False).first()
    
    context = {
        'pengalaman_list': semua_pengalaman,
        'momen_foto': momen_foto,
    }
    return render(request, 'my_journey/home.html', context)