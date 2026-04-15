
import json
from django.http import JsonResponse
from .models import Prompt
import redis

r = redis.Redis(host='redis', port=6379, db=0)

def prompts_list(request):
    if request.method == "GET":
        return JsonResponse(list(Prompt.objects.values()), safe=False)

    if request.method == "POST":
        data = json.loads(request.body)
        p = Prompt.objects.create(
            title=data["title"],
            content=data["content"],
            complexity=data["complexity"]
        )
        return JsonResponse({"id": p.id})

def prompt_detail(request, id):
    p = Prompt.objects.get(id=id)
    key = f"views:{id}"
    r.incr(key)
    views = int(r.get(key) or 0)

    return JsonResponse({
        "id": p.id,
        "title": p.title,
        "content": p.content,
        "complexity": p.complexity,
        "view_count": views
    })
