from django.contrib import admin
from django.urls import path
from todoapp import views # todoappのviewsを読み込む

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'), # トップページ
    path('delete/<int:todo_id>/', views.delete_todo, name='delete_todo'),
    path('detail/<int:todo_id>/', views.todo_detail, name='todo_detail'),
    path('toggle/<int:todo_id>/', views.toggle_todo, name='toggle_todo'), # 削除機能
]