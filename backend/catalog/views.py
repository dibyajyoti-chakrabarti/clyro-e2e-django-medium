import json

from django.http import JsonResponse

from .models import Product


def health(request):
    return JsonResponse({"status": "ok"})


def products(request):
    if request.method == "POST":
        body = json.loads(request.body or "{}")
        p = Product.objects.create(name=body.get("name", ""), price_cents=body.get("price_cents", 0))
        return JsonResponse({"id": p.id, "name": p.name, "price_cents": p.price_cents}, status=201)
    return JsonResponse(
        [{"id": p.id, "name": p.name, "price_cents": p.price_cents} for p in Product.objects.all()],
        safe=False,
    )
