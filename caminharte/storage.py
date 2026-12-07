"""Storage de mídia no Cloudinary compatível com Django 5+ e 6+."""

from pathlib import Path

from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible


@deconstructible
class CloudinaryMediaStorage(Storage):
    """Envia arquivos de mídia (ex.: capas de eventos) direto para o Cloudinary."""

    folder = "caminharte"

    def _save(self, name, content):
        import cloudinary.uploader

        stem = Path(name).stem
        resultado = cloudinary.uploader.upload(
            content,
            folder=self.folder,
            public_id=stem,
            resource_type="image",
            unique_filename=True,
            overwrite=False,
        )
        public_id = resultado["public_id"]
        formato = resultado.get("format")
        return f"{public_id}.{formato}" if formato else public_id

    def url(self, name):
        if not name:
            return ""
        if str(name).startswith(("http://", "https://")):
            return str(name)
        import cloudinary.utils

        url, _ = cloudinary.utils.cloudinary_url(str(name), secure=True)
        return url

    def exists(self, name):
        return False

    def get_available_name(self, name, max_length=None):
        if max_length and len(name) > max_length:
            return name[:max_length]
        return name

    def delete(self, name):
        if not name:
            return
        try:
            import cloudinary.uploader

            public_id = str(Path(str(name)).with_suffix(""))
            cloudinary.uploader.destroy(public_id, invalidate=True)
        except Exception:
            pass
