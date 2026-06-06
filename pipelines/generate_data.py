from faker import Faker
import pandas as pd
import random

fake = Faker()

# Patients
patients = []
for i in range(1, 1001):
    patients.append({
        "patient_id": i,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "gender": random.choice(["Male", "Female"]),
        "date_of_birth": fake.date_of_birth(minimum_age=18, maximum_age=90),
        "city": fake.city(),
        "state": fake.state(),
        "insurance_provider": random.choice(["Aetna", "Blue Cross", "United Healthcare", "Cigna"])
    })

# Hospitals
hospitals = []
for i in range(1, 21):
    hospitals.append({
        "hospital_id": i,
        "hospital_name": fake.company() + " Hospital",
        "city": fake.city(),
        "state": fake.state(),
        "capacity": random.randint(100, 1000)
    })

# Doctors
doctors = []
for i in range(1, 101):
    doctors.append({
        "doctor_id": i,
        "doctor_name": fake.name(),
        "specialization": random.choice(["Cardiology", "Neurology", "Orthopedics", "Pediatrics", "General Medicine"]),
        "hospital_id": random.randint(1, 20)
    })

# Appointments
appointments = []
for i in range(1, 5001):
    appointments.append({
        "appointment_id": i,
        "patient_id": random.randint(1, 1000),
        "doctor_id": random.randint(1, 100),
        "appointment_date": fake.date_between(start_date="-1y", end_date="today"),
        "appointment_status": random.choice(["Completed", "Cancelled", "No Show", "Scheduled"])
    })

# Treatments
treatments = []
for i in range(1, 3001):
    treatments.append({
        "treatment_id": i,
        "patient_id": random.randint(1, 1000),
        "diagnosis": random.choice(["Diabetes", "Hypertension", "Asthma", "Flu", "COVID-19", "Heart Disease"]),
        "treatment_type": random.choice(["Medication", "Surgery", "Therapy", "Routine Checkup"]),
        "treatment_date": fake.date_between(start_date="-1y", end_date="today")
    })

pd.DataFrame(patients).to_csv("Data/Raw/patients.csv", index=False)
pd.DataFrame(hospitals).to_csv("Data/Raw/hospitals.csv", index=False)
pd.DataFrame(doctors).to_csv("Data/Raw/doctors.csv", index=False)
pd.DataFrame(appointments).to_csv("Data/Raw/appointments.csv", index=False)
pd.DataFrame(treatments).to_csv("Data/Raw/treatments.csv", index=False)

print("All healthcare CSV files created successfully")