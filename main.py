from extractor import EmailExtractor
from file_handler import FileHandler



def main():

    input_file = "sample.txt"
    output_file = "extracted_emails.txt"


    # Create objects
    extractor = EmailExtractor()
    handler = FileHandler()


    # Read file
    text = handler.read_file(input_file)


    if text:

        # Extract emails
        emails = extractor.extract(text)


        # Save result
        handler.write_file(output_file, emails)


        # Display summary
        print("\nAutomation Completed!")
        print("Emails Found:", extractor.count(emails))


    else:

        print("No data found in input file")



if __name__ == "__main__":
    main()