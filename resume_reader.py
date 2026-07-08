import PyPDF2

# Open the resume PDF
file = open("resume.pdf", "rb")

# Create PDF reader
reader = PyPDF2.PdfReader(file)

# Extract text from all pages
text = ""

for page in reader.pages:
    text += page.extract_text()

# Print extracted text
print("Resume Content:\n")
print(text)