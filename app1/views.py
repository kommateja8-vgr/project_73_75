from django.shortcuts import render,redirect

# Create your views here.
from app1.models import Student
from app1.forms import Student_form

from app1.forms import Student_delete_form

from django.http import HttpResponse
# CREATE + READ 

def student_list(request):
    data = Student.objects.all()
    form= Student_form()

    if request.method =="POST":
        form = Student_form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home_page')
        
    return render(request,'student_list.html',{'data': data,'form': form})

# UPDATE
 
def student_update(request,id):
    student=Student.objects.get(id=id )
    # student=get_object_or_404(Student,id=id)
    form = Student_form(instance=student)

    if request.method == 'POST':
        form = Student_form(request.POST,instance=student)
        if form.is_valid():
            form.save()
            return redirect('home_page')
    return render(request,'student_update.html',{'form':form})


def student_delete(request,id):

    def_username='teja'
    def_password = 'teja'

    std= Student.objects.get(id=id)

    del_form=Student_delete_form()
    
    if request.method =='POST':
        del_form=Student_delete_form(request.POST)
        if del_form.is_valid():
            user=del_form.cleaned_data['user_name']
            password=del_form.cleaned_data['user_password']
            
            if user == def_username and password == def_password:
                std.delete()
                return redirect('home_page')
            else:
                return HttpResponse('<p>INVALID NAME/PASSWORD AND NOT ELIGIBLE FOR THIS OPERATION</p><br><br><a href="/">home_page</a>')
                
            


    return render(request,'student_delete.html',{'del_form': del_form})