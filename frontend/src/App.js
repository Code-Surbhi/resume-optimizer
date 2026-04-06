import React, { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  // State management
  const [resume, setResume] = useState("");
  const [jobDescription, setJobDescription] = useState("");
  const [bullets, setBullets] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // Handle form submission
  const handleOptimize = async () => {
    // Validation
    if (!resume.trim() || !jobDescription.trim()) {
      setError("Please fill in both your resume and the job description.");
      return;
    }

    // Clear previous results and errors
    setError("");
    setBullets([]);
    setLoading(true);

    try {
      // Call backend API
      const response = await axios.post("http://localhost:5000/optimize", {
        resume: resume,
        job_description: jobDescription,
      });

      // Handle success
      if (response.data.success) {
        setBullets(response.data.optimized_bullets);
      } else {
        setError(response.data.error || "Something went wrong");
      }
    } catch (err) {
      // Handle errors
      console.error("Error:", err);
      setError(
        err.response?.data?.error ||
          "Failed to connect to the server. Make sure the backend is running on port 5000.",
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      {/* Header */}
      <header className="app-header">
        <h1>Resume Optimizer</h1>
        <p>AI-powered resume tailoring for your dream job</p>
      </header>

      {/* Main Card */}
      <div className="main-card">
        {/* Error Display */}
        {error && <div className="error-message">⚠️ {error}</div>}

        {/* Input Section */}
        <div className="input-section">
          <div className="input-group">
            <label htmlFor="resume">Your Current Resume</label>
            <textarea
              id="resume"
              rows="8"
              placeholder="Paste your current resume here... Include your experience, skills, and achievements."
              value={resume}
              onChange={(e) => setResume(e.target.value)}
            />
          </div>

          <div className="input-group">
            <label htmlFor="job-description">Target Job Description</label>
            <textarea
              id="job-description"
              rows="8"
              placeholder="Paste the job description you're applying for... Include requirements, responsibilities, and qualifications."
              value={jobDescription}
              onChange={(e) => setJobDescription(e.target.value)}
            />
          </div>

          <button
            className="optimize-button"
            onClick={handleOptimize}
            disabled={loading}
          >
            {loading ? "Optimizing with AI..." : "✨ Optimize My Resume"}
          </button>
        </div>

        {/* Loading State */}
        {loading && (
          <div className="loading-container">
            <div className="spinner"></div>
            <p className="loading-text">
              AI is crafting your perfect bullets...
            </p>
          </div>
        )}

        {/* Results Section */}
        {bullets.length > 0 && !loading && (
          <div className="results-section">
            <h2 className="results-header">🎯 Your Optimized Resume Bullets</h2>
            <ul className="bullet-list">
              {bullets.map((bullet, index) => (
                <li key={index} className="bullet-item">
                  <p>• {bullet}</p>
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
