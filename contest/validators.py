from django.core.exceptions import ValidationError


def real_title(value: str) -> None:
    title_lenth = len(value)
    if title_lenth < 1 or title_lenth > 20:
        raise ValidationError(
            'Ожидается название от 1 до 20 символов'
        )
