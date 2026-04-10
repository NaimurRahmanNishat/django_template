from django.contrib import admin
from myapp.models import studentModel, teacherModel, StuffModel, ManagementModel

# Register your models here.
admin.site.register(studentModel)
admin.site.register(teacherModel)
admin.site.register(StuffModel)
admin.site.register(ManagementModel)
