
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from rag_pipeline import generate_answer, format_timestamp

# Create FastAPI application
app = FastAPI(
    title="CWH AI Teaching Assistant",
    version="1.0.0"
)

# Allow our future React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_methods=["*"],
    allow_headers=["*"]
)


# Request model
class QuestionRequest(BaseModel):
    question: str


# Home endpoint
@app.get("/")
def home():

    return {
        "project": "CWH AI Teaching Assistant",
        "status": "running",
        "lectures": 14,
        "chunks": 2594,
        "model": "qwen2.5:3b"
    }


# Question answering endpoint
@app.post("/ask")
def ask_question(request: QuestionRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:

        # Execute existing RAG pipeline
        answer, sources, response_time = generate_answer(
            question
        )

        references = []

        # Prepare lecture references
        for i, source in enumerate(sources, 1):

            references.append({
                "source_id": i,
                "video_id": source["video_id"],
                "video_name": source["video_name"],
                "language": source["language"],
                "start": format_timestamp(source["start"]),
                "end": format_timestamp(source["end"]),
                "similarity": round(source["similarity"], 4)
            })

        # Return JSON response
        return {
            "question": question,
            "answer": answer,
            "sources": references,
            "response_time": round(response_time, 2)
        }

    except Exception as error:

        print("RAG error:", error)

        raise HTTPException(
            status_code=500,
            detail="Failed to generate an answer."
        )
