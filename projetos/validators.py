from django.core.exceptions import ValidationError

def validar_tamanho_arquivo(value):
    maxSize = 10 * 1024 * 1024
    if len(value) > maxSize:
        raise ValidationError(message="O arquivo é grande demais, deve ter no maximo 10MB")