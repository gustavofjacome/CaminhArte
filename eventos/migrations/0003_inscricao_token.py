import uuid

from django.db import migrations, models


def preencher_tokens(apps, schema_editor):
    Inscricao = apps.get_model("eventos", "Inscricao")
    for inscricao in Inscricao.objects.filter(token__isnull=True):
        inscricao.token = uuid.uuid4()
        inscricao.save(update_fields=["token"])


class Migration(migrations.Migration):

    dependencies = [
        ("eventos", "0002_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="inscricao",
            name="token",
            field=models.UUIDField(
                editable=False,
                null=True,
                verbose_name="token de confirmação",
            ),
        ),
        migrations.RunPython(preencher_tokens, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="inscricao",
            name="token",
            field=models.UUIDField(
                default=uuid.uuid4,
                editable=False,
                unique=True,
                verbose_name="token de confirmação",
            ),
        ),
    ]
