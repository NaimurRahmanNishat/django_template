from django.shortcuts import render, redirect
from myapp.models import ManagementModel, StuffModel, studentModel, teacherModel

# read student
def student(request):
  student = studentModel.objects.all()

  studentDictionary = {
    'studentData' : student
  }
  return render(request, 'studentPage.html', studentDictionary)


# add student 
def addStudent(request):
  if request.method == 'POST':
    sname= request.POST.get('name')
    semail= request.POST.get('email')
    sdepartment= request.POST.get('department')
    saddress= request.POST.get('address')

    student=studentModel(
      name = sname,
      email = semail, 
      department = sdepartment,
      address = saddress,
    )
    student.save()
    return redirect('student')
  return render (request, 'addStudent.html')


# edit student
def editStudent(request, id):
  studentData = studentModel.objects.filter(id=id).first()
  if not studentData:
    return redirect('student')
  
  if request.method == 'POST':
    studentData.name = request.POST.get('name')
    studentData.email = request.POST.get('email')
    studentData.department = request.POST.get('department')
    studentData.address = request.POST.get('address')
    studentData.save()
    return redirect('student')
  
  studentDict = {
    'studentData': studentData
  }
  return render (request, 'editStudent.html', studentDict)


# delete student
def deleteStudent(request, id):
  studentData = studentModel.objects.filter(id=id).first()
  if studentData:
    studentData.delete()
  return redirect('student')


# read teacher
def teacher(request):
  teacher = teacherModel.objects.all()

  teacherDictionary = {
    'teacherData' : teacher
  }
  return render(request, 'teacherPage.html', teacherDictionary)


# add teacher
def addTeacher(request):
  if request.method == 'POST':
    tname = request.POST.get('name')
    temail = request.POST.get('email')
    tfaculty = request.POST.get('faculty')
    taddress = request.POST.get('address')

    teacher = teacherModel (
      name = tname,
      email = temail,
      faculty = tfaculty,
      address = taddress
    )
    teacher.save()
    return redirect('teacher')
  return render (request, 'addTeacher.html')


# read stuff
def stuff(request):
  stuff = StuffModel.objects.all()

  stuffDictonary = {
    'stuffData' : stuff
  }
  return render(request, 'stuffPage.html', stuffDictonary)


# add stuff
def addStuff(request):
  if request.method == 'POST':
    sname= request.POST.get('name')
    semail= request.POST.get('email')
    sdepartment= request.POST.get('department')
    saddress= request.POST.get('address')

    stuff = StuffModel (
      name = sname,
      email = semail,
      department = sdepartment,
      address = saddress
    )
    stuff.save()
    return redirect('stuff')
  return render (request, 'addStuff.html')



# read stuff
def management(request):
  management = ManagementModel.objects.all()

  managementDictonary = {
    'managementData' : management
  }
  return render(request, 'managementPage.html', managementDictonary)


# add stuff
def addManagement(request):
  if request.method == 'POST':
    mname= request.POST.get('name')
    memail= request.POST.get('email')
    mposition= request.POST.get('position')
    mdepartment= request.POST.get('department')

    managements = ManagementModel (
      name = mname,
      email = memail,
      position = mposition,
      department = mdepartment
    )
    managements.save()
    return redirect('management')
  return render (request, 'addManagement.html')

