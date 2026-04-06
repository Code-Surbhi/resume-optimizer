"""
Test Groq API using OpenAI-compatible interface
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("❌ ERROR: GROQ_API_KEY not found in .env file!")
    exit(1)

print("✅ API key loaded successfully!")
print(f"Key starts with: {api_key[:10]}...")

# Initialize Groq client using OpenAI interface
client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

print("\n🚀 Testing Groq API...\n")

try:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # ← UPDATED MODEL
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant that writes professional resume bullet points."
            },
            {
                "role": "user",
                "content": "Write one professional resume bullet point for a software engineer who built a chatbot."
            }
        ],
        temperature=0.7,
        max_tokens=150
    )
    
    ai_message = response.choices[0].message.content
    
    print("✅ SUCCESS! Groq API is working!\n")
    print("=" * 50)
    print("AI Generated Bullet Point:")
    print("=" * 50)
    print(ai_message)
    print("=" * 50)
    
except Exception as e:
    print(f"❌ ERROR: {e}")