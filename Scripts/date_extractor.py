import re
from datetime import datetime


class DateExtractor:

    def extract(self, text):

        # Match: 15-July-2026
        pattern = r"\d{1,2}-[A-Za-z]+-\d{4}"

        match = re.search(pattern, text)

        if not match:
            return None

        date_string = match.group()

        try:
            return datetime.strptime(
                date_string,
                "%d-%B-%Y"
            )

        except ValueError:

            try:
                return datetime.strptime(
                    date_string,
                    "%d-%b-%Y"
                )

            except ValueError:
                return None