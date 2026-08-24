from django.http import HttpResponse,HttpResponseRedirect
from django.shortcuts import render,redirect
    

def home_view(request):
    # data={
    #     'Name':"AK Deep Knowledge",
    #     'Note': "Welcome To AK Deep Knowledge"
    # }

    # return render(request, "index.html",data)
    return render(request, "index.html")

def about_us(request):
    return render(request, "about.html")

def categories(request):
    return render(request,'categories.html')

def blogs(request):
    return render(request,'blogs.html')

def submit(request):
    
    if request.method=="GET":
        output = request.GET.get('output')
        
    return render(request,'submit.html',{'output':output})

def add(request):
    adds=0
    try:
        # Method 1
        # num1= int(request.POST['num1'])
        # num2= int(request.POST['num2'])
        
        # Method 2
        num1= int(request.POST.get('num1'))
        num2= int(request.POST.get('num2'))
        
        adds= num1+num2
        print(f'solved {adds}')
        
        url = '/submit/?output={}'.format(adds)
                
        # return HttpResponseRedirect(url) #  HttpResponseRedirect ye url ko redirect krdeta hai jese ke /submit/
        return redirect(url)
        
    except:
        print("Calculation Faild")
        
    return render(request,'add.html',{'Res':adds})

def form(request):
    data={}
    try:
        Name= request.GET.get('name')
        Email= request.GET.get('email')
        
        # Name= request.GET['name']
        # email= request.GET['email']
        print(f'User Name: {Name}\nUser Email: {Email}')
        
        data={
            "Names":Name,
            "Emails":Email       
        }
    except:
        print("Sending Faild")

    return render(request,'userform.html',data)

def dynamic_routs(request,postid):
    return HttpResponse(f"Blog post name {postid}")

def services(request):
    my={
        "Services":"ABC",
        "Id":["12312","2131",'1231'],
        'Student_details':[
            {"Name":"Arsalan Khatri","Phone":21312319236},
            {"Name":"Hasaan","Phone":96315419287}            
        ],
        'numbers':[1,2,3,4,5,6,7,8,9,0]
    }
    return render(request,'services.html',my)
