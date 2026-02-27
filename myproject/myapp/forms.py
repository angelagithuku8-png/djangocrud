from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['firstname', 'lastname' , 'age' ,'course']
        widgets = {
            'firstname':forms.TextInput(attrs={'class':'form-control','placeholder':'enter student firstname'}),
            'lastname':forms.TextInput(attrs={'class':'form-control'}),
            'age':forms.NumberInput(attrs={'class':'form-control'}),
            'course':forms.Select(choices=[
                ('fullstack Software development' , 'fullstack Software development'),
                ('cyber Security' , 'cyber Security'),
                ('Data Science' , 'Data Science'),
                ('Artificial Intelligence' , 'Artificial Intelligence'),
            ])

        }
