
# PATIENT RECORDS USING LINKED LIST

class Node:
    def __init__(self, patient_id, name):
        self.patient_id = patient_id
        self.name = name
        self.next = None


class PatientLinkedList:
    def __init__(self):
        self.head = None

    def add_patient(self, patient_id, name):
        new_node = Node(patient_id, name)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head

            while current.next is not None:
                current = current.next

            current.next = new_node

        print("Patient added to linked list successfully!")

    def display_patients(self):
        current = self.head

        print("\n--- Linked List Patient Records ---")

        if current is None:
            print("No patient records available.")
            return

        while current is not None:
            print("Patient ID:", current.patient_id)
            print("Patient Name:", current.name)
            print("----------------------")

            current = current.next


# Create linked list object
records = PatientLinkedList()

