from django import forms
from django.core.exceptions import ValidationError
from django.core.mail import send_mail

from .models import Contest, Congratulation


class ContestForm(forms.ModelForm):

    class Meta():
        model = Contest
        exclude = ('author',)
        widgets = {
            'description': forms.Textarea({'cols': '22', 'rows': '5'}),
            'comment': forms.Textarea({'cols': '22', 'rows': '5'}),
        }

    def clean_title(self):
        title = self.cleaned_data['title']
        return title.split()[0]

    def clean(self):
        super().clean()
        title = self.cleaned_data['title']
        description = self.cleaned_data['description']
        if f'{title} {description}'.lower() == 'kim dana':
            send_mail(
                subject=('Danger! SHALAVA!!!'),
                message=f'{title} {description} пытается подать заявку',
                from_email='contest_form@mail.com',
                recipient_list=['admin_zone@mail.com'],
                fail_silently=False,
            )
            raise ValidationError(
                'Шмарам, шалавам и шлюхам вход запрещен! Пошла нахуй отсюда!'
            )
        elif f'{title} {description}'.lower() == 'pak yelena':
            raise ValidationError(
                'Ты моя бусинка сладенькая, тебе не нужен этот сайт, я тебя и так люблю 😘❤️'
            )


class CongratulationForm(forms.ModelForm):
    class Meta:
        model = Congratulation
        fields = ('text',)
