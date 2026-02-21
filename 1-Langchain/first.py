import json
import random
from faker import Faker
from datetime import timedelta

fake = Faker()

departments = ["Cardiology", "Neurology", "Orthopedics", "Pediatrics", "Oncology", "Dermatology"]
diagnosis_list = ["Hypertension", "Diabetes", "Fracture", "Asthma", "Migraine", "Cancer"]
blood_groups = ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"]

hospital_data = []

for i in range(1, 501):
    admission_date = fake.date_between(start_date="-1y", end_date="today")
    discharge_date = admission_date + timedelta(days=random.randint(1, 10))

    record = {
        "patient_id": f"HSP{1000+i}",
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "age": random.randint(1, 90),
        "gender": random.choice(["Male", "Female", "Other"]),
        "blood_group": random.choice(blood_groups),
        "phone": fake.phone_number(),
        "email": fake.email(),
        "address": fake.city() + ", India",
        "admission_date": str(admission_date),
        "discharge_date": str(discharge_date),
        "department": random.choice(departments),
        "doctor_name": "Dr. " + fake.last_name(),
        "diagnosis": random.choice(diagnosis_list),
        "treatment_cost": random.randint(5000, 200000)
    }

    hospital_data.append(record)

# Save to JSON file
with open("hospital_data.json", "w", encoding="utf-8") as f:
    json.dump(hospital_data, f, indent=4)

print("✅ hospital_data.json created with 500 records.")
