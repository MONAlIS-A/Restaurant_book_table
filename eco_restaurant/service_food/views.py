from django.shortcuts import render
from . models import CategoryList, Items,AboutUs,Feedback,BookTable

# Create your views here.
def Home(request):
    items = Items.objects.all()
    list = CategoryList.objects.all()
    review = Feedback.objects.all()
    data = AboutUs.objects.all()
    return render(request, 'service_food/index.html', {'items': items , 'list':list, 'review':review,'data':data})

def Menu(request):
    items = Items.objects.all()
    list = CategoryList.objects.all()
    return render(request, 'service_food/menu.html' ,{'items': items , 'list':list})

def About(request):
    data = AboutUs.objects.all()
    return render(request, 'service_food/about.html', {'data':data})

def book(request):
    if request.method=="POST":
        name = request.POST.get('user_name')
        phone_number = request.POST.get('phone_number')
        email = request.POST.get('user_email')
        total_person =request.POST.get('total_person')
        booking_date = request.POST.get('booking_date')

        if name !='' and phone_number !='' and email != '' and  total_person !=0 and booking_date !='':
            data = BookTable(Name= name , Phone_number= phone_number,  Email=email, Total_person= total_person,  Booking_date= booking_date)
            data.save()

    return render(request, 'service_food/book.html')

def FeedBack(request):
    if request.method=='POST':
        name = request.POST.get('User_name')
        description = request.POST.get('Description')
        rating = request.POST.get('rating')
        image =request.POST.get('image')
        if name !='' and description !='' and rating != 0 and image !='':
            data = Feedback(User_name=name , Description =description, Rating=rating, Image =image)
            data.save()
    return render(request, 'service_food/feedback.html')
