
import os
import pandas as pd

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak
)

# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

os.makedirs("reports", exist_ok=True)

pdf_path = "reports/Data_Quality_Report.pdf"
csv_path = "reports/data_quality_summary.csv"

# --------------------------------------------------
# 2. DATA QUALITY SUMMARY
# --------------------------------------------------

report_data = [
    {
        "Dataset": "Sales Transactions",
        "Total Records": 1000,
        "Missing Values": 0,
        "Duplicate Rows": 0,
        "Issues Found": "888 category mismatches",
        "Action Taken": "Corrected using Product Catalogue"
    },
    {
        "Dataset": "Product Catalogue",
        "Total Records": 50,
        "Missing Values": 0,
        "Duplicate Rows": 0,
        "Issues Found": "No major issues",
        "Action Taken": "Validated and retained"
    },
    {
        "Dataset": "Customer Profiles",
        "Total Records": 200,
        "Missing Values": 0,
        "Duplicate Rows": 0,
        "Issues Found": "42 invalid date sequences",
        "Action Taken": "Flagged for review"
    }
]

report = pd.DataFrame(report_data)

report.to_csv(csv_path, index=False)

# --------------------------------------------------
# 3. PDF DOCUMENT SETUP
# --------------------------------------------------

doc = SimpleDocTemplate(
    pdf_path,
    pagesize=A4,
    rightMargin=45,
    leftMargin=45,
    topMargin=48,
    bottomMargin=48
)

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="MainTitle",
    parent=styles["Title"],
    fontSize=23,
    leading=30,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#17365D"),
    spaceAfter=15
))

styles.add(ParagraphStyle(
    name="SectionHeading",
    parent=styles["Heading2"],
    fontSize=15,
    leading=20,
    textColor=colors.HexColor("#1F4E79"),
    spaceBefore=10,
    spaceAfter=10
))

styles.add(ParagraphStyle(
    name="SubHeading",
    parent=styles["Heading3"],
    fontSize=11,
    leading=15,
    textColor=colors.HexColor("#365F91"),
    spaceBefore=8,
    spaceAfter=6
))

styles.add(ParagraphStyle(
    name="ReportBody",
    parent=styles["BodyText"],
    fontSize=9.5,
    leading=15,
    spaceAfter=9
))

styles.add(ParagraphStyle(
    name="SmallText",
    parent=styles["BodyText"],
    fontSize=8,
    leading=11
))

content = []

# --------------------------------------------------
# 4. PAGE FOOTER
# --------------------------------------------------

def add_footer(canvas, document):
    canvas.saveState()

    canvas.setStrokeColor(colors.HexColor("#B4C6E7"))
    canvas.line(45, 35, A4[0] - 45, 35)

    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)

    canvas.drawString(
        45, 22,
        "Week 1 - Data Audit and Cleaning Project"
    )

    canvas.drawRightString(
        A4[0] - 45, 22,
        f"Page {document.page}"
    )

    canvas.restoreState()


# --------------------------------------------------
# 5. TABLE DESIGN FUNCTION
# --------------------------------------------------

def create_table(data, widths=None):

    table = Table(data, colWidths=widths, repeatRows=1)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#17365D")),

        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),

        ("FONTSIZE", (0, 0), (-1, -1), 8),

        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),

        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),

        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#EAF0F8")]),

        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))

    return table


# --------------------------------------------------
# PAGE 1: COVER AND EXECUTIVE SUMMARY
# --------------------------------------------------

content.append(Spacer(1, 65))

content.append(Paragraph(
    "DATA QUALITY &amp;<br/>DATA CLEANING REPORT",
    styles["MainTitle"]
))

content.append(Paragraph(
    "Week 1 Internship Project",
    ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        alignment=TA_CENTER,
        fontSize=13,
        textColor=colors.grey,
        spaceAfter=30
    )
))

content.append(Spacer(1, 20))

content.append(Paragraph(
    "1. Executive Summary",
    styles["SectionHeading"]
))

content.append(Paragraph(
    "This report documents the data audit, validation and cleaning "
    "activities performed on three business datasets: Sales Transactions, "
    "Product Catalogue and Customer Profiles.",
    styles["ReportBody"]
))

content.append(Paragraph(
    "The primary objective was to identify data quality issues, "
    "validate records, improve consistency and prepare reliable "
    "datasets for further business analysis.",
    styles["ReportBody"]
))

summary_data = [
    ["Metric", "Result"],
    ["Datasets Audited", "3"],
    ["Total Records", "1,250"],
    ["Missing Values", "0"],
    ["Duplicate Rows", "0"],
    ["Sales Category Mismatches Corrected", "888"],
    ["Customer Records Flagged for Review", "42"]
]

content.append(create_table(
    summary_data,
    [260, 180]
))

content.append(Spacer(1, 20))

content.append(Paragraph(
    "Overall Outcome",
    styles["SubHeading"]
))

