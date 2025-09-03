from django.http import HttpResponse


def add_numbers(a, b):
    """Simple function to add two numbers."""
    return a + b


def hello(request):
    """Simple view that returns a hello message."""
    return HttpResponse("Hello, Django!")