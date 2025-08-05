from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import logout, login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.db.models import Q
from django.contrib import messages
from django.core.mail import EmailMultiAlternatives, send_mail
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.contrib.auth.tokens import default_token_generator
from django.urls import reverse

from my_tennis_clud import settings
from .forms import MemberForm
from .models import Member
from .token import generate_token


# ---------- Member Management ----------

def member_list(request):
    query = request.GET.get('q')
    joined_after = request.GET.get('joined_after')

    members = Member.objects.all()

    if query:
        members = members.filter(Q(first_name__icontains=query) | Q(last_name__icontains=query))

    if joined_after:
        members = members.filter(joined_date__gte=joined_after)

    form = MemberForm()

    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "New member added successfully!")
            return redirect('member_list')

    context = {
        'members': members,
        'query': query,
        'joined_after': joined_after,
        'form': form,
    }
    return render(request, 'members/member_list.html', context)


def add_member(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            member = form.save(commit=False)
            member.is_verified = False
            member.save()
            send_verification_email(request, member)
            messages.success(request, "Member added successfully. A verification email has been sent.")
            return redirect('member_list')
    else:
        form = MemberForm()
    return render(request, 'members/add_member.html', {'form': form})


@login_required
def edit_member(request, member_id):
    member = get_object_or_404(Member, id=member_id)

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')

        if first_name and last_name:
            member.first_name = first_name
            member.last_name = last_name
            member.save()
            messages.success(request, 'Member updated successfully!')
            return redirect('edit_member', member_id=member.id)
        else:
            messages.error(request, 'Both first and last names are required.')

    return render(request, 'members/edit_member.html', {'member': member})


@login_required
def delete_member(request, member_id):
    try:
        member = Member.objects.get(id=member_id)
        member.delete()
        messages.success(request, "Member deleted successfully.")
    except Member.DoesNotExist:
        messages.warning(request, "Member does not exist.")
    return redirect('member_list')


@login_required
def member_detail(request, member_id):
    try:
        member = Member.objects.get(id=member_id)
    except Member.DoesNotExist:
        messages.warning(request, "Member not found.")
        return redirect('member_list')
    return render(request, 'member_detail.html', {'member': member})


# ---------- Auth Views ----------

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def dashboard(request):
    return render(request, 'members/dashboard.html')


@require_POST
def logout_view(request):
    logout(request)
    return redirect('login')


# ---------- Email Verification Logic ----------



from .token import generate_token

def send_verification_email(request, member):
    uid_token = generate_token(member)  # returns uid/token
    uid, token = uid_token.split('/')
    verification_link = request.build_absolute_uri(
        reverse('verify_email', kwargs={'uidb64': uid, 'token': token})
    )

    subject = "Verify Your Email"
    html_content = render_to_string("emails/verify_email.html", {
        "member": member,
        "verification_link": verification_link,
    })

    email = EmailMultiAlternatives(subject, '', to=[member.email])
    email.attach_alternative(html_content, "text/html")
    email.send()



from .token import verify_token

def verify_email(request, uidb64, token):
    member_id = verify_token(uidb64, token)
    if member_id:
        try:
            member = Member.objects.get(id=member_id)
            member.is_verified = True
            member.save()
            messages.success(request, 'Email successfully verified!')
        except Member.DoesNotExist:
            messages.error(request, 'Member not found.')
    else:
        messages.error(request, 'Verification link is invalid or has expired.')
    return redirect('member_list')
