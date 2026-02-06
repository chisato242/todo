import requests 
from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo

from linebot import LineBotApi
from linebot.models import TextSendMessage

def send_line_notification(request):
    # 先ほどメモした値をここに貼り付け
    LINE_CHANNEL_ACCESS_TOKEN = '@066ibfms'
    YOUR_USER_ID = '2004842086'

    line_bot_api = LineBotApi(LINE_CHANNEL_ACCESS_TOKEN)

    # 未完了タスクの取得
    undone_tasks = Todo.objects.filter(completed=False)
    
    if undone_tasks.exists():
        task_list = "\n".join([f"・{t.title}" for t in undone_tasks])
        message = f"【残りのタスク通知】\n現在 {undone_tasks.count()} 件のタスクが残っています！\n\n{task_list}"
    else:
        message = "すべてのタスクが完了しています！お疲れ様です 🎉"

    # メッセージの送信
    try:
        line_bot_api.push_message(YOUR_USER_ID, TextSendMessage(text=message))
    except Exception as e:
        print(f"エラーが発生しました: {e}")

    return redirect('index')

def todo_detail(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    
    # --- 動物画像APIからデータを取得 ---
    animal_url = "https://dog.ceo/api/breeds/image/random" # 犬画像API
    animal_image_url = None
    try:
        response = requests.get(animal_url, timeout=3)
        data = response.json()
        animal_image_url = data.get('message') # APIから画像URLを取り出す
    except:
        pass # ネットエラー時は画像なしで進める
    # ------------------------------

    if request.method == 'POST':
        new_title = request.POST.get('title')
        if new_title:
            todo.title = new_title
            todo.save()
            return redirect('index')
            
    # contextに animal_image_url を追加してテンプレートに渡す
    return render(request, 'todo_detail.html', {
        'todo': todo,
        'animal_image_url': animal_image_url
    })

def index(request):
    if request.method == 'POST':
        # フォームから送られたデータで新しいTodoを作る
        title = request.POST.get('title')
        if title:
            Todo.objects.create(title=title)
        return redirect('index')
    
    todos = Todo.objects.all() # すべてのTodoを取得

    total_count = todos.count()
    completed_count = todos.filter(completed=True).count()
    
    progress = 0
    if total_count > 0:
        # 小数点以下を切り捨てて整数にする
        progress = int((completed_count / total_count) * 100)

    return render(request, 'todo_list.html', {
        'todos': todos,
        'progress': progress,  # テンプレートに渡す
    })

def delete_todo(request, todo_id):
    todo = Todo.objects.get(id=todo_id)
    todo.delete()
    return redirect('index')

def toggle_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    todo.completed = not todo.completed  # TrueならFalseに、FalseならTrueに反転
    todo.save()
    return redirect('index')

# todoapp/views.py