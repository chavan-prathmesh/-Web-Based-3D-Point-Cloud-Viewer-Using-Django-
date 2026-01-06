from django import forms

class PointCloudUploadForm(forms.Form):
    file = forms.FileField()


def clean_file(self):
    f = self.cleaned_data['file']
    ext = f.name.split('.')[-1].lower()
    if ext not in ['ply', 'las', 'laz']:
        raise forms.ValidationError('Unsupported file format')
    if f.size > 50 * 1024 * 1024:
        raise forms.ValidationError('File too large (max 50MB)')
    return f