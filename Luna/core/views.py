from django.shortcuts import render

def test (request):
    return render(request, 'core/test.html' )

def pagina(request):
    return render(request, 'core/pagina.html')
