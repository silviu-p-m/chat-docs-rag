from fpdf import FPDF

class PDFExporter:
    def __init__(self):
        self.pdf = FPDF()
        self.pdf.set_auto_page_break(auto=True, margin=15)
        self.pdf.add_page()
        self.pdf.set_font("Arial", size=12)

    def add_question_answer(self, question, answer, sources):
        self.pdf.set_font("Arial", "B", 14)
        self.pdf.cell(0, 10, "Frage:", ln=True)
        self.pdf.set_font("Arial", "", 12)
        self.pdf.multi_cell(0, 10, question)

        self.pdf.set_font("Arial", "B", 14)
        self.pdf.cell(0, 10, "Antwort:", ln=True)
        self.pdf.set_font("Arial", "", 12)
        self.pdf.multi_cell(0, 10, answer)

        self.pdf.set_font("Arial", "I", 10)
        self.pdf.cell(0, 10, "Quellen:", ln=True)
        for src in sources:
            self.pdf.multi_cell(0, 10, src)
        self.pdf.ln(10)

    def output(self, path):
        self.pdf.output(path)
