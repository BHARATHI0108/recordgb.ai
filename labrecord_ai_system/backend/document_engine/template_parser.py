import pdfplumber
import re


def extract_experiment_data(pdf_path):

    text = ""

    # Extract text from PDF
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    # Split into lines
    lines = text.split("\n")

    # -------------------------------
    # Experiment detection
    # -------------------------------

    experiment = "Unknown Experiment"

    ignore_words = ["date", "name", "reg", "register", "dept"]

    for i, line in enumerate(lines):
        if "aim" in line.lower():

            # Search upward for title
            for j in range(i - 1, -1, -1):
                candidate = lines[j].strip()

                if candidate == "":
                    continue

                if any(word in candidate.lower() for word in ignore_words):
                    continue

                experiment = candidate
                break

            break

    # -------------------------------
    # Aim extraction
    # -------------------------------

    aim_match = re.search(
        r"Aim\s*[:-]?\s*(.+?)(Algorithm|Procedure|Program)",
        text,
        re.IGNORECASE | re.DOTALL
    )

    aim = aim_match.group(1).strip() if aim_match else "Aim not found"

    # -------------------------------
    # Algorithm extraction
    # -------------------------------

    algo_match = re.search(
        r"Algorithm\s*[:-]?\s*(.+?)(Program|Flowchart|Output)",
        text,
        re.IGNORECASE | re.DOTALL
    )

    algorithm = algo_match.group(1).strip() if algo_match else "Algorithm not found"

    return {
        "experiment": experiment,
        "aim": aim,
        "algorithm": algorithm
    }