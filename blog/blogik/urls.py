from django.urls import path
from . import views

app_name = 'blogik'  # ← namespace

urlpatterns = [
    # представление поста
    #path('', views.post_list, name='post_list'),
    path('',views.PostListView.as_view(), name='post_list'),
    path('<int:year>/<int:month>/<int:day>/<slug:post_slug>/',
         views.post_detail,
         name='post_detail'),
    path('who/',views.who_post,
         name='who_post'),
    path('<int:post_id>/share/', views.post_share, name='post_share'),

]

