from django.urls import path
from .views import upload_pdf,greet

urlpatterns = [
    path("upload-pdf/", upload_pdf),
    path("greet/", greet),
]