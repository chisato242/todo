from django.db import models
from requests import delete  # ← 追加

class Todo(models.Model):
    # ユーザーを紐付け。ユーザーが削除されたらそのタスクも消える(CASCADE)
    title = models.CharField(max_length=200)
    # ...
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title