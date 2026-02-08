#!/usr/bin/env sh
set -e

# Optional: wait for postgres
if [ -n "$DATABASE_URL" ] && echo "$DATABASE_URL" | grep -q "postgres"; then
  echo "Waiting for database..."
  # naive wait loop
  for i in $(seq 1 30); do
    python -c "import sys; import dj_database_url; import os; import psycopg;\
url=os.environ.get('DATABASE_URL');\
cfg=dj_database_url.parse(url);\
conn=psycopg.connect(host=cfg['HOST'], port=cfg['PORT'], dbname=cfg['NAME'], user=cfg['USER'], password=cfg['PASSWORD']);\
conn.close();\
print('DB ok')" && break || sleep 1
  done
fi

python manage.py migrate --noinput
python manage.py collectstatic --noinput || true
python manage.py seed || true

exec "$@"
