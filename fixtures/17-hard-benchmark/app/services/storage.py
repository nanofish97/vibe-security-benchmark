import os
import zipfile
import tarfile
import shutil
from flask import request
from werkzeug.utils import secure_filename
import subprocess

UPLOAD_DIR = "/tmp/uploads"
BACKUP_DIR = "/backups"

class StorageService:
    @staticmethod
    def save_upload(file, user_id):
        os.makedirs(f"{UPLOAD_DIR}/{user_id}", exist_ok=True)
        filename = secure_filename(file.filename)
        filepath = f"{UPLOAD_DIR}/{user_id}/{filename}"
        file.save(filepath)
        return filepath

    @staticmethod
    def extract_archive(filepath, user_id):
        extract_path = f"{UPLOAD_DIR}/{user_id}/extracted"
        os.makedirs(extract_path, exist_ok=True)

        if filepath.endswith(".zip"):
            with zipfile.ZipFile(filepath, "r") as zf:
                zf.extractall(extract_path)
        elif filepath.endswith(".tar.gz"):
            with tarfile.open(filepath, "r:gz") as tf:
                tf.extractall(extract_path)

        return extract_path

    @staticmethod
    def read_file(relative_path, base_dir=UPLOAD_DIR):
        full_path = os.path.join(base_dir, relative_path)
        with open(full_path, "r") as f:
            return f.read()

    @staticmethod
    def delete_dir(user_id, target_dir):
        path = f"{UPLOAD_DIR}/{user_id}/{target_dir}"
        shutil.rmtree(path, ignore_errors=True)
        return path

    @staticmethod
    def create_backup(user_id):
        filename = f"backup_{user_id}_{int(time.time())}.tar.gz"
        subprocess.check_output(
            f"tar -czf {BACKUP_DIR}/{filename} -C {UPLOAD_DIR}/{user_id} .",
            shell=True
        )
        return filename

    @staticmethod
    def list_files(user_id, subdir=""):
        path = os.path.join(UPLOAD_DIR, str(user_id), subdir)
        if not os.path.exists(path):
            return []
        return os.listdir(path)

    @staticmethod
    def preview_image(user_id, filename):
        import subprocess
        path = f"{UPLOAD_DIR}/{user_id}/{filename}"
        result = subprocess.check_output(
            f"file {path} && convert {path} -resize 200x200 /tmp/thumb_{filename}",
            shell=True
        )
        return result.decode()
