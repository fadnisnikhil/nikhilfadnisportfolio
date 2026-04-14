#!/usr/bin/env python3
"""Generate Nikhil_Fadnis_2026_Cover_Letter.pdf (run from repo root)."""
from datetime import date
from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "Nikhil_Fadnis_2026_Cover_Letter.pdf"

PARAS = [
    "Dear Hiring Manager,",
    "",
    "I am writing to express my interest in senior delivery and program leadership roles where "
    "technology execution, governance, and measurable business outcomes matter. With more than "
    "thirteen years in global delivery, I lead large-scale programs spanning engineering, quality, "
    "and product operations across multi-regional teams, and I own outcomes from strategy through "
    "execution.",
    "",
    "Currently I serve as Senior Delivery Lead at HMH Tech India, where I spearhead delivery for "
    "K-12 EdTech platforms and integrated AI-driven agentic flows. My work connects product intent "
    "with engineering reality: roadmaps, dependency maps, release trains, and executive-ready "
    "narratives. On AI initiatives, I am fluent in what it takes to ship LLM-enabled and agentic "
    "experiences at scale: evaluation harnesses, guardrails, human-in-the-loop checkpoints, prompt "
    "and tool contracts, latency and cost trade-offs, and the operating rhythm to move pilots into "
    "production without compromising safety or compliance.",
    "",
    "Previously at Globant, I directed engineering governance for Warner Bros. Discovery across "
    "mobile, OTT, and platform lines with 120+ engineers; defined global QA and operations strategy "
    "for NBCUniversal's European OTT footprint across twelve markets; and led quality engineering "
    "for HSBC global mobile banking across multiple markets with accessibility (WCAG) and automation "
    "at bank-grade scale. Earlier roles strengthened my foundation in data pipelines, automation, "
    "IoT, and enterprise delivery with organizations including Amdocs, Cognizant, and Syntel.",
    "",
    "I bring program delivery leadership, engineering governance, agile cadence, stakeholder "
    "management, and a practical understanding of quality, automation, and AI product delivery. "
    "I would welcome the opportunity to discuss how I can contribute to your team's roadmap.",
    "",
    "Thank you for your consideration.",
    "",
    "Sincerely,",
    "",
    "Nikhil Fadnis",
]


def main() -> None:
    dated = date.today().strftime("%B %d, %Y")
    pdf = FPDF(format="letter")
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.set_margins(22, 22, 22)
    pdf.add_page()

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 6, "Nikhil Fadnis", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 5, "Senior Delivery Lead | AI Program Manager | Technical Leadership", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.cell(0, 5, "Pune, Maharashtra, India", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.cell(0, 5, "linkedin.com/in/nikhilfadnis2905", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(8)

    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 6, dated, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(10)

    for block in PARAS:
        if block == "":
            pdf.ln(5)
            continue
        pdf.multi_cell(0, 6, block)
        pdf.ln(2)

    pdf.output(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
