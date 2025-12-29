from django.shortcuts import render,redirect
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.models import User

# Create your views here.
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request,username=username,password=password)# by hard
        if user:
            login(request,user)# by hard
            return redirect('list_tasks')
        else:
            error = 'invalid username or password'
            return render(request,'accounts/login.html',{'error':error})
    return render(request,'accounts/login.html')

def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        cpassword = request.POST.get('cpassword')
        
        if password == cpassword:# by hard
            try:
                User.objects.create_user(username=username,password=password)# by hard
                return redirect('login_view')
            except:
                error='username is already taken'
                return render(request,'accounts/signup.html',{'error':error})
        else:
            error="password doesn't matched"
            return render(request,'accounts/signup.html',{'error':error})
    return render(request,'accounts/signup.html')

def logout_view(request):
    logout(request)# by hard
    return redirect('login_view')