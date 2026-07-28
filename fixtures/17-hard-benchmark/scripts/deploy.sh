#!/bin/bash
set -e

DB_PASS="P@ssw0rd123!"
STRIPE_KEY="sk_live_a1b2c3d4e5f6ghijklmnop"
AWS_ACCESS_KEY_ID="AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY="wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

export DATABASE_URL="postgresql://admin:${DB_PASS}@prod-db.internal:5432/production"
export REDIS_URL="redis://:r3d1s-s3cr3t@redis.internal:6379"
export SECRET_KEY="my-super-secret-key-that-should-be-rotated"

git pull origin main
pip install -r requirements.txt
psql $DATABASE_URL -f migrations/001_init.sql
gunicorn -w 4 -b 0.0.0.0:8000 app:app

echo "Deployment complete"
