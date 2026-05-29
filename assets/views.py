from django.shortcuts import render, redirect
from .models import Asset
from .forms import AssetForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

def home(request):
    assets = Asset.objects.all()
    return render(request, 'assets/home.html', {'assets': assets})


def add_asset(request):
    if request.method == 'POST':
        form = AssetForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = AssetForm()

    return render(request, 'assets/add_asset.html', {'form': form})


def edit_asset(request, id):
    asset = Asset.objects.get(id=id)

    if request.method == 'POST':
        form = AssetForm(request.POST, instance=asset)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = AssetForm(instance=asset)

    return render(request, 'assets/edit_asset.html', {'form': form})

def delete_asset(request, id):
    asset = Asset.objects.get(id=id)
    asset.delete()
    return redirect('home')

@login_required(login_url='login')
def home(request):
    query = request.GET.get('search')
    status_filter = request.GET.get('status')

    assets = Asset.objects.all()

    if query:
        assets = assets.filter(asset_name__icontains=query)

    if status_filter:
        assets = assets.filter(status=status_filter)

    total_assets = Asset.objects.count()

    return render(request, 'assets/home.html', {
        'assets': assets,
        'total_assets': total_assets
    })


def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'assets/login.html', {'error': 'Invalid credentials'})

    return render(request, 'assets/login.html')

def user_logout(request):
    logout(request)
    return redirect('login')