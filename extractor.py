import re


class EmailExtractor:

    def __init__(self):
        self.pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'


    def extract(self, text):
        """
        Extract emails and remove duplicates
        """

        emails = re.findall(self.pattern, text)

        # Remove duplicate emails
        unique_emails = list(set(emails))

        return sorted(unique_emails)


    def count(self, emails):
        """
        Count total emails
        """

        return len(emails)