content.append(Paragraph(
    "The sales dataset was corrected using product catalogue "
    "information. Customer date inconsistencies were identified "
    "and flagged for investigation. The product catalogue passed "
    "the performed validation checks.",
    styles["ReportBody"]
))

content.append(PageBreak())

# --------------------------------------------------
# PAGE 2: DATASET OVERVIEW AND AUDIT METHODOLOGY
# --------------------------------------------------

content.append(Paragraph(
    "2. Dataset Overview",
    styles["SectionHeading"]
))

dataset_data = [
    ["Dataset", "Records", "Columns", "Primary Identifier"],
    ["Sales Transactions", "1,000", "11", "Transaction_ID"],
    ["Product Catalogue", "50", "7", "Product_ID"],
    ["Customer Profiles", "200", "10", "Customer_ID"]
]

content.append(create_table(
    dataset_data,
    [145, 65, 65, 165]
))

content.append(Spacer(1, 15))

content.append(Paragraph(
    "2.1 Data Audit Methodology",
    styles["SubHeading"]
))

methodology = [
    "<b>Missing Value Analysis:</b> Checked every column for missing values.",
    "<b>Duplicate Analysis:</b> Checked complete duplicate rows and duplicate primary identifiers.",
    "<b>Data Type Validation:</b> Inspected column data types and converted date columns into datetime format.",
    "<b>Date Validation:</b> Checked whether customer last purchase dates occurred before first purchase dates.",
    "<b>Numerical Validation:</b> Checked sales quantities, prices, discounts, product values, stock and customer metrics.",
    "<b>Categorical Validation:</b> Inspected distinct values in category, channel, city and customer demographic columns.",
    "<b>Referential Integrity:</b> Checked whether sales Product_ID and Customer_ID values existed in their respective master datasets.",
    "<b>Category Consistency:</b> Compared sales product categories with the product catalogue."
]

for item in methodology:
    content.append(Paragraph(
        "• " + item,
        styles["ReportBody"]
    ))

content.append(Paragraph(
    "2.2 Initial Audit Results",
    styles["SubHeading"]
))

audit_data = [
    ["Validation Check", "Sales", "Products", "Customers"],
    ["Missing Values", "0", "0", "0"],
    ["Duplicate Rows", "0", "0", "0"],
    ["Duplicate Primary IDs", "0", "0", "0"],
    ["Invalid Numeric Values", "0", "0", "0"],
]

content.append(create_table(
    audit_data,
    [180, 85, 85, 90]
))

content.append(PageBreak())

# --------------------------------------------------
# PAGE 3: DETAILED FINDINGS
# --------------------------------------------------

content.append(Paragraph(
    "3. Detailed Data Quality Findings",
    styles["SectionHeading"]
))

content.append(Paragraph(
    "3.1 Sales Transactions Dataset",
    styles["SubHeading"]
))

content.append(Paragraph(
    "The sales dataset contained 1,000 transaction records. "
    "No missing values, duplicate rows or duplicate Transaction_ID "
    "values were identified. Numerical checks for units, unit price "
    "and discount percentage also passed.",
    styles["ReportBody"]
))

content.append(Paragraph(
    "<b>Issue identified:</b> 888 records contained product categories "
    "that did not match the corresponding Product_ID in the Product Catalogue.",
    styles["ReportBody"]
))

content.append(Paragraph(
    "3.2 Product Catalogue Dataset",
    styles["SubHeading"]
))

content.append(Paragraph(
    "The product catalogue contained 50 records and 7 columns. "
    "No missing values, duplicate rows, duplicate Product_ID values "
    "or invalid numerical values were identified. The catalogue "
    "was retained without modifications.",
    styles["ReportBody"]
))

content.append(Paragraph(
    "3.3 Customer Profiles Dataset",
    styles["SubHeading"]
))

content.append(Paragraph(
    "The customer dataset contained 200 records. No missing values, "
    "duplicate rows or duplicate Customer_ID values were identified. "
    "Date columns were converted to datetime format for validation.",
    styles["ReportBody"]
))

content.append(Paragraph(
    "<b>Issue identified:</b> 42 customer records had a "
    "Last_Purchase_Date earlier than their First_Purchase_Date. "
    "These records represent 21% of the customer dataset.",
    styles["ReportBody"]
))

content.append(Paragraph(
    "Further investigation showed that all 42 affected customers "
    "had one or more recorded orders. Therefore, these records "
    "could not simply be classified as customers without purchase history.",
    styles["ReportBody"]
))

content.append(Paragraph(
    "3.4 Referential Integrity",
    styles["SubHeading"]
))

content.append(Paragraph(
    "All Product_ID values and Customer_ID values referenced in "
    "the sales dataset were found in their corresponding master "
    "datasets. No unmatched product or customer identifiers were identified.",
    styles["ReportBody"]
))

content.append(PageBreak())

# --------------------------------------------------
# PAGE 4: CLEANING PROCESS AND RESULTS
# --------------------------------------------------

