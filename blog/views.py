from django.shortcuts import render
def index(request):
    return render(request, 'blog/index.html')
def author(request):
    return render(request, 'blog/author.html')
