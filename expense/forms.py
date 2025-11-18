from django import forms
from .models import Expense
from datetime import date

class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = '__all__'
        widgets ={
            'title':forms.TextInput(attrs={'class':'form-control'}),
            'amount':forms.NumberInput(attrs={'class':'form-control'}),
            'category':forms.Select(attrs={'class':'form-control'}),
            'date': forms.DateInput(attrs={'type':'date','class':'form-control'}),
            # 'note':forms.Textarea(attrs={'rows':3,'class':'form-control'}),

        }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        today = date.today()

        # Set HTML restrictions
        self.fields['date'].widget.attrs.update({
            'max': today,     # Prevent future dates
        })
