from django.contrib import admin
from .models import School, SchoolFeature, SchoolImage


class SchoolFeatureInline(admin.TabularInline):
    model = SchoolFeature
    extra = 1


class SchoolImageInline(admin.TabularInline):
    model = SchoolImage
    extra = 1


@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):
    inlines = [SchoolFeatureInline, SchoolImageInline]
