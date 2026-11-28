from django import forms

from .models import Profile

MAX_UPLOAD_MB = 5


class ProfilePictureForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["profile_picture"]

    def clean_profile_picture(self):
        picture = self.cleaned_data.get("profile_picture")
        if picture and hasattr(picture, "size") and picture.size > MAX_UPLOAD_MB * 1024 * 1024:
            raise forms.ValidationError(f"Image must be smaller than {MAX_UPLOAD_MB} MB.")
        return picture
