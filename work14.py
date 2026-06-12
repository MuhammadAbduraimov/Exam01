fayl="report.pdf"
fayl_formatlari= (".pdf", ".docx", ".txt")
if fayl.endswith("pdf"):
    print("Fayl formati: PDF")
elif fayl.endswith("docx"):
    print("Fayl formati: DOCX")
elif fayl.endswith("txt"):
    print("Fayl formati: TXT")  