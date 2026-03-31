from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Skill, Project, Experience
from .forms import ContactForm

def home(request):
    skills = Skill.objects.all()
    featured_projects = Project.objects.filter(featured=True)[:3]
    experiences = Experience.objects.all()[:3]
    return render(request, 'portfolio/home.html', {
        'skills': skills,
        'featured_projects': featured_projects,
        'experiences': experiences,
    })

def projects(request):
    all_projects = Project.objects.all()
    return render(request, 'portfolio/projects.html', {'projects': all_projects})

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Message sent! I will get back to you soon.')
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'portfolio/contact.html', {'form': form})

def about(request):
    experiences = Experience.objects.all()
    return render(request, 'portfolio/about.html', {'experiences': experiences})
