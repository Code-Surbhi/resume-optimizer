"""
Flask API server for Resume Optimizer
Uses Groq AI (via OpenAI-compatible interface) to generate optimized resume bullets
Completely FREE - runs on Groq's free tier (14,400 requests/day)
"""

import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env file
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Enable CORS so React frontend (localhost:3000) can talk to Flask (localhost:5000)
CORS(app)

# Initialize Groq client using OpenAI-compatible interface
# This connects to Groq's API using the free llama-3.3-70b model
groq_client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)


@app.route('/health', methods=['GET'])
def health_check():
    """
    Simple health check endpoint to verify the server is running
    
    Usage: GET http://localhost:5000/health
    
    Returns:
        JSON with status message
    """
    return jsonify({
        "status": "healthy",
        "message": "Resume Optimizer API is running! 🚀",
        "ai_model": "llama-3.3-70b-versatile (Groq - FREE)"
    })


@app.route('/optimize', methods=['POST'])
def optimize_resume():
    """
    Main API endpoint that optimizes resume bullets using AI
    
    Expected JSON input:
    {
        "resume": "Your current resume text here...",
        "job_description": "The job posting text here..."
    }
    
    Returns JSON:
    {
        "success": true,
        "optimized_bullets": ["bullet 1", "bullet 2", ...],
        "original_response": "full AI response"
    }
    """
    
    try:
        # Step 1: Get JSON data from the request
        data = request.get_json()
        
        # Step 2: Validate that we received data
        if not data:
            return jsonify({
                "success": False,
                "error": "No data provided. Send JSON with 'resume' and 'job_description' fields."
            }), 400
        
        # Step 3: Extract resume and job description
        resume_text = data.get('resume', '')
        job_description = data.get('job_description', '')
        
        # Step 4: Validate both fields are present
        if not resume_text or not job_description:
            return jsonify({
                "success": False,
                "error": "Both 'resume' and 'job_description' are required"
            }), 400
        
        # Step 5: Log the request (for debugging)
        print(f"\n{'='*60}")
        print("📥 New optimization request received")
        print(f"{'='*60}")
        print(f"Resume length: {len(resume_text)} characters")
        print(f"Job description length: {len(job_description)} characters")
        
        # Step 6: Create the AI system prompt (instructions for the AI)
        system_prompt = """You are an expert resume writer and career coach with 15+ years of experience.

Your job is to analyze a person's current resume and a job description, then generate 5-7 optimized, tailored bullet points that will help them get hired.

Guidelines for bullet points:
1. Highlight relevant skills from the resume that match the job requirements
2. Use strong action verbs (Led, Developed, Implemented, Architected, Spearheaded, etc.)
3. Include measurable results when possible (percentages, numbers, dollar amounts, time saved)
4. Match keywords from the job description naturally (for ATS systems)
5. Follow this format: "Action Verb + What You Did + Measurable Result"
6. Make them specific and achievement-focused, not just responsibility lists
7. Each bullet should be 1-2 lines maximum

Return ONLY the bullet points, one per line, starting with a dash (-).
Do not include any introduction, explanation, or conclusion."""

        # Step 7: Create the user prompt with actual resume and job data
        user_prompt = f"""
CURRENT RESUME:
{resume_text}

TARGET JOB DESCRIPTION:
{job_description}

Based on the above, generate 5-7 optimized resume bullet points that are specifically tailored to this job:
"""

        # Step 8: Call Groq AI
        print("🤖 Calling Groq AI (llama-3.3-70b-versatile)...")
        
        response = groq_client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # FREE Groq model
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,      # 0 = deterministic, 1 = creative (0.7 is balanced)
            max_tokens=1000,      # Maximum length of response
            top_p=0.9,           # Nucleus sampling for quality
        )
        
        # Step 9: Extract the AI's response
        ai_response = response.choices[0].message.content
        
        print(f"✅ AI response received ({len(ai_response)} characters)")
        
        # Step 10: Parse bullet points from the response
        # Try to find lines starting with dash (-)
        bullets = [
            line.strip().lstrip('-').strip() 
            for line in ai_response.split('\n') 
            if line.strip().startswith('-')
        ]
        
        # If no dashes found, split by newlines and filter empty lines
        if not bullets:
            bullets = [
                line.strip() 
                for line in ai_response.split('\n') 
                if line.strip() and len(line.strip()) > 10  # Ignore very short lines
            ]
        
        # Step 11: Log success
        print(f"✅ Successfully generated {len(bullets)} bullet points")
        print(f"{'='*60}\n")
        
        # Step 12: Return the results
        return jsonify({
            "success": True,
            "optimized_bullets": bullets,
            "bullet_count": len(bullets),
            "original_response": ai_response,  # Include full response for debugging
            "model_used": "llama-3.3-70b-versatile"
        })
    
    except Exception as e:
        # Error handling
        error_message = str(e)
        print(f"\n❌ ERROR occurred:")
        print(f"{'='*60}")
        print(error_message)
        print(f"{'='*60}\n")
        
        return jsonify({
            "success": False,
            "error": error_message,
            "error_type": type(e).__name__
        }), 500


# Start the Flask development server
if __name__ == '__main__':
    # Print startup banner
    print("\n" + "="*60)
    print("🚀 Resume Optimizer API Server Starting...")
    print("="*60)
    print("📍 Server URL: http://localhost:5000")
    print("📍 Health check: http://localhost:5000/health")
    print("📍 Optimize endpoint: POST http://localhost:5000/optimize")
    print("🤖 AI Model: llama-3.3-70b-versatile (Groq)")
    print("💰 Cost: $0.00 (FREE tier - 14,400 requests/day)")
    print("="*60)
    print("\n✅ Ready to accept requests!")
    print("Press CTRL+C to stop the server\n")
    
    # Run the server
    # debug=True enables auto-reload when you change code
    # port=5000 is the standard Flask development port
    app.run(debug=True, port=5000, host='127.0.0.1')