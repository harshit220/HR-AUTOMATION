from openpyxl import load_workbook
from datetime import datetime



class WorkbookUpdater:

    def __init__(self, workbook_path):

        self.workbook = load_workbook(workbook_path)

        self.sheet = self.workbook.active

        self.workbook_path = workbook_path


    def get_headers(self):

        headers = {}

        for col in range(1, self.sheet.max_column + 1):

            value = self.sheet.cell(row=3, column=col).value

            headers[value] = col

        return headers


    def get_employees(self):

        employees = []

        for row in range(4, self.sheet.max_row + 1):

            employee = {

                "excel_row": row,

                "employee_id": self.sheet.cell(row=row, column=1).value,

                "name": self.sheet.cell(row=row, column=2).value

            }

            employees.append(employee)

        return employees


    def update_attendance(
        self,
        row,
        column,
        attendance
    ):

        self.sheet.cell(
            row=row,
            column=column
        ).value = attendance


    def save(self):

        self.workbook.save(self.workbook_path)

        print("✅ Workbook Saved Successfully.")


    def find_date_column(self, attendance_date):

        for col in range(1, self.sheet.max_column + 1):

            value = self.sheet.cell(row=3, column=col).value

            if isinstance(value, datetime):

                if value.date() == attendance_date.date():

                    return col

        return None