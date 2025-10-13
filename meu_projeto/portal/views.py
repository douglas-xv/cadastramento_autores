from django.shortcuts import redirect, render
from portal.models import Autor, Livro 
from portal.forms import AutorForm

def home(request):
    return render(request, 'portal/home.html')

def autor(request):
     autores = Autor.objects.all()
     context = {'autores': autores}
     return render(request, 'portal/autor.html', context)
def autor_add(request):
     form = AutorForm(request.POST or None)

     if request.POST:
          if form.is_valid():
               form.save()
               return redirect('autor')

     context = {
          'form': form
     }
     return render(request, 'portal/autor_add.html', context)

def autor_edit(request, autor_pk):
     autor = Autor.objects.get(pk=autor_pk)
     form = AutorForm(request.POST or None, instance=autor)
     
     if request.POST:
          if form.is_valid():
               form.save()
               return redirect('autor')

     context = {
          'form': form,
          'autor': autor
     }
     return render(request, 'portal/autor_edit.html', context)

def autor_delete(request, autor_pk):
     autor = Autor.objects.get(pk=autor_pk)
     autor.delete()
     return redirect('autor')

def dashboard(request):
     return render(request, 'portal/dashboard.html')

def editora(request):
     return render(request, 'portal/editora.html')

def formato(request):
     return render(request, 'portal/formato.html')

def livro(request):
    livros = Livro.objects.all()
    context = {'livros': livros}
    return render(request, 'portal/livro.html', context)
    