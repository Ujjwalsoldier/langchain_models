from reportlab.pdfgen import canvas

# create PDF
c = canvas.Canvas("demo.pdf")

# Page 1
c.drawString(100, 750, "Hello, this is page 1 of the test PDF!")
c.drawString(100, 730, "We are learning how to generate PDFs using ReportLab.")
c.drawString(100, 710, "This is useful for testing PyPDFLoader in LangChain.")
c.showPage()  # end page 1

# Page 2
c.drawString(100, 750, "Welcome to page 2.")
c.drawString(100, 730, "Cricket is one of the most popular sports in the world.")
c.drawString(100, 710, "It is played between two teams of eleven players each.")
c.drawString(100, 690, "Test matches, ODIs, and T20 are the main formats.")
c.showPage()  # end page 2

# Page 3
c.drawString(100, 750, "Now you are on page 3.")
c.drawString(100, 730, "Artificial Intelligence (AI) is transforming industries.")
c.drawString(100, 710, "Applications include healthcare, education, and robotics.")
c.drawString(100, 690, "This page concludes our 3-page demo PDF.")
c.showPage()  # end page 3

# save the file
c.save()

print("demo.pdf with 3 pages created successfully!")
