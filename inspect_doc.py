import docx

doc = docx.Document(r"c:\Users\Zaman\Desktop\GymManagementCode\docs\qasim_Final_Assignment_Formatted.docx")
text = "\n".join([para.text for para in doc.paragraphs if para.text.strip()])
print(text)
