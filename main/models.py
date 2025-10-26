from django.db import models
from django.utils.text import slugify


class SiteSetting(models.Model):
    """Editable content for the public site (hero, CTAs, etc.).

    Use a single row (id=1). Admins can adjust text/links without code changes.
    """

    hero_title = models.CharField(max_length=200, default="Welcome to AASR\nTechnologies")
    hero_subtitle = models.TextField(
        default=(
            "We are a leading software development company specializing in innovative "
            "solutions for businesses of all sizes. Our expertise in Python, Django, and "
            "modern web technologies helps transform your ideas into reality."
        )
    )

    cta1_label = models.CharField(max_length=60, default="Our Services")
    cta1_url = models.CharField(max_length=200, default="/services/")
    cta2_label = models.CharField(max_length=60, default="View Portfolio")
    cta2_url = models.CharField(max_length=200, default="/portfolio/")
    cta3_label = models.CharField(max_length=60, default="Get in Touch")
    cta3_url = models.CharField(max_length=200, default="/contact/")

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Site Setting"
        verbose_name_plural = "Site Settings"

    def __str__(self) -> str:  # pragma: no cover
        return "Site Settings"


class JobPosting(models.Model):
    EMPLOYMENT_TYPES = (
        ("full_time", "Full-time"),
        ("part_time", "Part-time"),
        ("contract", "Contract"),
        ("internship", "Internship"),
        ("temporary", "Temporary"),
    )

    title = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True, blank=True)
    location = models.CharField(max_length=120, blank=True)
    employment_type = models.CharField(max_length=20, choices=EMPLOYMENT_TYPES, default="full_time")
    description = models.TextField()
    requirements = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("-created_at",)

    def __str__(self) -> str:  # pragma: no cover
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title)[:150]
            slug = base
            i = 1
            while JobPosting.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                i += 1
                slug = f"{base}-{i}"[:170]
            self.slug = slug
        super().save(*args, **kwargs)

