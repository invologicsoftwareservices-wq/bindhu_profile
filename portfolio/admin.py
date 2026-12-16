from django.contrib import admin
from .models import (SiteProfile, SocialLink, Skill, Education, Experience, Project,
                     ProjectImage, Certification, Service, Testimonial, ContactMessage)

admin.site.site_header = "Personal Portfolio Administration"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Manage your portfolio website"

@admin.register(SiteProfile)
class SiteProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "professional_title", "email", "updated_at")
    fieldsets = (
        ("Personal details", {"fields": ("full_name","professional_title","tagline","about","profile_picture","hero_background")}),
        ("Contact details", {"fields": ("email","phone","location","resume")}),
        ("Website counters", {"fields": ("years_experience","projects_completed","clients_count")}),
        ("Footer", {"fields": ("footer_text",)}),
    )

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title","featured","sort_order","created_at")
    list_filter = ("featured",)
    search_fields = ("title","technologies","short_description")
    list_editable = ("featured","sort_order")

class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1

# Add project gallery images directly inside each project record.
ProjectAdmin.inlines = [ProjectImageInline]

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name","email","subject","submitted_at","is_read")
    list_filter = ("is_read","submitted_at")
    search_fields = ("name","email","subject","message")
    list_editable = ("is_read",)
    readonly_fields = ("name","email","subject","message","submitted_at")

for model in (SocialLink, Skill, Education, Experience, Certification, Service, Testimonial):
    admin.site.register(model)
