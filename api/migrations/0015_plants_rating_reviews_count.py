from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('api', '0014_plants_product_type_seed_supplies')]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.RunSQL(
                    sql="ALTER TABLE api_plants ADD COLUMN IF NOT EXISTS rating double precision NOT NULL DEFAULT 4.7;",
                    reverse_sql="ALTER TABLE api_plants DROP COLUMN IF EXISTS rating;",
                ),
                migrations.RunSQL(
                    sql="ALTER TABLE api_plants ADD COLUMN IF NOT EXISTS reviews_count integer NOT NULL DEFAULT 0;",
                    reverse_sql="ALTER TABLE api_plants DROP COLUMN IF EXISTS reviews_count;",
                ),
                migrations.RunSQL(
                    sql="UPDATE api_plants SET rating = 4.6 + ((id * 7) % 5) * 0.1, reviews_count = 40 + ((id * 137) % 400);",
                    reverse_sql=migrations.RunSQL.noop,
                ),
            ],
            state_operations=[
                migrations.AddField(
                    model_name='plants',
                    name='rating',
                    field=models.FloatField(default=4.7),
                ),
                migrations.AddField(
                    model_name='plants',
                    name='reviews_count',
                    field=models.PositiveIntegerField(default=0),
                ),
            ],
        ),
    ]
