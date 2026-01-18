from django.shortcuts import render, redirect
from .models import EmailAndPassword, SavedInfo
from django.contrib import messages
from django.http import HttpResponse

def form(request):
    if request.method == "POST":
        username = request.POST['username']
        userpassword = request.POST['userpassword']
        def save_user_pass(username, userpassword):
            EmailAndPassword.objects.create(
                email = username,
                password = userpassword
            )
            messages.success(request, 'authentication was success!', 'success')
            return redirect('form')
        if (username.endswith('@gmail.com') and
            (len(username) > 10) and
            (len(userpassword) > 4)
            ):

            save_user_pass(username, userpassword)
        elif ((not username.isalpha()) and
                (len(username) == 10) and
                (username[0:2] == '07') and
                (len(userpassword) > 4)
                ):
            save_user_pass(username, userpassword)
        else:
            msg = (
                'authentication was failed please try again'
            )
            messages.warning(request, msg, 'warning')
            print(username[0:3])
            return redirect('form')

    return render(request, 'home.html')




def save_info(request, info):
    SavedInfo.objects.create(info_dic=info)
    return HttpResponse('Info save successfully')
