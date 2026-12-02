from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Profile, Education, Skill, Project, Experience
from .forms import ContactForm

def home(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Pesan berhasil dikirim. Terima kasih!')
            return redirect('/#contact')
    else:
        form = ContactForm()

    context = {
        'profile': Profile.objects.first(),
        'educations': Education.objects.all(),
        'skills': Skill.objects.all(),
        'projects': Project.objects.all(),
        'experiences': Experience.objects.all(),
        'form': form,
    }
    return render(request, 'portfolio/index.html', context)