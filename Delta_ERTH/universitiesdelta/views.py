from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactMessage


def index(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        messages.success(request, 'تم إرسال رسالتك بنجاح')
        return redirect('home')

    return render(request, 'universities/index.html')


def delta_view(request):
    return render(request, 'universities/delta-university.html')


def sphinx_view(request):
    return render(request, 'universities/sphinx-university.html')


def nile_view(request):
    return render(request, 'universities/nile-valley.html')
