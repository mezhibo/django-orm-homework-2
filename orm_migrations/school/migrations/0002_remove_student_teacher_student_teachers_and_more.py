from django.db import migrations, models


def copy_teacher_to_teachers(apps, schema_editor):
    Student = apps.get_model('school', 'Student')

    for student in Student.objects.all():
        if student.teacher_id:
            student.teachers.add(student.teacher_id)


class Migration(migrations.Migration):

    dependencies = [
        ('school', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='student',
            name='teachers',
            field=models.ManyToManyField(
                related_name='students',
                to='school.teacher',
                verbose_name='Учителя'
            ),
        ),
        migrations.RunPython(
            copy_teacher_to_teachers,
            reverse_code=migrations.RunPython.noop
        ),
        migrations.RemoveField(
            model_name='student',
            name='teacher',
        ),
    ]
