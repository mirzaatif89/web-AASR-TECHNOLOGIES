from django.contrib import admin
from .models import SiteSetting, JobPosting


@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Hero", {
            "fields": ("hero_title", "hero_subtitle")
        }),
        ("Calls to Action", {
            "fields": ("cta1_label", "cta1_url", "cta2_label", "cta2_url", "cta3_label", "cta3_url")
        }),
        ("Meta", {
            "fields": ("updated_at",),
        }),
    )
    readonly_fields = ("updated_at",)


@admin.register(JobPosting)
class JobPostingAdmin(admin.ModelAdmin):
    list_display = ("title", "employment_type", "location", "is_active", "created_at")
    list_filter = ("employment_type", "is_active", "created_at")
    search_fields = ("title", "location", "description", "requirements")
    prepopulated_fields = {"slug": ("title",)}

