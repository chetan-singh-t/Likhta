from django.urls import path
from . import views

urlpatterns = [
   path('', views.home, name='home'),
   path('PostCreate/',views.PostCreate, name='PostCreate'),
   path('<int:Post_id>/PostEdit/',views.PostEdit, name='PostEdit'),
   path('<int:Post_id>/PostDelete/',views.PostDelete, name='PostDelete'),
   path('PostDetail/<int:Post_id>/',views.PostDetail, name='PostDetail'),
   path('PostDetail/<int:Post_id>/like_post/',views.like_post,name='like_post'),
   path('PostDetail/<int:Post_id>/comment/',views.comment,name='comment'),
   path('PostDetail/<int:Post_id>/comment_like/',views.comment_like,name='comment_like'),
   path('PostDetail/<int:Post_id>/comment_delete/',views.comment_delete,name='comment_delete'),
   path('accounts/register/',views.register,name='register'),
]