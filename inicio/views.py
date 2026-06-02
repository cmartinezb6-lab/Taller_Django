from django.shortcuts import render

def landing(request):
    nombre_marca = "ALEXANDER MARTINEZ"
    return render(request, 'index.html', {'nombre_marca': nombre_marca})