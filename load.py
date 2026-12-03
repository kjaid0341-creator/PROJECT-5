
# import pandas as pd

# path = "student.xlsx"

# # Load Excel file
# df = pd.read_excel(path)

# print("Excel Data:")
# print(df)

# # Load all sheets
# sheets = pd.read_excel(path, sheet_name=None)

# print("\nSheet Names:")
# print(sheets.keys())

# # Load a particular sheet
# df2 = pd.read_excel(path, sheet_name="Exam Reminders")

# print("\nExam Reminders:")
# print(df2)

# # from pypdf import PdfReader

# # def load_pdf(path):
# #     reader = PdfReader(path)

# #     text = ""

# #     for page in reader.pages:
# #         text += page.extract_text() or ""

# #     return text


# # if __name__ == "__main__":
# #     text = load_pdf("sample.pdf")
# #     print(text[:300])


from pypdf import PdfReader

def load_pdf(path):
    reader = PdfReader(path)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text