from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ProfilePictureForm
from .models import Profile


def get_profile():
    profile, _ = Profile.objects.get_or_create(
        pk=1,
        defaults={
            "full_name": "Karl Oabel",
            "bio": "you can do everything i do, but you're not me",
            "works_at": "CHOWKING",
            "studied_at": "Dalubhasaan ng lungsod ng lucena",
            "lives_in": "Philippines",
        },
    )
    return profile


def profile_page(request):
    profile = get_profile()

    if request.method == "POST":
        form = ProfilePictureForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile picture updated.")
            return redirect("profile")
        messages.error(request, "Upload failed. " + " ".join(form.errors.get("profile_picture", [])))
    else:
        form = ProfilePictureForm(instance=profile)

    posts = [
        {"text": "Natapos din sa wakas", "time": "2 hrs", "likes": 24, "comments": 6},
        {"text": "Next 1.", "time": "Yesterday", "likes": 41, "comments": 9},
        {"text": "Arat mag debug", "time": "3 days ago", "likes": 18, "comments": 12},
    ]
    friends = ["Maria S.", "John D.", "Angela R.", "Mark T.", "Kristine L.", "Paolo V."]

    return render(
        request,
        "profiles/profile.html",
        {"profile": profile, "form": form, "posts": posts, "friends": friends},
    )
