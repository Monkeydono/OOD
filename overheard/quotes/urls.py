from django.urls import path

from . import views

app_name = "quotes"

urlpatterns = [
    path("", views.quote_list, name="list"),
    path("new/", views.quote_create, name="create"),
    path("<int:pk>/upvote/", views.quote_upvote, name="upvote"),
    path("api/quotes/", views.api_quotes, name="api_quotes"),
]
