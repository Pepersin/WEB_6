from django import forms
from django.core.validators import MinLengthValidator, MaxLengthValidator
from django.utils.deconstruct import deconstructible
from store.models import Car, Category, Comment


class UploadFileForm(forms.Form):
    file = forms.FileField(label="Файл")


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Введите ваш комментарий...'})
        }


class AddCarForm(forms.ModelForm):

    def clean_year(self):
        year = self.cleaned_data['year']
        if year > 2025:
            raise forms.ValidationError('Год не может быть больше 2025')
        if year < 1990:
            raise forms.ValidationError('Год не может быть меньше 1990')
        return year

    category = forms.ModelChoiceField(queryset=Category.objects.all(),
                                      empty_label="Категория не выбрана",
                                      label='Категория')

    class Meta:
        model = Car
        fields = ['name', 'image', 'description', 'year',
                  'price', 'slug', 'category', 'tags']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input'}),
            'description': forms.Textarea(attrs={'cols': 60, 'rows': 10}),
            'tags': forms.CheckboxSelectMultiple, }
