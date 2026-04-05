from fastapi import FastAPI, UploadFile, File, Form
import openai
import os

app = FastAPI()

# Securely load your API Key
openai.api_key = os.getenv("OPENAI_API_KEY")

@app.post("/tailor-resume")
async def tailor_resume(job_description: str = Form(...), resume_text: str = Form(...)):
    prompt = f"""
    You are an expert career coach. 
    Compare this Resume: {resume_text}
    With this Job Description: {job_description}
    
    1. Identify the top 3 missing keywords.
    2. Rewrite the 'Professional Summary' to align with the job.
    3. Return the response in a clean, ATS-friendly format.
    """
    
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    
    return {"tailored_content": response.choices[0].message.content}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)