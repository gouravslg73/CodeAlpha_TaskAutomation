import os
from datetime import datetime


class FileHandler:


    def read_file(self, filename):
        """
        Read data from file
        """

        try:

            if not os.path.exists(filename):
                raise FileNotFoundError("File does not exist")

            with open(filename, "r") as file:
                return file.read()


        except Exception as e:

            print("Reading Error:", e)
            return ""


    def write_file(self, filename, emails):
        """
        Save extracted emails
        """

        try:

            with open(filename, "w") as file:

                file.write("Extracted Email Report\n")
                file.write("======================\n\n")


                for email in emails:
                    file.write(email + "\n")


                file.write("\n----------------------\n")
                file.write(
                    "Total Emails: " + str(len(emails))
                )


                file.write(
                    "\nGenerated Time: " +
                    datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                )


            print("File saved successfully!")


        except Exception as e:

            print("Writing Error:", e)