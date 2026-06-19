from django.db import connection
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from .models import Note


@require_http_methods(['GET', 'POST'])
def note_list(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        text = request.POST.get('text', '').strip()
        if title:
            Note.objects.create(title=title, text=text)
        return redirect('note_list')

    notes = Note.objects.all()

    return render(request, 'notes/list.html', {
        'notes': notes,
        'db_engine': connection.vendor,
        'db_name': connection.settings_dict.get('NAME', ''),
    })
