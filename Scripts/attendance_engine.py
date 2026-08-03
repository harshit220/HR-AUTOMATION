class AttendanceEngine:

    def __init__(self):
        pass

    def detect_attendance(self, employee, raw_line):

        text = raw_line.upper()

        # Rule 1
        if "OT" in text:
            employee["attendance"] = "P2"

        # Rule 2
        elif "ABSENT" in text:
            employee["attendance"] = "A"

        # Rule 3
        else:
            # Default
            employee["attendance"] = "P"

        return employee