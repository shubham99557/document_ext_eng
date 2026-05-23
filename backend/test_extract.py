from extractor import extract_text_from_pdf

text = extract_text_from_pdf("../uploads/resume.pdf")

print("TEXT LENGTH:", len(text))

print(text)