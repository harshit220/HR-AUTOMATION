from difflib import SequenceMatcher


class Matcher:

    def similarity(self, a, b):

        if not a or not b:
            return 0

        return SequenceMatcher(
            None,
            str(a).strip().upper(),
            str(b).strip().upper()
        ).ratio()

    def match(self, parsed_employee, workbook_employees):

        best_match = None
        best_score = 0

        parsed_name = parsed_employee.get("name", "")
        parsed_id = parsed_employee.get("employee_id", "")

        for employee in workbook_employees:

            workbook_name = employee.get("name", "")
            workbook_id = employee.get("employee_id", "")

            score = 0

            # Employee ID match
            if parsed_id and workbook_id and parsed_id == workbook_id:
                score += 70

            # Name similarity
            score += self.similarity(parsed_name, workbook_name) * 30

            if score > best_score:
                best_score = score
                best_match = employee

        if best_match:

            parsed_employee["excel_row"] = best_match["excel_row"]
            parsed_employee["matched_name"] = best_match.get("name", "")
            parsed_employee["match_score"] = round(best_score, 2)

        else:

            parsed_employee["excel_row"] = None
            parsed_employee["matched_name"] = None
            parsed_employee["match_score"] = 0

        return parsed_employee