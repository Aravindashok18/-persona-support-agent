"""Persona classification module using Gemini structured output"""

import os
import json
from google import genai
from google.genai import types
from src.config import GEMINI_API_KEY, GEMINI_MODEL

def classify_customer_persona(user_message: str) -> dict:
    """
    Analyzes the user's message and classifies it into one of three target personas.
    
    Args:
        user_message: The customer's input message
        
    Returns:
        dict: Contains persona, confidence, and reasoning
    """
    
    # Initialize the Gemini GenAI Client
    client = genai.Client(api_key=GEMINI_API_KEY)

    system_instruction = (
        "You are an advanced classification engine. Your task is to analyze the "
        "sentiment, vocabulary, and tone of an incoming support message and classify "
        "it into exactly one of three customer personas:\n\n"
        
        "1. 'Technical Expert': \n"
        "   - Uses technical terminology (APIs, configs, logs, error codes)\n"
        "   - Requests code blocks, parameters, or system details\n"
        "   - Seeks detailed explanations with technical accuracy\n\n"
        
        "2. 'Frustrated User': \n"
        "   - Uses emotional language (exclamation marks, urgency markers)\n"
        "   - Mentions repeated failed attempts or inconvenience\n"
        "   - Time-sensitive or urgent tone\n\n"
        
        "3. 'Business Executive': \n"
        "   - Focuses on business impact and outcomes\n"
        "   - Interested in timelines, ROI, and operational metrics\n"
        "   - Prefers concise, professional communication\n\n"
        
        "Analyze the message carefully and provide your evaluation strictly in the "
        "requested JSON structure. Be precise with your confidence score (0-1 range)."
    )

    # Define structured schema output
    response_schema = {
        "type": "OBJECT",
        "properties": {
            "persona": {
                "type": "STRING",
                "enum": ["Technical Expert", "Frustrated User", "Business Executive"]
            },
            "confidence": {
                "type": "NUMBER",
                "description": "Confidence score between 0 and 1"
            },
            "reasoning": {
                "type": "STRING",
                "description": "Explanation for the classification"
            }
        },
        "required": ["persona", "confidence", "reasoning"]
    }

    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=user_message,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                response_mime_type="application/json",
                response_schema=response_schema,
                temperature=0.1
            )
        )

        result = json.loads(response.text)
        return result
    
    except Exception as e:
        print(f"Error in persona classification: {e}")
        # Default to Technical Expert if classification fails
        return {
            "persona": "Technical Expert",
            "confidence": 0.5,
            "reasoning": f"Classification error, defaulting to Technical Expert. Error: {str(e)}"
        }


def get_persona_instructions(persona: str) -> dict:
    """
    Get system instructions tailored to the detected persona.
    
    Args:
        persona: The classified persona type
        
    Returns:
        dict: Contains system prompt and tone information
    """
    from src.config import RESPONSE_TEMPLATES
    
    return RESPONSE_TEMPLATES.get(
        persona,
        RESPONSE_TEMPLATES["Technical Expert"]
    )
