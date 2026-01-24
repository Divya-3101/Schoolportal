from django.contrib import admin
from .models import Student, Classroom

# Register your models here.
# admin.site.register(Classroom)
# admin.site.register(Student)

@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display=('name','section')


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display=('name','age','classroom')

