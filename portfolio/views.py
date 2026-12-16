from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import (SiteProfile, SocialLink, Skill, Education, Experience, Project,
                     Certification, Service, Testimonial, ContactMessage)

def home(request):
    context = {
        "profile": SiteProfile.objects.first(),
        "social_links": SocialLink.objects.all(),
        "skills": Skill.objects.all(),
        "education_list": Education.objects.all(),
        "experiences": Experience.objects.all(),
        "projects": Project.objects.prefetch_related("gallery").all(),
        "certifications": Certification.objects.all(),
        "services": Service.objects.all(),
        "testimonials": Testimonial.objects.all(),
    }
    return render(request, "portfolio/home.html", context)

def contact(request):
    if request.method != "POST":
        return redirect("home")
    name = request.POST.get("name", "").strip()
    email = request.POST.get("email", "").strip()
    subject = request.POST.get("subject", "").strip()
    message = request.POST.get("message", "").strip()
    if not all([name, email, message]):
        messages.error(request, "Please complete your name, email and message.")
        return redirect("/#contact")
    ContactMessage.objects.create(name=name, email=email, subject=subject, message=message)
    messages.success(request, "Thank you! Your message has been submitted.")
    return redirect("home")
