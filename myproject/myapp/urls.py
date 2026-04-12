from django.urls import path
from myapp.views import student, addStudent, teacher, addTeacher, stuff, addStuff, management, addManagement, editStudent, deleteStudent

urlpatterns = [
    # path('location/', function_name, name='student'),
    path('', student, name='student'),
    path('addStudent/', addStudent, name='addStudent'),
    path('editStudent/<str:id>/', editStudent, name='editStudent'),
    path('deleteStudent/<str:id>/', deleteStudent, name='deleteStudent'),
    path('teacher/', teacher, name='teacher'),
    path('/addTeacher', addTeacher, name='addTeacher'),
    path('stuff/', stuff, name='stuff'),
    path('addStuff/', addStuff, name='addStuff'),
    path('management/', management, name='management'),
    path('addManagement/', addManagement, name='addManagement')

]