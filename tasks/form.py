from django import  forms 
from tasks.models import Event,Participant,Category





class ParticipantForm(forms.ModelForm):
   
    class Meta:
        model = Participant
        fields = ['name','email', 'events']
        widgets = {
            'events': forms.CheckboxSelectMultiple(attrs={'class':'p-2'}),
        }


class CategoryForm(forms.ModelForm):
   
    class Meta:
        model = Category
        fields = ['name','description']


class EventModelForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['name','description','date','time','location','category']
        widgets = {
            'date': forms.SelectDateWidget
            
        }