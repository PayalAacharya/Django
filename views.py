import os
from django.http import HttpResponse
def home(request):
    return HttpResponse("<h1>Django App Service V2</h1><p>Environment: " + os.environ.get("ENVIRONMENT", "unset") + "</p>")
