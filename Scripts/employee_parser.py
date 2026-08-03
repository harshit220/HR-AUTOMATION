import re


class EmployeeParser:

    def __init__(self):
        self.employees = []

    def parse(self, text):

        self.employees = []

        lines = text.splitlines()

        for line in lines:

            line = line.strip()

            if not line:
                continue

            employee = self.parse_line(line)

            if employee:
                self.employees.append(employee)

        return self.employees

    def parse_line(self, line):

        # Employee ID like KRD001
        match = re.search(r"(KRD\d{3,4})", line)

        if not match:
            return None

        employee_id = match.group(1)

        remaining = line.replace(employee_id, "").strip()

        words = remaining.split()

        if len(words) < 2:
            return None

        designation_list = {
            "HR",
            "MANAGER",
            "SUP",
            "TC",
            "HK",
            "SI",
            "APM",
            "VALIDATOR",
            "CASHIER",
            "ELECTRICIAN"
        }

        designation = ""

        for word in reversed(words):

            if word.upper() in designation_list:
                designation = word.upper()
                words.remove(word)
                break

        name = " ".join(words)

        return {
        "employee_id": employee_id,
        "name": name,
        "designation": designation,
        "attendance": None,
        "raw_text": line
    }