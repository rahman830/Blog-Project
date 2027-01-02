from django.shortcuts import render
from django.views.generic.base import TemplateView
from .models import Blog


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


class HomeView(TemplateView):
    template_name = 'blog/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data()
        context['data'] = Blog.objects.all()
        return context




def About(request):
    return render(request,"blog/about.html",{})