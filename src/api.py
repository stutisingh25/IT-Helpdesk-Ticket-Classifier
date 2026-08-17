import sys
sys.path.append("D:/projects/mrc ai/src")

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict
from contextlib import asynccontextmanager
from data_preprocessing import clean_text, load_preprocessor
from utils import load_model
import re
import string

# Global variables for model and preprocessors
model = None
vectorizer = None
label_encoder = None


def load_model_components():
    """Load model and preprocessing components."""
    global model, vectorizer, label_encoder
    
    try:
        # Load model
        model = load_model("D:/projects/mrc ai/models/ticket_classifier.pkl")
        
        # Load preprocessors
        vectorizer, label_encoder = load_preprocessor(
            "D:/projects/mrc ai/models/vectorizer.pkl",
            "D:/projects/mrc ai/models/label_encoder.pkl"
        )
        
        print("Model and preprocessors loaded successfully")
        return True
    except Exception as e:
        print(f"Error loading model components: {e}")
        return False


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown events."""
    # Load model components on startup
    load_model_components()
    yield
    # Cleanup on shutdown (if needed)
    print("Shutting down API server...")


# Initialize FastAPI app with lifespan
app = FastAPI(
    title="IT Helpdesk Ticket Classifier API",
    description="API for classifying IT support tickets into categories",
    version="1.0.0",
    lifespan=lifespan
)


class TicketRequest(BaseModel):
    """Request model for ticket classification."""
    ticket: str
    
    model_config = ConfigDict(json_schema_extra={
        "example": {
            "ticket": "My laptop won't connect to WiFi"
        }
    })


class ClassificationResponse(BaseModel):
    """Response model for classification results."""
    ticket: str
    predicted_category: str
    confidence: float
    all_probabilities: dict
    
    model_config = ConfigDict(json_schema_extra={
        "example": {
            "ticket": "My laptop won't connect to WiFi",
            "predicted_category": "Network Issue",
            "confidence": 0.85,
            "all_probabilities": {
                "Access Request": 0.05,
                "Hardware Problem": 0.03,
                "Network Issue": 0.85,
                "Password Reset": 0.04,
                "Software Bug": 0.03
            }
        }
    })


class HealthResponse(BaseModel):
    """Response model for health check."""
    status: str
    is_model_loaded: bool
    categories: list
    
    model_config = ConfigDict(json_schema_extra={
        "example": {
            "status": "healthy",
            "is_model_loaded": True,
            "categories": ["Network Issue", "Password Reset", "Hardware Problem", "Software Bug", "Access Request"]
        }
    })


@app.get("/", response_model=dict)
async def root():
    """Root endpoint with API information."""
    return {
        "message": "IT Helpdesk Ticket Classifier API",
        "version": "1.0.0",
        "endpoints": {
            "/": "API information",
            "/health": "Health check",
            "/classify": "POST endpoint for ticket classification",
            "/docs": "Interactive API documentation"
        }
    }


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    categories = label_encoder.classes_.tolist() if label_encoder else []
    
    return HealthResponse(
        status="healthy" if model is not None else "unhealthy",
        is_model_loaded=model is not None,
        categories=categories
    )


@app.post("/classify", response_model=ClassificationResponse)
async def classify_ticket(request: TicketRequest):
    """
    Classify an IT support ticket into a category.
    
    Args:
        request: TicketRequest containing the ticket text
        
    Returns:
        ClassificationResponse with predicted category and confidence
    """
    if model is None or vectorizer is None or label_encoder is None:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded. Please check server status."
        )
    
    try:
        # Clean the ticket text
        cleaned_ticket = clean_text(request.ticket)
        
        # Vectorize the ticket
        ticket_tfidf = vectorizer.transform([cleaned_ticket])
        
        # Get prediction
        prediction = model.predict(ticket_tfidf)[0]
        predicted_category = label_encoder.inverse_transform([prediction])[0]
        
        # Get prediction probabilities
        probabilities = model.predict_proba(ticket_tfidf)[0]
        
        # Create probability dictionary
        prob_dict = {}
        for i, category in enumerate(label_encoder.classes_):
            prob_dict[category] = float(probabilities[i])
        
        # Get confidence for predicted category
        confidence = prob_dict[predicted_category]
        
        return ClassificationResponse(
            ticket=request.ticket,
            predicted_category=predicted_category,
            confidence=confidence,
            all_probabilities=prob_dict
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error during classification: {str(e)}"
        )


@app.get("/categories")
async def get_categories():
    """Get list of available categories."""
    if label_encoder is None:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded. Please check server status."
        )
    
    return {
        "categories": label_encoder.classes_.tolist(),
        "count": len(label_encoder.classes_)
    }


if __name__ == "__main__":
    import uvicorn
    
    # Load model components before starting server
    if load_model_components():
        print("Starting API server...")
        uvicorn.run(app, host="127.0.0.1", port=8002)
    else:
        print("Failed to load model components. Server not started.")