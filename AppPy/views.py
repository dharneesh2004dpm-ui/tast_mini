from django.shortcuts import render
from .models import user_details


def login_view(request):
    if request.method == "POST":
        phone = request.POST.get("userphone", "").strip()
        password = request.POST.get("Password", "").strip()

        user = user_details.objects.filter(PHONE=phone, PASSWORD=password).first()
        if user:
            return render(request, "welcome.html", {"name": user.USER})
        return render(request, "index.html", {"error": "Invalid phone number or password"})

    return render(request, "index.html")


def signup_view(request):
    if request.method == "POST":
        name = request.POST.get("rname", "").strip()
        phone = request.POST.get("rphone", "").strip()
        email = request.POST.get("rmail", "").strip()
        password = request.POST.get("rpassword", "").strip()

        obj = user_details(
            USER=name,
            PHONE=phone,
            EMAIL=email,
            PASSWORD=password,
        )
        obj.save()
        return render(request, "index.html", {"msg": "Account created successfully! Please log in."})

    return render(request, "createacc.html")


def forget_view(request):
    if request.method == "POST":
        number = request.POST.get("fphone", "").strip()
        new_password = request.POST.get("newpassword", "").strip()

        obj = user_details.objects.filter(PHONE=number).first()
        if not obj:
            return render(request, "verify.html")

        if not new_password:
            return render(request, "forget.html", {
                "phone": number,
                "msg": "Phone number found! Enter your new password."
            })

        obj.PASSWORD = new_password
        obj.save()
        return render(request, "index.html", {"msg": "Password updated successfully! Please log in."})

    return render(request, "forget.html")
