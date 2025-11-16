from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path


def health_check(request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("api/", include("api.urls")),
    path("health/", health_check),
    path("admin/", admin.site.urls),
]
