from fastapi import FastAPI, UploadFile, File
from backend.document_engine.template_parser import extract_experiment_data
from backend.ai_engine.algorithm_generator import generate_algorithm
from backend.ai_engine.variation_generator import generate_variation
from backend.diagram_engine.diagram_generator import generate_flowchart
from backend.output_engine.capture import generate_output_capture
from backend.document_engine.pdf_builder import build_pdf
app = FastAPI(title="Lab Record AI System")

@app.get("/")
def home():
    return {"message": "Lab Record AI System Running"}

@app.post("/generate-record")
async def generate_record(file: UploadFile = File(...)):

    upload_path = f"storage/uploads/{file.filename}"

    with open(upload_path, "wb") as f:
        content = await file.read()
        f.write(content)

    # Extract data from uploaded record
    experiment_data = extract_experiment_data(upload_path)

    algorithm = generate_algorithm()
    variation = generate_variation()
    diagram = generate_flowchart()
    output = generate_output_capture()

    pdf = build_pdf(algorithm, variation, diagram, output)

    return {
        "experiment_detected": experiment_data,
        "generated_pdf": pdf
    }