from django.shortcuts import render,redirect

# Create your views here.
from django.contrib.auth.models import User

from . models import Profile
from .decorators import login_required_custom

from quiz.models import Week,QuizResult


def about(request):
     return render(
        request,
        "about.html"
        
    )

@login_required_custom
def home(request):

    print("USER:", request.user)
    print("AUTH:", request.user.is_authenticated)

    weeks = Week.objects.all()

    results = QuizResult.objects.filter(
        user=request.user
    )

    return render(
        request,
        "home.html",
        {
            "weeks": weeks,
            "results": results
        }
    )


def register(request):
    if request.user.is_authenticated:
        return redirect("profile")
    
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        instagram = request.POST.get("instagram")

        if User.objects.filter(
            username = username

        ).exists():
            
            return render(
                request,
                "register.html",{
                    "error":"User already exits"
                }

            )
        
        if Profile.objects.filter(
            instagram_username= instagram
        ).exists():
            return render(request,"register.html",{"error":" User Already exists"})   
        
        user = User.objects.create_user(
            username = username,
            email = email,
            password=password        
        )

        Profile.objects.create(
            user = user,
            instagram_username = instagram
        )

        return redirect("login")
    
    return render(request,"register.html")

@login_required_custom
def profile(request):
    return render(request,"profile.html")

@login_required_custom
def edit_profile(request):
    profile = request.user.profile
    if request.method == "POST":
        request.user.email = request.POST.get("email")

        profile.instagram_username = request.POST.get(
        "instagram"
        )

    # Remove profile picture
        if request.POST.get("remove_picture"):
            if profile.profile_pic:
                profile.profile_pic.delete(save=False)
            profile.profile_pic = None

    # Upload new profile picture
        elif request.FILES.get("profile_pic"):
            profile.profile_pic = request.FILES.get(
                "profile_pic"
        )

        request.user.save()
        profile.save()

        return redirect("profile")

    return render(
        request,
        "edit_profile.html",
        {"profile": profile}
    )

@login_required_custom
def delete_account(request):

    if request.method == "POST":

        user = request.user

        user.delete()

        return redirect("register")

    return render(
        request,
        "delete_account.html"
    )