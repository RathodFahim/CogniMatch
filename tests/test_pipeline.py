import os
import tempfile
import json
import pytest
from src.pipeline import run_pipeline

SAMPLE_CANDIDATES = [
    {
        "candidate_id": "CAND_001",
        "profile": {
            "headline": "Senior AI Engineer",
            "summary": "Experienced in building embedding systems and vector search.",
            "years_of_experience": 6.5,
            "current_title": "AI Engineer",
            "current_company": "Tech Corp"
        },
        "career_history": [
            {
                "title": "AI Engineer",
                "company": "Tech Corp",
                "description": "Built production ML models and vector DBs."
            }
        ],
        "skills": [
            {"name": "Python", "proficiency": "expert"},
            {"name": "Embeddings", "proficiency": "advanced"}
        ],
        "education": [],
        "redrob_signals": {
            "recruiter_response_rate": 0.8
        }
    }
]

def test_pipeline_basic_run():
    with tempfile.TemporaryDirectory() as tmpdir:
        candidates_file = os.path.join(tmpdir, "candidates.jsonl")
        output_file = os.path.join(tmpdir, "submission.csv")
        
        with open(candidates_file, "w", encoding="utf-8") as f:
            for c in SAMPLE_CANDIDATES:
                f.write(json.dumps(c) + "\n")
                
        result = run_pipeline(candidates_file, output_file)
        
        assert result["total_candidates"] == 1
        assert os.path.exists(output_file)
        
        with open(output_file, "r", encoding="utf-8") as f:
            lines = f.readlines()
            assert len(lines) == 2 # 1 header + 1 row
            assert "CAND_001" in lines[1]
