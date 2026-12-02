
# PATIENT SEARCH USING HASH MAP

patient_records = {}


def save_patient(patient):
    patient_id = patient["id"]

    patient_records[patient_id] = patient

    print("Patient record saved successfully!")


def search_patient(patient_id):
    print("\n--- Patient Search Results ---")

    if patient_id in patient_records:
        patient = patient_records[patient_id]

        print("Patient Found!")
        print("Patient ID:", patient["id"])
        print("Name:", patient["name"])
        print("Age:", patient["age"])
        print("Condition:", patient["condition"])

    else:
        print("Patient not found!")


def show_all_patients():
    print("\n--- All Patient Records ---")

    if not patient_records:
        print("No patient records available.")
        return

    for patient_id, patient in patient_records.items():
        print(patient_id, "-", patient["name"])

