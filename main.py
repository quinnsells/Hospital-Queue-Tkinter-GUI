from maxheap import MaxHeap
from patient import Patient
import customtkinter as ctk
from PIL import Image

master = ctk.CTk() 
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

master.title("Sells Data Systems - Patient Entry")
master.geometry("1470x800")

label = ctk.CTkLabel(master, text="Patient Entry System")
label.grid(row=0, column=2, pady=10)

logo = ctk.CTkImage(light_image=Image.open("logo.png"), size=(100, 100))


patientfn_entry = ctk.CTkEntry(master, placeholder_text="Patient First Name")
patientfn_entry.grid(row=1, column=2, pady=5, padx=0)

patientln_entry = ctk.CTkEntry(master, placeholder_text="Patient Last Name")
patientln_entry.grid(row=2, column=2, pady=5, padx=0)

patientage_entry = ctk.CTkEntry(master, placeholder_text="Patient Age")
patientage_entry.grid(row=3, column=2, pady=5, padx=0)

patientillness_entry = ctk.CTkEntry(master, placeholder_text="Patient Illness")
patientillness_entry.grid(row=4, column=2, pady=5, padx=0)

patientseverity_entry = ctk.CTkEntry(master, placeholder_text="Patient Severity")
patientseverity_entry.grid(row=5, column=2, pady=5, padx=0)

results_frame = ctk.CTkScrollableFrame(master, width=600, height=400)
results_frame.grid(row=6, column=2, pady=40)
result_content = ctk.CTkFrame(results_frame)

def clear():
    patientfn_entry.delete(0, ctk.END)
    patientln_entry.delete(0, ctk.END)
    patientage_entry.delete(0, ctk.END)
    patientillness_entry.delete(0, ctk.END)
    patientseverity_entry.delete(0, ctk.END)

def update_results_bold(text):
    label = ctk.CTkLabel(results_frame, text=text, font=("Arial", 12, "bold"), wraplength=700)  
    label.pack(pady=2, padx=2, anchor="w")
    results_frame.update()

def update_results(text):
    label = ctk.CTkLabel(results_frame, text=text, wraplength=700)  
    label.pack(pady=1, padx=1, anchor="w")
    results_frame.update()

heap = MaxHeap()
        
def arrive(first, last, age, illness, severity):
    arrival_order = 1
    patient = Patient(first, last, age, illness, severity, arrival_order)
    heap.insert(patient)
    arrival_order += 1
    update_results(f"Patient {first} {last} added to the queue.")
    clear()


def count():
    count = heap.size()
    update_results(f"Number of patients in the queue: {count}")

def next():
    p = heap.peek()
    if not p:
        update_results_bold("No patients in the queue.")
    else:
        update_results_bold("Next Patient:")
        update_results(f"   Name: {p.last}, {p.first}")
        update_results(f"   Age: {p.age}")
        update_results(f"   Suffers from: {p.illness}")
        update_results(f"   Severity: {p.severity}")
        update_results(f"   Arrival Order Slot: {p.arrival}")
            
def treat():
    heap.extract_max()
            
def print_list():
    if heap.size() == 0:
        update_results_bold("No patients in the queue.")
    else:
        update_results_bold("Patients in the queue:")
        for i in range(heap.size()):
            p = heap.data[i]
            update_results(f"    Name: {p.last}, {p.first}")
            update_results(f"    Age: {p.age}")
            update_results(f"    Suffers from: {p.illness}")
            update_results(f"    Severity: {p.severity}")
            update_results(f"    Arrival Order Slot: {p.arrival}")
            update_results("------------------------------")

def clear():
    patientfn_entry.delete(0, ctk.END)
    patientln_entry.delete(0, ctk.END)
    patientage_entry.delete(0, ctk.END)
    patientillness_entry.delete(0, ctk.END)
    patientseverity_entry.delete(0, ctk.END)

arrive_button = ctk.CTkButton(master, text="Add Patient", command=lambda: arrive(patientfn_entry.get(), patientln_entry.get(), int(patientage_entry.get()), patientillness_entry.get(), int(patientseverity_entry.get())))
arrive_button.grid(row=7, column=0, pady=5, padx=20)
count_button = ctk.CTkButton(master, text="Display Total Patients in Queue", command=count)
count_button.grid(row=7, column=1, pady=5, padx=20)
next_button = ctk.CTkButton(master, text="Display Next Patient", command=next)
next_button.grid(row=7, column=2, pady=5, padx=20)
treat_button = ctk.CTkButton(master, text="Current Patient Treated", command=treat)
treat_button.grid(row=7, column=3, pady=5, padx=20)
print_button = ctk.CTkButton(master, text="Display All Patients in Queue", command=print_list)
print_button.grid(row=7, column=4, pady=5, padx=20)

master.mainloop()
