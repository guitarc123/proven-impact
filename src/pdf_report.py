
from fpdf import FPDF
from datetime import datetime
from pathlib import Path


class RecruitmentReport(FPDF):

    def header(self):
        self.set_font("Helvetica", "B", 16)
        self.set_text_color(24, 49, 83)
        self.cell(
            self.epw, 12,
            "PROVEN | IMPACT",
            new_x="LMARGIN",
            new_y="NEXT"
        )

        self.set_font("Helvetica", "", 9)
        self.set_text_color(100, 100, 100)
        self.cell(
            self.epw, 7,
            "Workforce Economics Assessment",
            new_x="LMARGIN",
            new_y="NEXT"
        )
        self.ln(8)

    def footer(self):
        self.set_y(-18)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(
            self.epw, 10,
            f"Page {self.page_no()} | Proven Impact | Confidential",
            align="C"
        )


def generate_pdf_report(assessment, results, output_path):

    pdf = RecruitmentReport()
    pdf.set_auto_page_break(auto=True, margin=25)
    pdf.set_margins(10, 10, 10)
    pdf.add_page()

    # Report title
    pdf.set_font("Helvetica", "B", 20)
    pdf.set_text_color(24, 49, 83)
    pdf.cell(
        pdf.epw, 12,
        "Recruitment Cost Assessment",
        new_x="LMARGIN",
        new_y="NEXT"
    )
    pdf.ln(5)

    # Assessment information
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(
        pdf.epw, 9,
        "Assessment Information",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    pdf.set_font("Helvetica", "", 10)

    details = [
        ("Role family", assessment["role_family"]),
        ("Reporting period", assessment["period"]),
        ("Total hires", str(assessment["hires"])),
        ("Average annual salary", f"GBP {assessment['annual_salary']:,.2f}"),
        ("Average days to fill", str(assessment["days_to_fill"])),
        ("Report generated", datetime.now().strftime("%d %B %Y"))
    ]

    for label, value in details:
        pdf.set_x(pdf.l_margin)
        pdf.cell(65, 8, str(label))
        pdf.cell(
            pdf.epw - 65, 8,
            str(value),
            new_x="LMARGIN",
            new_y="NEXT"
        )

    pdf.ln(8)

    # Recruitment cost breakdown
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(
        pdf.epw, 9,
        "Recruitment Cost Breakdown",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    first_col = pdf.epw * 0.64
    second_col = pdf.epw - first_col

    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(first_col, 9, "Cost category", border=1)
    pdf.cell(
        second_col, 9,
        "Amount (GBP)",
        border=1,
        align="R",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    breakdown = [
        ("Recruiting cost per hire", results["cost_per_hire"]),
        ("Interview cost per hire", results["interview_cost_per_hire"]),
        ("Vacancy cost per hire", results["vacancy_cost_per_hire"]),
        ("Onboarding cost per hire", assessment["onboarding_cost_per_hire"]),
        ("Early attrition cost per hire", results["early_attrition_cost"])
    ]

    pdf.set_font("Helvetica", "", 10)

    for label, amount in breakdown:
        pdf.cell(first_col, 9, label, border=1)
        pdf.cell(
            second_col, 9,
            f"{amount:,.2f}",
            border=1,
            align="R",
            new_x="LMARGIN",
            new_y="NEXT"
        )

    pdf.ln(6)

    # Total cost
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(24, 49, 83)

    pdf.cell(first_col, 12, "TOTAL RECRUITMENT COST", border=1)
    pdf.cell(
        second_col, 12,
        f"GBP {results['total_cost']:,.2f}",
        border=1,
        align="R",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    pdf.ln(12)

    # Methodology and assumptions
    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(
        pdf.epw, 9,
        "Methodology and Assumptions",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    pdf.set_font("Helvetica", "", 9)

    notes = [
        "Recruitment cost per hire uses external and internal recruiting costs divided by hires.",
        "Interview cost uses interview hours multiplied by the loaded hourly rate.",
        "Vacancy cost uses annual salary divided by 260 working days, multiplied by days to fill.",
        "Early attrition uses the employer-provided attrition rate.",
        "The vacancy value multiplier defaults to 1.0."
    ]

    for note in notes:
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(pdf.epw, 7, "- " + note)

    pdf.ln(5)

    pdf.set_font("Helvetica", "I", 9)
    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(
        pdf.epw,
        6,
        "Important: Results are estimates based on employer-provided "
        "figures and stated assumptions. They are not guaranteed "
        "savings, financial advice, or a promise of recruitment outcomes."
    )

    # Save report
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    pdf.output(str(output_path))

    return output_path
