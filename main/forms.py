from django import forms
from .models import New, Category, Comment


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Kategoriya nomi',
                'class': 'form-control',
            }),
        }

        labels = {
            'name': 'Kategoriya nomi',
        }


class NewForm(forms.ModelForm):

    def clean_name(self):
        name = self.cleaned_data.get('name')
        errors = []

        if len(name) < 3:
            errors.append("Ism kamida 3 ta belgidan iborat bo'lishi kerak!")

        if errors:
            raise forms.ValidationError(errors)

        return name

    class Meta:
        model = New
        fields = '__all__'

        widgets = {
            'type': forms.TextInput(attrs={
                'placeholder': 'Yangilik turi',
                'class': 'form-control',
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control'
            }),
            'turi': forms.Select(attrs={
                'class': 'form-control'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control'
            }),
        }

        labels = {
            'type': 'jahon yoki ichki',
            'text': 'Text',
            'turi': 'yangilik turi',
            'name': 'muallif ismi'
        }


class ComentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text', 'user', 'book')
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'id': 'myTextarea',
            }),
            'user': forms.Select(attrs={
                'class': 'form-control',
            }),
            'book': forms.Select(attrs={
                'class': 'form-control',
            }),
        }