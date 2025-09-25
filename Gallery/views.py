# Gallery/views.py
import os
import uuid
import base64
import requests
from django.shortcuts import render, redirect
from django.core.files.base import ContentFile
from django.conf import settings
from dotenv import load_dotenv
from .models import Artwork

load_dotenv()

HF_API_KEY = os.getenv("HF_API_KEY")
IMAGE_MODEL = os.getenv("HF_IMAGE_MODEL", "black-forest-labs/FLUX.1-schnell")

HEADERS = {"Authorization": f"Bearer {HF_API_KEY}"}

def hf_post_model(model_id, payload, timeout=120):
    url = f"https://api-inference.huggingface.co/models/{model_id}"
    r = requests.post(url, headers=HEADERS, json=payload, timeout=timeout)
    return r

def generate_image_bytes(prompt):
    r = hf_post_model(IMAGE_MODEL, {"inputs": prompt})
    if r.status_code != 200:
        print("Image API error:", r.status_code, r.text)
        return None

    ct = r.headers.get("content-type", "")
    # si bytes image direct
    if "image" in ct or "octet-stream" in ct:
        return r.content

    # sinon essayer parse JSON -> base64
    try:
        j = r.json()
        # pattern courant : {'image_base64': '...'}
        if isinstance(j, dict) and j.get("image_base64"):
            return base64.b64decode(j["image_base64"])
        # ou [{'generated_text': '...'}] pour texte — ici on ignore
    except Exception as e:
        print("Image parse error:", e)
    return None



def generate_art(request):
    if request.method == "POST":
        prompt = request.POST.get("prompt", "").strip()

        if not prompt:
            return render(request, "Gallery/generate.html", {"error_msg": "Please enter a prompt."})

        # Create DB entry
        art = Artwork(prompt=prompt)
        art.save()

        # Generate image
        image_bytes = generate_image_bytes(prompt)
        if image_bytes:
            filename = f"{uuid.uuid4().hex}.png"
            art.image.save(filename, ContentFile(image_bytes), save=False)
            art.save()
            return redirect("generate_art")  # Avoid repost
        else:
            print("No image bytes returned for prompt:", prompt)
            return render(request, "Gallery/generate.html", {
                "error_msg": "Failed to generate image. Please try again.",
                "artworks": Artwork.objects.all().order_by("-created_at")
            })

    # GET
    artworks = Artwork.objects.all().order_by("-created_at")
    return render(request, "Gallery/generate.html", {"artworks": artworks})
