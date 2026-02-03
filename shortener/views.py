from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import ShortURL
from .utils import generate_short_code
from django.shortcuts import get_object_or_404
from django.http import HttpResponseRedirect

@login_required
def create_url(request):
    if request.method == 'POST':
        original_url = request.POST['original_url']
        short_code = generate_short_code()

        ShortURL.objects.create(
            user=request.user,
            original_url=original_url,
            short_code=short_code
        )
        return redirect('dashboard')

    return render(request, 'shortener/create.html')

def redirect_url(request, code):
    url = get_object_or_404(ShortURL, short_code=code)
    url.click_count += 1
    url.save()
    return HttpResponseRedirect(url.original_url)
  
@login_required
def dashboard(request):
    urls = ShortURL.objects.filter(user=request.user)
    return render(request, 'shortener/dashboard.html', {'urls': urls})
 
@login_required
def delete_url(request, id):
    url = ShortURL.objects.get(id=id, user=request.user)
    url.delete()
    return redirect('dashboard')
