"""
AI Service for generating email replies
Uses Groq API (Free & Fast) to generate professional email responses
"""

import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq client (Free API)
client = Groq(api_key=os.getenv('GROQ_API_KEY'))


def generate_reply(email_text: str, tone: str, length: str, language: str = "English") -> str:
    """
    Generate a professional email reply using Groq API
    
    Args:
        email_text: The original email to reply to
        tone: Desired tone (Professional, Friendly, Formal, Apologetic)
        length: Desired length (Short, Medium, Long)
        language: Language for reply (English, Hindi, Marathi)
    
    Returns:
        Generated email reply as string
    """
    
    # Define length guidelines
    length_instructions = {
        'Short': '1-2 short paragraphs, concise and direct',
        'Medium': '2-3 paragraphs with adequate detail',
        'Long': '3-4 paragraphs with comprehensive information'
    }
    
    # Define tone guidelines
    tone_instructions = {
        'Professional': 'professional and business-appropriate',
        'Friendly': 'warm and approachable while maintaining professionalism',
        'Formal': 'highly respectful with traditional business language',
        'Apologetic': 'understanding and apologetic, acknowledging concerns'
    }
    
    # Language instruction
    language_instruction = ""
    if language == "Hindi":
        language_instruction = "Write the entire reply in Hindi (हिंदी में लिखें)."
    elif language == "Marathi":
        language_instruction = "Write the entire reply in Marathi (मराठीत लिहा)."
    else:
        language_instruction = "Write the reply in English."
    
    # Build the prompt
    prompt = f"""You are a professional email assistant. Generate a clear, polite, and professional email reply.

Instructions:
- {language_instruction}
- Understand the email context carefully
- Write a response that directly answers the message
- Keep the tone: {tone_instructions.get(tone, 'professional')}
- Keep the length: {length_instructions.get(length, '2-3 paragraphs')}
- Be polite and professional
- Do not repeat the original email
- Format the reply like a real email (no subject line needed)
- Start with an appropriate greeting
- End with an appropriate closing

Email to reply to:
{email_text}

Generate the reply now:"""
    
    try:
        # Call Groq API (Free & Fast)
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # Latest working model
            messages=[
                {"role": "system", "content": "You are a professional email writing assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=500
        )
        
        # Extract the generated reply
        reply = response.choices[0].message.content.strip()
        return reply
        
    except Exception as e:
        raise Exception(f"Error generating reply: {str(e)}")


def generate_multiple_replies(email_text: str, tone: str, length: str, language: str = "English", count: int = 3) -> list:
    """
    Generate multiple email reply variations
    
    Args:
        email_text: The original email to reply to
        tone: Desired tone
        length: Desired length
        language: Language for replies
        count: Number of variations to generate (default: 3)
    
    Returns:
        List of generated email replies
    """
    replies = []
    
    for i in range(count):
        try:
            reply = generate_reply(email_text, tone, length, language)
            replies.append(reply)
            print(f"Generated reply {i+1}/{count}")
        except Exception as e:
            print(f"Error generating reply {i+1}: {str(e)}")
            continue
    
    return replies
