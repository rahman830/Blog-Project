from django.shortcuts import render,HttpResponse


list = [
    {
        'name':"rahman",
        'age': 20
    },

    {
        'name':"alif",
        'age': 30
    },

    {
        'name':"rahim",
        'age': 40
    },

]


def Home(request):
    return render(request, "blog/Home.html", {"list": list})

def About(request):
    return render(request,"blog/about.html",{})