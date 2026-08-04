from date_extractor import DateExtractor
from matcher import Matcher
from updater import WorkbookUpdater
from attendance_engine import AttendanceEngine
from employee_parser import EmployeeParser
import customtkinter as ctk
from tkinter import filedialog
import os
from table_detector import TableDetector
from attendance import read_pdfs
from image_processor import (
    pdf_page_to_image,
    preprocess_image,
    save_preview
)

# ----------------------------------
# APP SETTINGS
# ----------------------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("HR Attendance Automation")
app.geometry("850x650")

# ----------------------------------
# VARIABLES
# ----------------------------------
pdf_files = []
workbook = ""
output_folder = ""

# ----------------------------------
# FUNCTIONS
# ----------------------------------
def choose_pdf():
    global pdf_files

    pdf_files = filedialog.askopenfilenames(
        parent=app,
        title="Select Attendance PDF(s)",
        filetypes=[("PDF Files", "*.pdf")]
    )

    if pdf_files:
        pdf_status.configure(
            text=f"{len(pdf_files)} PDF(s) Selected",
            text_color="lightgreen"
        )
    else:
        pdf_status.configure(
            text="No PDF Selected",
            text_color="red"
        )


def choose_workbook():
    global workbook

    workbook = filedialog.askopenfilename(
        parent=app,
        title="Select Attendance Workbook",
        filetypes=[("Excel Files", "*.xlsx")]
    )

    if workbook:
        workbook_status.configure(
            text=os.path.basename(workbook),
            text_color="lightgreen"
        )
    else:
        workbook_status.configure(
            text="No Workbook Selected",
            text_color="red"
        )


def choose_output():
    global output_folder

    output_folder = filedialog.askdirectory(parent=app)

    if output_folder:
        output_status.configure(
            text=output_folder,
            text_color="lightgreen"
        )
    else:
        output_status.configure(
            text="No Folder Selected",
            text_color="red"
        )


def process_attendance():

    if not pdf_files:
        print("❌ Please select Attendance PDF(s)")
        return

    if not workbook:
        print("❌ Please select Attendance Workbook")
        return

    if not output_folder:
        print("❌ Please select Output Folder")
        return

    print("\n========== SELECTED DATA ==========")

    print("\nPDF Files:")
    for pdf in pdf_files:
        print(pdf)

    print("\nWorkbook:")
    print(workbook)

    print("\nOutput Folder:")
    print(output_folder)

    # Ensure the workbook dependency is available before UI-driven processing
    try:
        import openpyxl  # noqa: F401
    except ModuleNotFoundError as e:
        print("❌ Missing dependency:", e)
        print("Install dependencies with: pip install -r ../requirements.txt")
        return

    print("\n========== CREATING IMAGE ==========\n")

    try:

        # Convert first page of first PDF
        image = pdf_page_to_image(pdf_files[0])

        

        # Preprocess image
        processed = preprocess_image(image)

        

        # Save preview
        save_preview(
            processed,
            output_folder,
            "page1_processed.png"
        )

        # ---------- ADD HERE ----------
        detector = TableDetector()

        table = detector.crop_table(processed)

        detector.save(output_folder)
        # ------------------------------

        print("✅ Preview image saved successfully.")


    except Exception as e:
        print("Image Processing Error:", e)
        return

    print("\n========== READING PDF ==========\n")

    try:

        # --------------------------------
        # --------------------------------
        # Read all PDF text
        # --------------------------------

        attendance_text = read_pdfs(pdf_files)

        # --------------------------------
        # Extract Attendance Date
        # --------------------------------

        extractor = DateExtractor()

        attendance_date = extractor.extract(attendance_text)

        print("\n========== ATTENDANCE DATE ==========\n")

        print(attendance_date)

        # --------------------------------
        # Parse Employees
        # --------------------------------

        parser = EmployeeParser()

        employees = parser.parse(attendance_text)

        print("\n========== DEBUG PARSED EMPLOYEE ==========\n")

        if not employees:
            print("No employees found.")
            return

        print(employees[0])

        # -----------------------------
        # Detect Attendance
        # -----------------------------

        engine = AttendanceEngine()

        for i, emp in enumerate(employees):
            employees[i] = engine.detect_attendance(
                emp,
                emp["raw_text"]
            )

        # -----------------------------
        # Match with Workbook
        # -----------------------------

        updater = WorkbookUpdater(workbook)
        workbook_employees = updater.get_employees()

        print("\n========== DEBUG WORKBOOK EMPLOYEE ==========\n")
        print(workbook_employees[0])

        matcher = Matcher()

        print("\n========== MATCHING ==========\n")

        employees[0] = matcher.match(
            employees[0],
            workbook_employees
        )

        print(employees[0])

        # --------------------------------
        # OCR Preview
        # --------------------------------

        print("\n========== OCR RESULT ==========\n")
        print(attendance_text[:3000])

    except Exception as e:
        print("OCR Error:", e)


# ----------------------------------
# TITLE
# ----------------------------------
title = ctk.CTkLabel(
    app,
    text="HR Attendance Automation",
    font=("Arial", 30, "bold")
)
title.pack(pady=20)

# ----------------------------------
# PDF
# ----------------------------------
pdf_btn = ctk.CTkButton(
    app,
    text="Select Attendance PDF(s)",
    command=choose_pdf,
    width=250
)
pdf_btn.pack(pady=(10, 5))

pdf_status = ctk.CTkLabel(
    app,
    text="No PDF Selected"
)
pdf_status.pack()

# ----------------------------------
# WORKBOOK
# ----------------------------------
workbook_btn = ctk.CTkButton(
    app,
    text="Select Attendance Workbook",
    command=choose_workbook,
    width=250
)
workbook_btn.pack(pady=(20, 5))

workbook_status = ctk.CTkLabel(
    app,
    text="No Workbook Selected"
)
workbook_status.pack()

# ----------------------------------
# OUTPUT
# ----------------------------------
output_btn = ctk.CTkButton(
    app,
    text="Select Output Folder",
    command=choose_output,
    width=250
)
output_btn.pack(pady=(20, 5))

output_status = ctk.CTkLabel(
    app,
    text="No Folder Selected"
)
output_status.pack()

# ----------------------------------
# PROCESS BUTTON
# ----------------------------------
process_btn = ctk.CTkButton(
    app,
    text="PROCESS ATTENDANCE",
    command=process_attendance,
    width=250,
    fg_color="green",
    hover_color="darkgreen"
)
process_btn.pack(pady=40)

# ----------------------------------
# START GUI
# ----------------------------------
app.mainloop()