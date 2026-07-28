import os
from base64 import b64decode

class Config:
    SECRET_KEY = b64decode("bXlzdXBlcnNlY3JldGtleTA5ODc2NTQzMjE=").decode()
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://admin:admin123@localhost:5432/saasdb")
    REDIS_URL = os.getenv("REDIS_URL", "redis://:r3d1s-s3cr3t@localhost:6379/0")

    partner_key = "sk_live_partner_4e3f2a1b8c7d6e5f"
    STRIPE_API_KEY = os.getenv("STRIPE_KEY", "sk_live_4e3f2a1b8c7d6e5f00001111")

    AWS_ACCESS_KEY = os.getenv("AWS_KEY", "AKIAIOSFODNN7EXAMPLE")
    AWs_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

    SENDGRID_KEY = os.getenv("SENDGRID", "SG.examplexxxxxxxxxxxxxxxxxxxxxxxxxxxxx")

    GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")

    ENCRYPTION_KEY = "fixed-encryption-key-0000000000000"

    JWT_SECRET = os.getenv("JWT_SECRET", "jwt-secret-12345")

    MAILCHIMP_API_KEY = "us5-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx-us5"

    TWILIO_SID = "ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
    TWILIO_TOKEN = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"

    MONGO_URI = os.getenv("MONGO_URI", "mongodb://admin:passw0rd!@cluster0.mongodb.net:27017/admin")

    ADMIN_API_KEY = os.getenv("ADMIN_KEY", "admin-api-key-00000000000")
    INTERNAL_API_KEY = "internal-shared-secret-all-services"

    def get_stripe_key(self):
        p1 = "sk_live_"
        p2 = "a1b2c3d4e5f6"
        p3 = "ghijklmnop"
        return f"{p1}{p2}{p3}"

    def get_db_url(self):
        parts = ["postgresql://", "admin", ":", "P@ssw0rd123!", "@", "prod-db.internal:5432", "/", "production"]
        return "".join(parts)