content.append(Paragraph(
    "4. Data Cleaning Process",
    styles["SectionHeading"]
))

content.append(Paragraph(
    "4.1 Sales Category Correction",
    styles["SubHeading"]
))

content.append(Paragraph(
    "The Product Catalogue was selected as the source of truth "
    "for product categories. A mapping was created using Product_ID "
    "and applied to the sales dataset. This ensured that every "
    "transaction used the category associated with its product.",
    styles["ReportBody"]
))

comparison_data = [
    ["Metric", "Before Cleaning", "After Cleaning"],
    ["Sales Records", "1,000", "1,000"],
    ["Category Mismatches", "888", "0"],
    ["Missing Categories", "0", "0"]
]

content.append(create_table(
    comparison_data,
    [150, 140, 140]
))

content.append(Spacer(1, 12))

content.append(Paragraph(
    "4.2 Corrected Sales Category Distribution",
    styles["SubHeading"]
))

category_data = [
    ["Product Category", "Transaction Records"],
    ["Electronics", "280"],
    ["Beauty", "200"],
    ["Home", "180"],
    ["Apparel", "180"],
    ["Grocery", "160"],
    ["Total", "1,000"]
]

content.append(create_table(
    category_data,
    [250, 180]
))

content.append(Spacer(1, 12))

content.append(Paragraph(
    "4.3 Customer Date Validation",
    styles["SubHeading"]
))

customer_data = [
    ["Validation Status", "Customer Records"],
    ["Valid", "158"],
    ["Review Required", "42"],
    ["Total", "200"]
]

content.append(create_table(
    customer_data,
    [250, 180]
))

content.append(Spacer(1, 10))

content.append(Paragraph(
    "The original customer dates were preserved because the correct "
    "dates could not be independently verified. A new column named "
    "Date_Validation_Status was added to identify records requiring review.",
    styles["ReportBody"]
))

content.append(Paragraph(
    "4.4 Product Catalogue Cleaning",
    styles["SubHeading"]
))

content.append(Paragraph(
    "The product catalogue passed all performed checks. A separate "
    "cleaned copy was saved without changing the original records.",
    styles["ReportBody"]
))

content.append(PageBreak())

# --------------------------------------------------
# PAGE 5: LIMITATIONS, RECOMMENDATIONS AND CONCLUSION
# --------------------------------------------------

content.append(Paragraph(
    "5. Limitations and Recommendations",
    styles["SectionHeading"]
))

content.append(Paragraph(
    "5.1 Limitations",
    styles["SubHeading"]
))

content.append(Paragraph(
    "• The correct purchase dates for the 42 affected customer records "
    "could not be determined from the available datasets.<br/>"
    "• The customer date inconsistencies remain unresolved and require "
    "verification against the original business records.<br/>"
    "• The corrected sales categories depend on the assumption that "
    "the Product Catalogue is the authoritative source for product categories.",
    styles["ReportBody"]
))

content.append(Paragraph(
    "5.2 Recommendations",
    styles["SubHeading"]
))

content.append(Paragraph(
    "1. Implement date validation rules during customer data entry.<br/>"
    "2. Maintain a single authoritative product catalogue for category information.<br/>"
    "3. Perform regular duplicate and missing value checks.<br/>"
    "4. Validate foreign key relationships before integrating datasets.<br/>"
    "5. Maintain data quality logs to track corrections and unresolved issues.<br/>"
    "6. Investigate flagged customer records before using them in business reporting.",
    styles["ReportBody"]
))

content.append(Paragraph(
    "6. Final Conclusion",
    styles["SectionHeading"]
))

content.append(Paragraph(
    "The Week 1 data audit and cleaning project successfully "
    "examined three business datasets containing 1,250 records. "
    "The process identified inconsistencies, validated key fields "
    "and improved the reliability of the sales transaction data.",
    styles["ReportBody"]
))

content.append(Paragraph(
    "A total of 888 sales category mismatches were corrected using "
    "the Product Catalogue. The 42 customer date inconsistencies "
    "were retained and clearly flagged for further investigation. "
    "The product catalogue passed the performed validation checks.",
    styles["ReportBody"]
))

content.append(Paragraph(
    "Three cleaned datasets and supporting reports were generated "
    "and saved for further analysis.",
    styles["ReportBody"]
))

content.append(Spacer(1, 25))

content.append(Paragraph(
    "<b>Project Status: Data Audit and Cleaning Completed</b>",
    ParagraphStyle(
        "FinalStatus",
        parent=styles["Normal"],
        alignment=TA_CENTER,
        fontSize=11,
        textColor=colors.HexColor("#1F4E79")
    )
))

# --------------------------------------------------
# 6. GENERATE PDF
# --------------------------------------------------

doc.build(
    content,
    onFirstPage=add_footer,
    onLaterPages=add_footer
)

print("\nDetailed Data Quality Report generated successfully!")
print("PDF Location:", pdf_path)
print("CSV Location:", csv_path)
