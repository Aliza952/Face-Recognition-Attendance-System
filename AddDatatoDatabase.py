from supabase import create_client, Client
from datetime import datetime
import os

# Supabase credentials
url = "https://elaplgaccdgkdzdmjosg.supabase.co"
key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImVsYXBsZ2FjY2Rna2R6ZG1qb3NnIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NDcyMzQ3MTMsImV4cCI6MjA2MjgxMDcxM30.9wZyhtKBEcjFj1r0vG5Yvuiq2kKtxoq8CIyiAClA9xg"  # Use service role key if needed for storage uploads
supabase: Client = create_client(url, key)

# Local folder where images are stored
image_folder = "Images"  # Example folder containing 321654.jpg, 852741.jpg, etc.
bucket_name = "student-photos"  # Your Supabase Storage bucket

# Sample data
data = {
    "321654": {
        "name": "Murtaza Hassan", "major": "Robotics", "starting_year": 2017,
        "total_attendance": 7, "standing": "G", "year": 4,
        "last_attendance_time": "2022-12-11T00:54:34"
    },
    "852741": {
        "name": "Emly Blunt", "major": "Economics", "starting_year": 2021,
        "total_attendance": 12, "standing": "B", "year": 1,
        "last_attendance_time": "2022-12-11T00:54:34"
    },
    "963852": {
        "name": "Elon Musk", "major": "Physics", "starting_year": 2020,
        "total_attendance": 7, "standing": "G", "year": 2,
        "last_attendance_time": "2022-12-11T00:54:34"
    }
}

# Upload each student with their image
for student_id, info in data.items():
    image_path = os.path.join(image_folder, f"{student_id}.png")
    image_url = None

    if os.path.exists(image_path):
        with open(image_path, "rb") as f:
            supabase.storage.from_(bucket_name).upload(f"{student_id}.png", f)
        image_url = supabase.storage.from_(bucket_name).get_public_url(f"{student_id}.png")

    payload = {
        "id": student_id,
        **info,
        "image_url": image_url  # Add the image URL to the database
    }

    response = supabase.table("students").upsert(payload).execute()
    print(f"Uploaded {student_id}: {response}")
