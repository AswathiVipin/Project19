from django import forms
from datetime import date

class StudentForm(forms.Form):
    name=forms.CharField(max_length=20)
    email=forms.EmailField()
    phone=forms.IntegerField()
    age=forms.IntegerField()
    dob=forms.DateField()


    def clean_age(self):
        age=self.cleaned_data.get('age')
        if age<18:
            raise forms.ValidationError("Age must be 18 or above")
        
        return age
    
    def clean(self):
        cleaned_data = super().clean()

        name=cleaned_data.get('name')

        if name =="admin":
            raise forms.ValidationError("This name is notballowed")
        return cleaned_data
    
    def clean_phone(self):
        phone=self.cleaned_data.get('phone')
        if phone<1000000000:
            raise forms.ValidationError("Enter correct phone number")
        return phone
    
    def clean_dob(self):
        dob=self.cleaned_data.get('dob')
        if dob > date.today():
            raise forms.ValidationError("Enter correct dob in the format yyyy-mm-dd")
        return dob

