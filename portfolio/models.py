from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class SiteProfile(models.Model):
    full_name = models.CharField(max_length=120, default="Your Name")
    professional_title = models.CharField(max_length=180, default="Your Professional Title")
    tagline = models.CharField(max_length=220, blank=True, help_text="Short headline shown in the hero section.")
    about = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to="profile/", blank=True, null=True)
    hero_background = models.ImageField(upload_to="profile/", blank=True, null=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    location = models.CharField(max_length=160, blank=True)
    resume = models.FileField(upload_to="resume/", blank=True, null=True)
    years_experience = models.PositiveIntegerField(default=0)
    projects_completed = models.PositiveIntegerField(default=0)
    clients_count = models.PositiveIntegerField(default=0)
    footer_text = models.CharField(max_length=200, blank=True, default="© Your Name. All rights reserved.")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Website profile"
        verbose_name_plural = "Website profile"

    def __str__(self):
        return self.full_name

    def save(self, *args, **kwargs):
        if not self.pk and SiteProfile.objects.exists():
            raise ValueError("Only one Website profile is allowed. Edit the existing profile.")
        super().save(*args, **kwargs)

class SocialLink(models.Model):
    PLATFORM_CHOICES = [("LinkedIn","LinkedIn"),("GitHub","GitHub"),("Instagram","Instagram"),
                        ("Facebook","Facebook"),("YouTube","YouTube"),("X","X"),("Website","Website")]
    platform = models.CharField(max_length=30, choices=PLATFORM_CHOICES)
    url = models.URLField()
    sort_order = models.PositiveIntegerField(default=0)
    def __str__(self): return self.platform
    class Meta: ordering = ["sort_order", "platform"]

class Skill(models.Model):
    name = models.CharField(max_length=80)
    category = models.CharField(max_length=80, blank=True, help_text="Example: Programming, Frameworks, Tools")
    proficiency = models.PositiveIntegerField(default=80, validators=[MinValueValidator(0), MaxValueValidator(100)])
    sort_order = models.PositiveIntegerField(default=0)
    def __str__(self): return self.name
    class Meta: ordering = ["sort_order", "name"]

class Education(models.Model):
    qualification = models.CharField(max_length=160)
    institution = models.CharField(max_length=180)
    start_year = models.CharField(max_length=20, blank=True)
    end_year = models.CharField(max_length=20, blank=True)
    description = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    def __str__(self): return f"{self.qualification} - {self.institution}"
    class Meta: ordering = ["sort_order", "-end_year"]

class Experience(models.Model):
    role = models.CharField(max_length=160)
    organization = models.CharField(max_length=180)
    location = models.CharField(max_length=120, blank=True)
    start_date = models.CharField(max_length=30, help_text="Example: Jan 2022")
    end_date = models.CharField(max_length=30, blank=True, help_text="Use Present for current role.")
    is_current = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    def __str__(self): return f"{self.role} - {self.organization}"
    class Meta: ordering = ["sort_order", "-id"]

class Project(models.Model):
    title = models.CharField(max_length=160)
    short_description = models.CharField(max_length=260)
    description = models.TextField(blank=True)
    cover_image = models.ImageField(upload_to="projects/covers/", blank=True, null=True)
    technologies = models.CharField(max_length=250, blank=True, help_text="Comma-separated technologies.")
    project_url = models.URLField(blank=True)
    source_code_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title
    class Meta: ordering = ["sort_order", "-featured", "-created_at"]

class ProjectImage(models.Model):
    project = models.ForeignKey(Project, related_name="gallery", on_delete=models.CASCADE)
    image = models.ImageField(upload_to="projects/gallery/")
    caption = models.CharField(max_length=180, blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    def __str__(self): return f"{self.project.title} image"
    class Meta: ordering = ["sort_order", "id"]

class Certification(models.Model):
    name = models.CharField(max_length=180)
    issuer = models.CharField(max_length=160, blank=True)
    issue_date = models.CharField(max_length=40, blank=True)
    credential_url = models.URLField(blank=True)
    certificate_image = models.ImageField(upload_to="certifications/", blank=True, null=True)
    def __str__(self): return self.name
    class Meta: ordering = ["-id"]

class Service(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    icon_class = models.CharField(max_length=80, blank=True, default="bi bi-code-slash",
                                  help_text="Bootstrap icon class, e.g. bi bi-code-slash")
    sort_order = models.PositiveIntegerField(default=0)
    def __str__(self): return self.title
    class Meta: ordering = ["sort_order", "title"]

class Testimonial(models.Model):
    person_name = models.CharField(max_length=120)
    designation = models.CharField(max_length=160, blank=True)
    message = models.TextField()
    photo = models.ImageField(upload_to="testimonials/", blank=True, null=True)
    sort_order = models.PositiveIntegerField(default=0)
    def __str__(self): return self.person_name
    class Meta: ordering = ["sort_order", "person_name"]

class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=180, blank=True)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    def __str__(self): return f"{self.name} - {self.subject or 'Contact'}"
    class Meta: ordering = ["-submitted_at"]
