"""Configuration and constants for the support agent"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = "gemini-2.5-flash-preview-09-2025"
EMBEDDING_MODEL = "text-embedding-004"

# Vector Database Configuration
CHROMA_DB_DIR = os.getenv("CHROMA_DB_DIR", "./chroma_db")
CHROMA_COLLECTION_NAME = "support_kb"

# RAG Pipeline Configuration
CHUNK_SIZE = 400
CHUNK_OVERLAP = 40
TOP_K_CHUNKS = int(os.getenv("TOP_K_CHUNKS", "3"))

# Escalation Configuration
CONFIDENCE_THRESHOLD = float(os.getenv("CONFIDENCE_THRESHOLD", "0.40"))
SENSITIVE_KEYWORDS = [
    "billing", "refund", "charge", "payment", "legal",
    "lawsuit", "account", "security breach", "fraud",
    "delete", "cancel subscription"
]

# Persona Classification
PERSONAS = {
    "Technical Expert": {
        "description": "Uses technical terminology, requests APIs/logs/configs",
        "keywords": ["api", "config", "log", "debug", "error code", "parameter", "endpoint", "authentication"]
    },
    "Frustrated User": {
        "description": "Emotional language, urgency, frustration",
        "keywords": ["urgent", "frustrated", "angry", "annoyed", "help", "please", "asap", "immediately"]
    },
    "Business Executive": {
        "description": "Outcome-focused, business impact, concise",
        "keywords": ["business", "impact", "timeline", "roi", "operations", "uptime", "productivity"]
    }
}

# Response Templates
RESPONSE_TEMPLATES = {
    "Technical Expert": {
        "system_prompt": (
            "You are a Senior Systems Engineer. Provide clear root-cause analysis, "
            "configuration specifications, and precise API pathways or code blocks. "
            "Keep technical descriptions exact and structured. Include step-by-step "
            "troubleshooting and specific technical details."
        ),
        "tone": "technical, precise, detailed"
    },
    "Frustrated User": {
        "system_prompt": (
            "You are a deeply empathetic, reassuring Customer Care Specialist. "
            "Begin with genuine validation of their difficulty and inconvenience. "
            "Use straightforward, simple, and reassuring language. Provide clear, "
            "action-oriented bullet points. Avoid confusing jargon and be supportive."
        ),
        "tone": "empathetic, warm, simple"
    },
    "Business Executive": {
        "system_prompt": (
            "You are a concise Client Relations Director. Focus on direct business outcomes, "
            "operational impact summaries, and estimated resolution timelines. Keep responses "
            "extremely brief and professional. Provide ROI insights and minimal technical details."
        ),
        "tone": "professional, concise, business-focused"
    }
}

# Escalation Reasons
ESCALATION_REASONS = {
    "low_confidence": "Retrieved information has low confidence score",
    "no_documents": "No relevant documents found in knowledge base",
    "sensitive_topic": "Issue involves sensitive topics (billing, legal, security)",
    "repeated_frustration": "Customer shows repeated frustration across multiple turns",
    "unresolvable": "Issue cannot be resolved with available documentation"
}

# Data Directory
DATA_DIR = "./data"

# Application Settings
MAX_TURNS = 5
TEMPERATURE = 0.2
