from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from .forms import PointCloudUploadForm

def index(request):
    file_url = None
    file_type = None

    if request.method == 'POST':
        form = PointCloudUploadForm(request.POST, request.FILES)

        if form.is_valid():
            uploaded_file = form.cleaned_data['file']
            fs = FileSystemStorage()
            filename = fs.save(uploaded_file.name, uploaded_file)
            file_url = fs.url(filename)
            file_type = uploaded_file.name.split('.')[-1].lower()
    else:
        form = PointCloudUploadForm()

    return render(request, 'viewer/index.html', {
        'form': form,
        'file_url': file_url,
        'file_type': file_type
    })
