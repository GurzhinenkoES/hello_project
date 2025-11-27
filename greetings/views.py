from django.shortcuts import render

from .forms import NameForm
from .models import UserName


def home(request):
    greeting_name = None
    if request.method == 'POST':
        form = NameForm(request.POST)
        if form.is_valid():
            saved = form.save()
            greeting_name = saved.name
            form = NameForm()  # reset the form after successful submit
    else:
        form = NameForm()
        last_name = UserName.objects.order_by('-id').first()
        if last_name:
            greeting_name = last_name.name

    return render(
        request,
        'greetings/home.html',
        {
            'form': form,
            'greeting_name': greeting_name,
            'names': UserName.objects.order_by('-id')[:5],
        },
    )
