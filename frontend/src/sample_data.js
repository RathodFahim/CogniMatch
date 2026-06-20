export const mockCandidates = [
  {
    "candidate_id": "CAND_0018499",
    "profile": {
      "anonymized_name": "Aarav Trivedi",
      "headline": "Senior Machine Learning Engineer | Building AI-native search & ranking systems",
      "summary": "Senior AI engineer with 7.2 years of hands-on experience building production ML systems, with a focus on search, retrieval, and ranking. Most recently, I designed the company's first hybrid retrieval system combining BM25 with dense vector recall, serving 50M+ queries per month. My day-to-day work spans embedding model selection and fine-tuning, hybrid retrieval architecture, learning-to-rank, behavioral-signal integration, and the offline/online evaluation that ties it all together. I've shipped systems in both early-stage product companies and at larger scale, and I've spent enough time on both that I know which tradeoffs apply where. I have strong opinions about when LLMs are the right hammer and when classical IR is \u2014 usually it's both. Currently exploring my next move \u2014 looking for senior IC or tech-lead roles where I can own the intelligence layer end-to-end.",
      "location": "Noida, Uttar Pradesh",
      "country": "India",
      "years_of_experience": 7.2,
      "current_title": "Senior Machine Learning Engineer",
      "current_company": "Zomato",
      "current_company_size": "5001-10000",
      "current_industry": "Food Delivery"
    },
    "career_history": [
      {
        "company": "Zomato",
        "title": "Senior Machine Learning Engineer",
        "start_date": "2024-04-07",
        "end_date": null,
        "duration_months": 26,
        "is_current": true,
        "industry": "Food Delivery",
        "company_size": "5001-10000",
        "description": "Built a RAG-based ranking pipeline serving 50M+ queries per month for an internal recruiter-facing search product. The architecture combined BM25 + dense retrieval (BGE embeddings, FAISS HNSW) with an LLM-based re-ranker on the top-50, falling back to a learning-to-rank model when latency budget was tight. Designed the offline evaluation framework from scratch \u2014 NDCG, MRR, recall@K calibrated against online A/B engagement metrics. Drove the migration over 4 months including the recruiter-feedback loop that surfaced reranking edge cases."
      },
      {
        "company": "Google",
        "title": "Staff Machine Learning Engineer",
        "start_date": "2022-10-15",
        "end_date": "2024-04-07",
        "duration_months": 18,
        "is_current": false,
        "industry": "Internet",
        "company_size": "10001+",
        "description": "Built a RAG-based ranking pipeline serving 50M+ queries per month for an internal recruiter-facing search product. The architecture combined BM25 + dense retrieval (BGE embeddings, FAISS HNSW) with an LLM-based re-ranker on the top-50, falling back to a learning-to-rank model when latency budget was tight. Designed the offline evaluation framework from scratch \u2014 NDCG, MRR, recall@K calibrated against online A/B engagement metrics. Drove the migration over 4 months including the recruiter-feedback loop that surfaced reranking edge cases."
      },
      {
        "company": "Flipkart",
        "title": "Senior Machine Learning Engineer",
        "start_date": "2019-04-27",
        "end_date": "2022-10-08",
        "duration_months": 42,
        "is_current": false,
        "industry": "E-commerce",
        "company_size": "10001+",
        "description": "Fine-tuned LLaMA-2-7B and Mistral-7B variants using LoRA and QLoRA for domain-specific candidate-JD matching. Built the data curation pipeline that generated 200K high-quality preference pairs from recruiter labels, plus the eval harness using both ranking metrics and human-quality scores. Deployed the model via BentoML on Kubernetes with sub-200ms p95 latency by quantizing to INT8 and batching at the request level. Cost per inference dropped from $0.04 with GPT-3.5-fallback to under $0.001."
      }
    ],
    "education": [
      {
        "institution": "Massachusetts Institute of Technology",
        "degree": "B.Sc",
        "field_of_study": "Artificial Intelligence",
        "start_year": 2013,
        "end_year": 2017,
        "grade": "6.54 CGPA",
        "tier": "tier_1"
      },
      {
        "institution": "NIT Surathkal",
        "degree": "M.S.",
        "field_of_study": "Data Science",
        "start_year": 2017,
        "end_year": 2021,
        "grade": "69%",
        "tier": "tier_1"
      }
    ],
    "skills": [
      {
        "name": "Deep Learning",
        "proficiency": "expert",
        "endorsements": 46,
        "duration_months": 53
      },
      {
        "name": "Weaviate",
        "proficiency": "expert",
        "endorsements": 6,
        "duration_months": 88
      },
      {
        "name": "Recommendation Systems",
        "proficiency": "expert",
        "endorsements": 52,
        "duration_months": 46
      },
      {
        "name": "scikit-learn",
        "proficiency": "expert",
        "endorsements": 58,
        "duration_months": 93
      },
      {
        "name": "Diffusion Models",
        "proficiency": "advanced",
        "endorsements": 49,
        "duration_months": 60
      },
      {
        "name": "Pinecone",
        "proficiency": "advanced",
        "endorsements": 31,
        "duration_months": 54
      },
      {
        "name": "Information Retrieval",
        "proficiency": "advanced",
        "endorsements": 49,
        "duration_months": 27
      },
      {
        "name": "Milvus",
        "proficiency": "expert",
        "endorsements": 18,
        "duration_months": 40
      },
      {
        "name": "QLoRA",
        "proficiency": "expert",
        "endorsements": 34,
        "duration_months": 43
      },
      {
        "name": "RAG",
        "proficiency": "expert",
        "endorsements": 1,
        "duration_months": 94
      },
      {
        "name": "Embeddings",
        "proficiency": "expert",
        "endorsements": 48,
        "duration_months": 65
      },
      {
        "name": "Learning to Rank",
        "proficiency": "expert",
        "endorsements": 50,
        "duration_months": 70
      },
      {
        "name": "CNN",
        "proficiency": "intermediate",
        "endorsements": 9,
        "duration_months": 16
      },
      {
        "name": "Go",
        "proficiency": "beginner",
        "endorsements": 1,
        "duration_months": 16
      },
      {
        "name": "BM25",
        "proficiency": "advanced",
        "endorsements": 27,
        "duration_months": 18
      },
      {
        "name": "LangChain",
        "proficiency": "advanced",
        "endorsements": 15,
        "duration_months": 53
      },
      {
        "name": "Weights & Biases",
        "proficiency": "intermediate",
        "endorsements": 12,
        "duration_months": 19
      }
    ],
    "certifications": [
      {
        "name": "Google Cloud Professional ML Engineer",
        "issuer": "Google Cloud",
        "year": 2019
      },
      {
        "name": "NLP Specialization",
        "issuer": "Coursera/DeepLearning.AI",
        "year": 2018
      }
    ],
    "languages": [
      {
        "language": "English",
        "proficiency": "professional"
      },
      {
        "language": "Hindi",
        "proficiency": "conversational"
      }
    ],
    "redrob_signals": {
      "profile_completeness_score": 98.0,
      "signup_date": "2025-03-11",
      "last_active_date": "2026-05-13",
      "open_to_work_flag": true,
      "profile_views_received_30d": 75,
      "applications_submitted_30d": 18,
      "recruiter_response_rate": 0.61,
      "avg_response_time_hours": 59.6,
      "skill_assessment_scores": {
        "Deep Learning": 94.0,
        "Weaviate": 72.4
      },
      "connection_count": 1839,
      "endorsements_received": 189,
      "notice_period_days": 15,
      "expected_salary_range_inr_lpa": {
        "min": 36.8,
        "max": 56.6
      },
      "preferred_work_mode": "remote",
      "willing_to_relocate": true,
      "github_activity_score": 94.8,
      "search_appearance_30d": 1291,
      "saved_by_recruiters_30d": 16,
      "interview_completion_rate": 0.8,
      "offer_acceptance_rate": 0.75,
      "verified_email": true,
      "verified_phone": true,
      "linkedin_connected": true
    }
  },
  {
    "candidate_id": "CAND_0011687",
    "profile": {
      "anonymized_name": "Shreya Tiwari",
      "headline": "Senior NLP Engineer | Production ML at scale | 7.8+ yrs",
      "summary": "Senior AI engineer with 7.8 years of hands-on experience building production ML systems, with a focus on search, retrieval, and ranking. Most recently, I owned the offline-online evaluation harness \u2014 NDCG/MRR/recall calibrated to live A/B metrics, with an index footprint of ~600GB and incremental refresh every 15 min. My day-to-day work spans embedding model selection and fine-tuning, hybrid retrieval architecture, learning-to-rank, behavioral-signal integration, and the offline/online evaluation that ties it all together. I've shipped systems in both early-stage product companies and at larger scale, and I've spent enough time on both that I know which tradeoffs apply where. I believe most ranking problems are solved by careful feature engineering and rigorous eval, not by bigger models. Currently exploring my next move \u2014 looking for senior IC or tech-lead roles where I can own the intelligence layer end-to-end.",
      "location": "Indore, Madhya Pradesh",
      "country": "India",
      "years_of_experience": 7.8,
      "current_title": "Senior NLP Engineer",
      "current_company": "Niramai",
      "current_company_size": "51-200",
      "current_industry": "HealthTech AI"
    },
    "career_history": [
      {
        "company": "Niramai",
        "title": "Senior NLP Engineer",
        "start_date": "2022-02-17",
        "end_date": null,
        "duration_months": 52,
        "is_current": true,
        "industry": "HealthTech AI",
        "company_size": "51-200",
        "description": "Owned the end-to-end ranking pipeline at a recommendations-heavy consumer product: candidate sourcing \u2192 embedding generation (using a fine-tuned BGE-large) \u2192 Pinecone retrieval \u2192 learning-to-rank re-scoring (XGBoost) \u2192 behavioral-signal integration. The hardest part wasn't the ML \u2014 it was the evaluation: building offline metrics that actually predicted what the recommendation would do to live engagement. After three iterations we landed on a calibration approach using simulated A/B tests that has held up over the last 18 months."
      },
      {
        "company": "Krutrim",
        "title": "Senior Machine Learning Engineer",
        "start_date": "2018-11-05",
        "end_date": "2022-02-17",
        "duration_months": 40,
        "is_current": false,
        "industry": "AI/ML",
        "company_size": "201-500",
        "description": "Fine-tuned LLaMA-2-7B and Mistral-7B variants using LoRA and QLoRA for domain-specific candidate-JD matching. Built the data curation pipeline that generated 200K high-quality preference pairs from recruiter labels, plus the eval harness using both ranking metrics and human-quality scores. Deployed the model via BentoML on Kubernetes with sub-200ms p95 latency by quantizing to INT8 and batching at the request level. Cost per inference dropped from $0.04 with GPT-3.5-fallback to under $0.001."
      }
    ],
    "education": [
      {
        "institution": "IIT Delhi",
        "degree": "Ph.D",
        "field_of_study": "Artificial Intelligence",
        "start_year": 2009,
        "end_year": 2014,
        "grade": "9.10 CGPA",
        "tier": "tier_1"
      }
    ],
    "skills": [
      {
        "name": "TensorFlow",
        "proficiency": "expert",
        "endorsements": 9,
        "duration_months": 56
      },
      {
        "name": "OpenSearch",
        "proficiency": "expert",
        "endorsements": 31,
        "duration_months": 92
      },
      {
        "name": "FAISS",
        "proficiency": "advanced",
        "endorsements": 41,
        "duration_months": 42
      },
      {
        "name": "PEFT",
        "proficiency": "expert",
        "endorsements": 10,
        "duration_months": 75
      },
      {
        "name": "Feature Engineering",
        "proficiency": "intermediate",
        "endorsements": 12,
        "duration_months": 21
      },
      {
        "name": "Embeddings",
        "proficiency": "expert",
        "endorsements": 46,
        "duration_months": 56
      },
      {
        "name": "LangChain",
        "proficiency": "expert",
        "endorsements": 55,
        "duration_months": 63
      },
      {
        "name": "MLOps",
        "proficiency": "advanced",
        "endorsements": 24,
        "duration_months": 45
      },
      {
        "name": "Weaviate",
        "proficiency": "expert",
        "endorsements": 29,
        "duration_months": 60
      },
      {
        "name": "PyTorch",
        "proficiency": "advanced",
        "endorsements": 49,
        "duration_months": 39
      },
      {
        "name": "Image Classification",
        "proficiency": "advanced",
        "endorsements": 50,
        "duration_months": 53
      },
      {
        "name": "Semantic Search",
        "proficiency": "advanced",
        "endorsements": 56,
        "duration_months": 45
      },
      {
        "name": "LlamaIndex",
        "proficiency": "expert",
        "endorsements": 39,
        "duration_months": 67
      }
    ],
    "certifications": [],
    "languages": [
      {
        "language": "English",
        "proficiency": "native"
      },
      {
        "language": "Hindi",
        "proficiency": "native"
      }
    ],
    "redrob_signals": {
      "profile_completeness_score": 64.9,
      "signup_date": "2025-01-07",
      "last_active_date": "2026-05-10",
      "open_to_work_flag": true,
      "profile_views_received_30d": 309,
      "applications_submitted_30d": 16,
      "recruiter_response_rate": 0.89,
      "avg_response_time_hours": 7.5,
      "skill_assessment_scores": {
        "TensorFlow": 78.1
      },
      "connection_count": 403,
      "endorsements_received": 77,
      "notice_period_days": 15,
      "expected_salary_range_inr_lpa": {
        "min": 28.7,
        "max": 60.7
      },
      "preferred_work_mode": "hybrid",
      "willing_to_relocate": false,
      "github_activity_score": 76.3,
      "search_appearance_30d": 403,
      "saved_by_recruiters_30d": 27,
      "interview_completion_rate": 0.77,
      "offer_acceptance_rate": 0.6,
      "verified_email": true,
      "verified_phone": true,
      "linkedin_connected": true
    }
  },
  {
    "candidate_id": "CAND_0081846",
    "profile": {
      "anonymized_name": "Arjun Khanna",
      "headline": "Lead AI Engineer | LLMs, RAG, Vector Search | ex-Top Tech",
      "summary": "Senior AI engineer with 6.7 years of hands-on experience building production ML systems, with a focus on search, retrieval, and ranking. Most recently, I rebuilt the candidate-JD matching pipeline from scratch, taking it from 0.72 to 0.91 NDCG@10, serving 50M+ queries per month. My day-to-day work spans embedding model selection and fine-tuning, hybrid retrieval architecture, learning-to-rank, behavioral-signal integration, and the offline/online evaluation that ties it all together. I've shipped systems in both early-stage product companies and at larger scale, and I've spent enough time on both that I know which tradeoffs apply where. I have strong opinions about when LLMs are the right hammer and when classical IR is \u2014 usually it's both. Currently exploring my next move \u2014 looking for senior IC or tech-lead roles where I can own the intelligence layer end-to-end.",
      "location": "Jaipur, Rajasthan",
      "country": "India",
      "years_of_experience": 6.7,
      "current_title": "Lead AI Engineer",
      "current_company": "Razorpay",
      "current_company_size": "1001-5000",
      "current_industry": "Fintech"
    },
    "career_history": [
      {
        "company": "Razorpay",
        "title": "Lead AI Engineer",
        "start_date": "2024-03-08",
        "end_date": null,
        "duration_months": 27,
        "is_current": true,
        "industry": "Fintech",
        "company_size": "1001-5000",
        "description": "Built a RAG-based ranking pipeline serving 50M+ queries per month for an internal recruiter-facing search product. The architecture combined BM25 + dense retrieval (BGE embeddings, FAISS HNSW) with an LLM-based re-ranker on the top-50, falling back to a learning-to-rank model when latency budget was tight. Designed the offline evaluation framework from scratch \u2014 NDCG, MRR, recall@K calibrated against online A/B engagement metrics. Drove the migration over 4 months including the recruiter-feedback loop that surfaced reranking edge cases."
      },
      {
        "company": "Paytm",
        "title": "Senior Machine Learning Engineer",
        "start_date": "2019-11-30",
        "end_date": "2024-03-08",
        "duration_months": 52,
        "is_current": false,
        "industry": "Fintech",
        "company_size": "10001+",
        "description": "Owned the design and rollout of a large-scale semantic search system serving an internal corpus of 35M+ items. Migrated the existing BM25-only retrieval to a hybrid setup combining sparse and dense vectors (sentence-transformers, MPNet-base initially, later fine-tuned BGE-large for our domain). The new system reduced p95 retrieval latency by 60% while improving NDCG@10 by 18% on our held-out eval set. Spent substantial time on the boring-but-critical parts: incremental index refresh, embedding drift monitoring, online/offline metric correlation. Led a team of 4 engineers across the rollout."
      }
    ],
    "education": [
      {
        "institution": "IIT Hyderabad",
        "degree": "B.E.",
        "field_of_study": "Data Science",
        "start_year": 2006,
        "end_year": 2009,
        "grade": "83%",
        "tier": "tier_1"
      },
      {
        "institution": "IIT Delhi",
        "degree": "Ph.D",
        "field_of_study": "Computer Engineering",
        "start_year": 2015,
        "end_year": 2019,
        "grade": "8.39 CGPA",
        "tier": "tier_1"
      }
    ],
    "skills": [
      {
        "name": "Data Science",
        "proficiency": "advanced",
        "endorsements": 30,
        "duration_months": 19
      },
      {
        "name": "Information Retrieval",
        "proficiency": "expert",
        "endorsements": 59,
        "duration_months": 93
      },
      {
        "name": "LlamaIndex",
        "proficiency": "advanced",
        "endorsements": 5,
        "duration_months": 39
      },
      {
        "name": "pgvector",
        "proficiency": "advanced",
        "endorsements": 11,
        "duration_months": 38
      },
      {
        "name": "Forecasting",
        "proficiency": "advanced",
        "endorsements": 26,
        "duration_months": 51
      },
      {
        "name": "Learning to Rank",
        "proficiency": "expert",
        "endorsements": 54,
        "duration_months": 58
      },
      {
        "name": "Elasticsearch",
        "proficiency": "expert",
        "endorsements": 23,
        "duration_months": 60
      },
      {
        "name": "PyTorch",
        "proficiency": "advanced",
        "endorsements": 37,
        "duration_months": 27
      },
      {
        "name": "Vector Search",
        "proficiency": "expert",
        "endorsements": 53,
        "duration_months": 79
      },
      {
        "name": "scikit-learn",
        "proficiency": "advanced",
        "endorsements": 3,
        "duration_months": 20
      },
      {
        "name": "Deep Learning",
        "proficiency": "advanced",
        "endorsements": 2,
        "duration_months": 40
      },
      {
        "name": "Recommendation Systems",
        "proficiency": "expert",
        "endorsements": 36,
        "duration_months": 62
      },
      {
        "name": "Python",
        "proficiency": "expert",
        "endorsements": 16,
        "duration_months": 75
      },
      {
        "name": "Embeddings",
        "proficiency": "expert",
        "endorsements": 4,
        "duration_months": 95
      },
      {
        "name": "Semantic Search",
        "proficiency": "advanced",
        "endorsements": 8,
        "duration_months": 19
      },
      {
        "name": "BM25",
        "proficiency": "expert",
        "endorsements": 40,
        "duration_months": 75
      },
      {
        "name": "Machine Learning",
        "proficiency": "expert",
        "endorsements": 53,
        "duration_months": 68
      },
      {
        "name": "Qdrant",
        "proficiency": "expert",
        "endorsements": 38,
        "duration_months": 49
      }
    ],
    "certifications": [
      {
        "name": "Google Cloud Professional ML Engineer",
        "issuer": "Google Cloud",
        "year": 2021
      }
    ],
    "languages": [
      {
        "language": "English",
        "proficiency": "professional"
      },
      {
        "language": "Hindi",
        "proficiency": "conversational"
      }
    ],
    "redrob_signals": {
      "profile_completeness_score": 95.7,
      "signup_date": "2024-08-08",
      "last_active_date": "2026-05-03",
      "open_to_work_flag": true,
      "profile_views_received_30d": 231,
      "applications_submitted_30d": 16,
      "recruiter_response_rate": 0.73,
      "avg_response_time_hours": 40.2,
      "skill_assessment_scores": {
        "Data Science": 62.9,
        "Information Retrieval": 64.8,
        "LlamaIndex": 67.7
      },
      "connection_count": 494,
      "endorsements_received": 166,
      "notice_period_days": 30,
      "expected_salary_range_inr_lpa": {
        "min": 33.3,
        "max": 52.8
      },
      "preferred_work_mode": "remote",
      "willing_to_relocate": true,
      "github_activity_score": 33.7,
      "search_appearance_30d": 347,
      "saved_by_recruiters_30d": 62,
      "interview_completion_rate": 0.94,
      "offer_acceptance_rate": -1,
      "verified_email": true,
      "verified_phone": true,
      "linkedin_connected": true
    }
  },
  {
    "candidate_id": "CAND_0055905",
    "profile": {
      "anonymized_name": "Anika Rao",
      "headline": "Senior Machine Learning Engineer | LLMs, RAG, Vector Search | ex-Top Tech",
      "summary": "Senior AI engineer with 8.1 years of hands-on experience building production ML systems, with a focus on search, retrieval, and ranking. Most recently, I led the migration from keyword-based ranking to a learning-to-rank model with embedded behavioral signals, serving 50M+ queries per month. My day-to-day work spans embedding model selection and fine-tuning, hybrid retrieval architecture, learning-to-rank, behavioral-signal integration, and the offline/online evaluation that ties it all together. I've shipped systems in both early-stage product companies and at larger scale, and I've spent enough time on both that I know which tradeoffs apply where. I care more about shipping a working system in 6 weeks than a theoretically perfect one in 6 months. Currently exploring my next move \u2014 looking for senior IC or tech-lead roles where I can own the intelligence layer end-to-end.",
      "location": "London",
      "country": "UK",
      "years_of_experience": 8.1,
      "current_title": "Senior Machine Learning Engineer",
      "current_company": "Flipkart",
      "current_company_size": "10001+",
      "current_industry": "E-commerce"
    },
    "career_history": [
      {
        "company": "Flipkart",
        "title": "Senior Machine Learning Engineer",
        "start_date": "2025-04-02",
        "end_date": null,
        "duration_months": 14,
        "is_current": true,
        "industry": "E-commerce",
        "company_size": "10001+",
        "description": "Owned the design and rollout of a large-scale semantic search system serving an internal corpus of 35M+ items. Migrated the existing BM25-only retrieval to a hybrid setup combining sparse and dense vectors (sentence-transformers, MPNet-base initially, later fine-tuned BGE-large for our domain). The new system reduced p95 retrieval latency by 60% while improving NDCG@10 by 18% on our held-out eval set. Spent substantial time on the boring-but-critical parts: incremental index refresh, embedding drift monitoring, online/offline metric correlation. Led a team of 4 engineers across the rollout."
      },
      {
        "company": "Uber",
        "title": "Senior AI Engineer",
        "start_date": "2022-03-19",
        "end_date": "2025-04-02",
        "duration_months": 37,
        "is_current": false,
        "industry": "Transportation",
        "company_size": "10001+",
        "description": "Fine-tuned LLaMA-2-7B and Mistral-7B variants using LoRA and QLoRA for domain-specific candidate-JD matching. Built the data curation pipeline that generated 200K high-quality preference pairs from recruiter labels, plus the eval harness using both ranking metrics and human-quality scores. Deployed the model via BentoML on Kubernetes with sub-200ms p95 latency by quantizing to INT8 and batching at the request level. Cost per inference dropped from $0.04 with GPT-3.5-fallback to under $0.001."
      },
      {
        "company": "Rephrase.ai",
        "title": "Senior Applied Scientist",
        "start_date": "2018-05-09",
        "end_date": "2022-01-18",
        "duration_months": 45,
        "is_current": false,
        "industry": "AI/ML",
        "company_size": "11-50",
        "description": "Built a RAG-based ranking pipeline serving 50M+ queries per month for an internal recruiter-facing search product. The architecture combined BM25 + dense retrieval (BGE embeddings, FAISS HNSW) with an LLM-based re-ranker on the top-50, falling back to a learning-to-rank model when latency budget was tight. Designed the offline evaluation framework from scratch \u2014 NDCG, MRR, recall@K calibrated against online A/B engagement metrics. Drove the migration over 4 months including the recruiter-feedback loop that surfaced reranking edge cases."
      }
    ],
    "education": [
      {
        "institution": "Anna University",
        "degree": "B.Tech",
        "field_of_study": "Computer Engineering",
        "start_year": 2009,
        "end_year": 2013,
        "grade": "7.12 CGPA",
        "tier": "tier_2"
      },
      {
        "institution": "IIT Kharagpur",
        "degree": "M.S.",
        "field_of_study": "Data Science",
        "start_year": 2002,
        "end_year": 2005,
        "grade": "9.14 CGPA",
        "tier": "tier_1"
      }
    ],
    "skills": [
      {
        "name": "Elasticsearch",
        "proficiency": "expert",
        "endorsements": 23,
        "duration_months": 80
      },
      {
        "name": "ASR",
        "proficiency": "advanced",
        "endorsements": 56,
        "duration_months": 41
      },
      {
        "name": "Hugging Face Transformers",
        "proficiency": "advanced",
        "endorsements": 54,
        "duration_months": 33
      },
      {
        "name": "Haystack",
        "proficiency": "advanced",
        "endorsements": 6,
        "duration_months": 26
      },
      {
        "name": "Speech Recognition",
        "proficiency": "advanced",
        "endorsements": 20,
        "duration_months": 57
      },
      {
        "name": "LangChain",
        "proficiency": "expert",
        "endorsements": 33,
        "duration_months": 70
      },
      {
        "name": "Python",
        "proficiency": "expert",
        "endorsements": 34,
        "duration_months": 45
      },
      {
        "name": "LLMs",
        "proficiency": "advanced",
        "endorsements": 50,
        "duration_months": 43
      },
      {
        "name": "OpenSearch",
        "proficiency": "expert",
        "endorsements": 57,
        "duration_months": 56
      },
      {
        "name": "Fine-tuning LLMs",
        "proficiency": "advanced",
        "endorsements": 57,
        "duration_months": 50
      },
      {
        "name": "Information Retrieval",
        "proficiency": "advanced",
        "endorsements": 8,
        "duration_months": 60
      },
      {
        "name": "Embeddings",
        "proficiency": "expert",
        "endorsements": 17,
        "duration_months": 75
      },
      {
        "name": "Vector Search",
        "proficiency": "expert",
        "endorsements": 1,
        "duration_months": 93
      }
    ],
    "certifications": [],
    "languages": [
      {
        "language": "English",
        "proficiency": "professional"
      },
      {
        "language": "Hindi",
        "proficiency": "professional"
      }
    ],
    "redrob_signals": {
      "profile_completeness_score": 56.7,
      "signup_date": "2024-11-14",
      "last_active_date": "2026-05-17",
      "open_to_work_flag": true,
      "profile_views_received_30d": 196,
      "applications_submitted_30d": 9,
      "recruiter_response_rate": 0.87,
      "avg_response_time_hours": 11.3,
      "skill_assessment_scores": {
        "Elasticsearch": 83.0,
        "ASR": 69.5,
        "Hugging Face Transformers": 64.8,
        "Haystack": 61.8
      },
      "connection_count": 916,
      "endorsements_received": 209,
      "notice_period_days": 30,
      "expected_salary_range_inr_lpa": {
        "min": 38.9,
        "max": 64.1
      },
      "preferred_work_mode": "remote",
      "willing_to_relocate": false,
      "github_activity_score": -1,
      "search_appearance_30d": 392,
      "saved_by_recruiters_30d": 13,
      "interview_completion_rate": 0.67,
      "offer_acceptance_rate": 0.93,
      "verified_email": true,
      "verified_phone": true,
      "linkedin_connected": true
    }
  },
  {
    "candidate_id": "CAND_0071974",
    "profile": {
      "anonymized_name": "Sai Verma",
      "headline": "Senior AI Engineer | Production ML at scale | 7.8+ yrs",
      "summary": "Senior AI engineer with 7.8 years of hands-on experience building production ML systems, with a focus on search, retrieval, and ranking. Most recently, I led the migration from keyword-based ranking to a learning-to-rank model with embedded behavioral signals, handling peak QPS of 8K with sub-200ms p95. My day-to-day work spans embedding model selection and fine-tuning, hybrid retrieval architecture, learning-to-rank, behavioral-signal integration, and the offline/online evaluation that ties it all together. I've shipped systems in both early-stage product companies and at larger scale, and I've spent enough time on both that I know which tradeoffs apply where. I believe most ranking problems are solved by careful feature engineering and rigorous eval, not by bigger models. Currently exploring my next move \u2014 looking for senior IC or tech-lead roles where I can own the intelligence layer end-to-end.",
      "location": "Vizag, Andhra Pradesh",
      "country": "India",
      "years_of_experience": 7.8,
      "current_title": "Senior AI Engineer",
      "current_company": "Netflix",
      "current_company_size": "10001+",
      "current_industry": "Media"
    },
    "career_history": [
      {
        "company": "Netflix",
        "title": "Senior AI Engineer",
        "start_date": "2022-04-18",
        "end_date": null,
        "duration_months": 50,
        "is_current": true,
        "industry": "Media",
        "company_size": "10001+",
        "description": "Owned the end-to-end ranking pipeline at a recommendations-heavy consumer product: candidate sourcing \u2192 embedding generation (using a fine-tuned BGE-large) \u2192 Pinecone retrieval \u2192 learning-to-rank re-scoring (XGBoost) \u2192 behavioral-signal integration. The hardest part wasn't the ML \u2014 it was the evaluation: building offline metrics that actually predicted what the recommendation would do to live engagement. After three iterations we landed on a calibration approach using simulated A/B tests that has held up over the last 18 months."
      },
      {
        "company": "Meta",
        "title": "Staff Machine Learning Engineer",
        "start_date": "2019-12-16",
        "end_date": "2022-04-04",
        "duration_months": 28,
        "is_current": false,
        "industry": "Internet",
        "company_size": "10001+",
        "description": "Fine-tuned LLaMA-2-7B and Mistral-7B variants using LoRA and QLoRA for domain-specific candidate-JD matching. Built the data curation pipeline that generated 200K high-quality preference pairs from recruiter labels, plus the eval harness using both ranking metrics and human-quality scores. Deployed the model via BentoML on Kubernetes with sub-200ms p95 latency by quantizing to INT8 and batching at the request level. Cost per inference dropped from $0.04 with GPT-3.5-fallback to under $0.001."
      },
      {
        "company": "Mad Street Den",
        "title": "Staff Machine Learning Engineer",
        "start_date": "2018-10-15",
        "end_date": "2019-12-09",
        "duration_months": 14,
        "is_current": false,
        "industry": "AI/ML",
        "company_size": "201-500",
        "description": "Built and shipped a production recommendation system at a marketplace product, going from offline experimentation to live A/B test in 5 months. The system combined collaborative filtering (matrix factorization), content-based features (TF-IDF + sentence-transformer embeddings), and a behavioral re-ranking layer. The most interesting technical challenge was the cold-start problem for new users; I designed an exploration-exploitation policy using Thompson sampling that improved new-user retention by 11% in the first month."
      }
    ],
    "education": [
      {
        "institution": "NIT Warangal",
        "degree": "M.Sc",
        "field_of_study": "Artificial Intelligence",
        "start_year": 2007,
        "end_year": 2011,
        "grade": "7.11 CGPA",
        "tier": "tier_1"
      }
    ],
    "skills": [
      {
        "name": "LoRA",
        "proficiency": "advanced",
        "endorsements": 42,
        "duration_months": 41
      },
      {
        "name": "Learning to Rank",
        "proficiency": "advanced",
        "endorsements": 5,
        "duration_months": 45
      },
      {
        "name": "Weaviate",
        "proficiency": "expert",
        "endorsements": 5,
        "duration_months": 61
      },
      {
        "name": "PEFT",
        "proficiency": "advanced",
        "endorsements": 55,
        "duration_months": 43
      },
      {
        "name": "BM25",
        "proficiency": "expert",
        "endorsements": 40,
        "duration_months": 58
      },
      {
        "name": "Pinecone",
        "proficiency": "expert",
        "endorsements": 5,
        "duration_months": 51
      },
      {
        "name": "Machine Learning",
        "proficiency": "advanced",
        "endorsements": 45,
        "duration_months": 20
      },
      {
        "name": "Information Retrieval",
        "proficiency": "advanced",
        "endorsements": 33,
        "duration_months": 29
      },
      {
        "name": "Qdrant",
        "proficiency": "expert",
        "endorsements": 53,
        "duration_months": 68
      },
      {
        "name": "Embeddings",
        "proficiency": "expert",
        "endorsements": 50,
        "duration_months": 46
      },
      {
        "name": "CNN",
        "proficiency": "advanced",
        "endorsements": 22,
        "duration_months": 45
      },
      {
        "name": "RAG",
        "proficiency": "advanced",
        "endorsements": 2,
        "duration_months": 35
      },
      {
        "name": "MLOps",
        "proficiency": "advanced",
        "endorsements": 45,
        "duration_months": 47
      },
      {
        "name": "Forecasting",
        "proficiency": "advanced",
        "endorsements": 37,
        "duration_months": 48
      },
      {
        "name": "Sentence Transformers",
        "proficiency": "expert",
        "endorsements": 26,
        "duration_months": 48
      },
      {
        "name": "Content Writing",
        "proficiency": "intermediate",
        "endorsements": 5,
        "duration_months": 33
      },
      {
        "name": "Speech Recognition",
        "proficiency": "advanced",
        "endorsements": 56,
        "duration_months": 18
      },
      {
        "name": "Elasticsearch",
        "proficiency": "expert",
        "endorsements": 44,
        "duration_months": 96
      },
      {
        "name": "Object Detection",
        "proficiency": "intermediate",
        "endorsements": 0,
        "duration_months": 21
      }
    ],
    "certifications": [
      {
        "name": "Google Cloud Professional ML Engineer",
        "issuer": "Google Cloud",
        "year": 2024
      },
      {
        "name": "NLP Specialization",
        "issuer": "Coursera/DeepLearning.AI",
        "year": 2021
      }
    ],
    "languages": [
      {
        "language": "English",
        "proficiency": "native"
      },
      {
        "language": "Hindi",
        "proficiency": "conversational"
      }
    ],
    "redrob_signals": {
      "profile_completeness_score": 87.1,
      "signup_date": "2025-05-07",
      "last_active_date": "2026-04-16",
      "open_to_work_flag": true,
      "profile_views_received_30d": 335,
      "applications_submitted_30d": 14,
      "recruiter_response_rate": 0.76,
      "avg_response_time_hours": 38.2,
      "skill_assessment_scores": {
        "LoRA": 86.7,
        "Learning to Rank": 77.2,
        "Weaviate": 69.2,
        "PEFT": 85.6
      },
      "connection_count": 1898,
      "endorsements_received": 167,
      "notice_period_days": 45,
      "expected_salary_range_inr_lpa": {
        "min": 46.7,
        "max": 58.1
      },
      "preferred_work_mode": "onsite",
      "willing_to_relocate": false,
      "github_activity_score": 82.8,
      "search_appearance_30d": 132,
      "saved_by_recruiters_30d": 50,
      "interview_completion_rate": 0.85,
      "offer_acceptance_rate": -1,
      "verified_email": true,
      "verified_phone": true,
      "linkedin_connected": true
    }
  },
  {
    "candidate_id": "CAND_0077337",
    "profile": {
      "anonymized_name": "Aarav Agarwal",
      "headline": "Staff Machine Learning Engineer | Building AI-native search & ranking systems",
      "summary": "Senior AI engineer with 7.0 years of hands-on experience building production ML systems, with a focus on search, retrieval, and ranking. Most recently, I designed the company's first hybrid retrieval system combining BM25 with dense vector recall, serving 50M+ queries per month. My day-to-day work spans embedding model selection and fine-tuning, hybrid retrieval architecture, learning-to-rank, behavioral-signal integration, and the offline/online evaluation that ties it all together. I've shipped systems in both early-stage product companies and at larger scale, and I've spent enough time on both that I know which tradeoffs apply where. I care more about shipping a working system in 6 weeks than a theoretically perfect one in 6 months. Currently exploring my next move \u2014 looking for senior IC or tech-lead roles where I can own the intelligence layer end-to-end.",
      "location": "Kochi, Kerala",
      "country": "India",
      "years_of_experience": 7.0,
      "current_title": "Staff Machine Learning Engineer",
      "current_company": "Paytm",
      "current_company_size": "10001+",
      "current_industry": "Fintech"
    },
    "career_history": [
      {
        "company": "Paytm",
        "title": "Staff Machine Learning Engineer",
        "start_date": "2024-11-03",
        "end_date": null,
        "duration_months": 19,
        "is_current": true,
        "industry": "Fintech",
        "company_size": "10001+",
        "description": "Built and shipped a production recommendation system at a marketplace product, going from offline experimentation to live A/B test in 5 months. The system combined collaborative filtering (matrix factorization), content-based features (TF-IDF + sentence-transformer embeddings), and a behavioral re-ranking layer. The most interesting technical challenge was the cold-start problem for new users; I designed an exploration-exploitation policy using Thompson sampling that improved new-user retention by 11% in the first month."
      },
      {
        "company": "Razorpay",
        "title": "Senior NLP Engineer",
        "start_date": "2023-08-27",
        "end_date": "2024-10-20",
        "duration_months": 14,
        "is_current": false,
        "industry": "Fintech",
        "company_size": "1001-5000",
        "description": "Owned the design and rollout of a large-scale semantic search system serving an internal corpus of 35M+ items. Migrated the existing BM25-only retrieval to a hybrid setup combining sparse and dense vectors (sentence-transformers, MPNet-base initially, later fine-tuned BGE-large for our domain). The new system reduced p95 retrieval latency by 60% while improving NDCG@10 by 18% on our held-out eval set. Spent substantial time on the boring-but-critical parts: incremental index refresh, embedding drift monitoring, online/offline metric correlation. Led a team of 4 engineers across the rollout."
      },
      {
        "company": "Glance",
        "title": "Senior NLP Engineer",
        "start_date": "2020-01-08",
        "end_date": "2023-08-20",
        "duration_months": 44,
        "is_current": false,
        "industry": "AI/ML",
        "company_size": "501-1000",
        "description": "Led the migration from keyword-based to embedding-based search across a 30M+ candidate corpus over 8 months. Designed three successive ranker variants and ran them in A/B testing alongside the legacy keyword system. The final embedding ranker improved recruiter engagement metrics by 24% and reduced the average time-to-shortlist by 38%. Most of the engineering effort went into the boring infrastructure: index versioning, embedding versioning, rollback paths, and the dashboards that let recruiters trust the new system. Mentored two junior engineers through this rollout."
      },
      {
        "company": "Aganitha",
        "title": "Senior AI Engineer",
        "start_date": "2019-06-12",
        "end_date": "2019-12-09",
        "duration_months": 6,
        "is_current": false,
        "industry": "AI/ML",
        "company_size": "51-200",
        "description": "Led the migration from keyword-based to embedding-based search across a 30M+ candidate corpus over 8 months. Designed three successive ranker variants and ran them in A/B testing alongside the legacy keyword system. The final embedding ranker improved recruiter engagement metrics by 24% and reduced the average time-to-shortlist by 38%. Most of the engineering effort went into the boring infrastructure: index versioning, embedding versioning, rollback paths, and the dashboards that let recruiters trust the new system. Mentored two junior engineers through this rollout."
      }
    ],
    "education": [
      {
        "institution": "Georgia Tech",
        "degree": "B.Tech",
        "field_of_study": "Computer Engineering",
        "start_year": 2014,
        "end_year": 2018,
        "grade": "67%",
        "tier": "tier_1"
      }
    ],
    "skills": [
      {
        "name": "GANs",
        "proficiency": "intermediate",
        "endorsements": 2,
        "duration_months": 27
      },
      {
        "name": "Semantic Search",
        "proficiency": "advanced",
        "endorsements": 23,
        "duration_months": 39
      },
      {
        "name": "QLoRA",
        "proficiency": "expert",
        "endorsements": 34,
        "duration_months": 47
      },
      {
        "name": "pgvector",
        "proficiency": "expert",
        "endorsements": 19,
        "duration_months": 75
      },
      {
        "name": "Pinecone",
        "proficiency": "advanced",
        "endorsements": 3,
        "duration_months": 24
      },
      {
        "name": "Feature Engineering",
        "proficiency": "intermediate",
        "endorsements": 9,
        "duration_months": 19
      },
      {
        "name": "BM25",
        "proficiency": "expert",
        "endorsements": 12,
        "duration_months": 66
      },
      {
        "name": "Information Retrieval",
        "proficiency": "expert",
        "endorsements": 46,
        "duration_months": 61
      },
      {
        "name": "LLMs",
        "proficiency": "expert",
        "endorsements": 53,
        "duration_months": 63
      },
      {
        "name": "OpenCV",
        "proficiency": "intermediate",
        "endorsements": 9,
        "duration_months": 21
      },
      {
        "name": "Data Science",
        "proficiency": "intermediate",
        "endorsements": 5,
        "duration_months": 36
      },
      {
        "name": "Forecasting",
        "proficiency": "advanced",
        "endorsements": 3,
        "duration_months": 24
      },
      {
        "name": "Excel",
        "proficiency": "intermediate",
        "endorsements": 3,
        "duration_months": 29
      },
      {
        "name": "RAG",
        "proficiency": "expert",
        "endorsements": 43,
        "duration_months": 77
      },
      {
        "name": "Qdrant",
        "proficiency": "expert",
        "endorsements": 21,
        "duration_months": 56
      },
      {
        "name": "Recommendation Systems",
        "proficiency": "expert",
        "endorsements": 35,
        "duration_months": 86
      },
      {
        "name": "Sentence Transformers",
        "proficiency": "expert",
        "endorsements": 39,
        "duration_months": 36
      },
      {
        "name": "LlamaIndex",
        "proficiency": "expert",
        "endorsements": 54,
        "duration_months": 47
      },
      {
        "name": "Python",
        "proficiency": "expert",
        "endorsements": 34,
        "duration_months": 82
      },
      {
        "name": "OpenSearch",
        "proficiency": "advanced",
        "endorsements": 14,
        "duration_months": 29
      }
    ],
    "certifications": [
      {
        "name": "Deep Learning Specialization",
        "issuer": "Coursera/DeepLearning.AI",
        "year": 2018
      },
      {
        "name": "NLP Specialization",
        "issuer": "Coursera/DeepLearning.AI",
        "year": 2023
      }
    ],
    "languages": [
      {
        "language": "English",
        "proficiency": "professional"
      },
      {
        "language": "Hindi",
        "proficiency": "professional"
      }
    ],
    "redrob_signals": {
      "profile_completeness_score": 64.6,
      "signup_date": "2024-09-24",
      "last_active_date": "2026-05-26",
      "open_to_work_flag": true,
      "profile_views_received_30d": 106,
      "applications_submitted_30d": 9,
      "recruiter_response_rate": 0.95,
      "avg_response_time_hours": 26.0,
      "skill_assessment_scores": {
        "Semantic Search": 63.2
      },
      "connection_count": 1073,
      "endorsements_received": 27,
      "notice_period_days": 60,
      "expected_salary_range_inr_lpa": {
        "min": 46.0,
        "max": 51.3
      },
      "preferred_work_mode": "remote",
      "willing_to_relocate": true,
      "github_activity_score": 68.0,
      "search_appearance_30d": 240,
      "saved_by_recruiters_30d": 32,
      "interview_completion_rate": 0.73,
      "offer_acceptance_rate": 0.77,
      "verified_email": true,
      "verified_phone": true,
      "linkedin_connected": true
    }
  },
  {
    "candidate_id": "CAND_0086022",
    "profile": {
      "anonymized_name": "Dhruv Naidu",
      "headline": "Senior Applied Scientist | LLMs, RAG, Vector Search | ex-Top Tech",
      "summary": "Senior AI engineer with 5.3 years of hands-on experience building production ML systems, with a focus on search, retrieval, and ranking. Most recently, I led the migration from keyword-based ranking to a learning-to-rank model with embedded behavioral signals, handling peak QPS of 8K with sub-200ms p95. My day-to-day work spans embedding model selection and fine-tuning, hybrid retrieval architecture, learning-to-rank, behavioral-signal integration, and the offline/online evaluation that ties it all together. I've shipped systems in both early-stage product companies and at larger scale, and I've spent enough time on both that I know which tradeoffs apply where. I've made all the standard mistakes \u2014 embedding everything before defining the metric, over-investing in fine-tuning, optimizing offline metrics that don't move online \u2014 so I notice them faster now. Currently exploring my next move \u2014 looking for senior IC or tech-lead roles where I can own the intelligence layer end-to-end.",
      "location": "Kolkata, West Bengal",
      "country": "India",
      "years_of_experience": 5.3,
      "current_title": "Senior Applied Scientist",
      "current_company": "Sarvam AI",
      "current_company_size": "51-200",
      "current_industry": "AI/ML"
    },
    "career_history": [
      {
        "company": "Sarvam AI",
        "title": "Senior Applied Scientist",
        "start_date": "2024-05-07",
        "end_date": null,
        "duration_months": 25,
        "is_current": true,
        "industry": "AI/ML",
        "company_size": "51-200",
        "description": "Built a RAG-based ranking pipeline serving 50M+ queries per month for an internal recruiter-facing search product. The architecture combined BM25 + dense retrieval (BGE embeddings, FAISS HNSW) with an LLM-based re-ranker on the top-50, falling back to a learning-to-rank model when latency budget was tight. Designed the offline evaluation framework from scratch \u2014 NDCG, MRR, recall@K calibrated against online A/B engagement metrics. Drove the migration over 4 months including the recruiter-feedback loop that surfaced reranking edge cases."
      },
      {
        "company": "Uber",
        "title": "Senior ML Engineer \u2014 Search & Ranking",
        "start_date": "2021-02-22",
        "end_date": "2024-04-07",
        "duration_months": 38,
        "is_current": false,
        "industry": "Transportation",
        "company_size": "10001+",
        "description": "Led the migration from keyword-based to embedding-based search across a 30M+ candidate corpus over 8 months. Designed three successive ranker variants and ran them in A/B testing alongside the legacy keyword system. The final embedding ranker improved recruiter engagement metrics by 24% and reduced the average time-to-shortlist by 38%. Most of the engineering effort went into the boring infrastructure: index versioning, embedding versioning, rollback paths, and the dashboards that let recruiters trust the new system. Mentored two junior engineers through this rollout."
      }
    ],
    "education": [
      {
        "institution": "Stanford University",
        "degree": "B.Tech",
        "field_of_study": "Data Science",
        "start_year": 2016,
        "end_year": 2020,
        "grade": "7.52 CGPA",
        "tier": "tier_1"
      }
    ],
    "skills": [
      {
        "name": "Vector Search",
        "proficiency": "advanced",
        "endorsements": 45,
        "duration_months": 36
      },
      {
        "name": "MLflow",
        "proficiency": "advanced",
        "endorsements": 37,
        "duration_months": 46
      },
      {
        "name": "Recommendation Systems",
        "proficiency": "advanced",
        "endorsements": 54,
        "duration_months": 53
      },
      {
        "name": "Databricks",
        "proficiency": "beginner",
        "endorsements": 6,
        "duration_months": 15
      },
      {
        "name": "Deep Learning",
        "proficiency": "advanced",
        "endorsements": 0,
        "duration_months": 28
      },
      {
        "name": "pgvector",
        "proficiency": "expert",
        "endorsements": 53,
        "duration_months": 78
      },
      {
        "name": "Fine-tuning LLMs",
        "proficiency": "expert",
        "endorsements": 4,
        "duration_months": 69
      },
      {
        "name": "Elasticsearch",
        "proficiency": "advanced",
        "endorsements": 2,
        "duration_months": 35
      },
      {
        "name": "QLoRA",
        "proficiency": "advanced",
        "endorsements": 45,
        "duration_months": 54
      },
      {
        "name": "Pinecone",
        "proficiency": "expert",
        "endorsements": 39,
        "duration_months": 63
      },
      {
        "name": "Embeddings",
        "proficiency": "expert",
        "endorsements": 12,
        "duration_months": 71
      },
      {
        "name": "Kubeflow",
        "proficiency": "intermediate",
        "endorsements": 0,
        "duration_months": 10
      },
      {
        "name": "PyTorch",
        "proficiency": "expert",
        "endorsements": 40,
        "duration_months": 94
      },
      {
        "name": "ETL",
        "proficiency": "intermediate",
        "endorsements": 13,
        "duration_months": 15
      },
      {
        "name": "TensorFlow",
        "proficiency": "advanced",
        "endorsements": 16,
        "duration_months": 20
      },
      {
        "name": "NLP",
        "proficiency": "expert",
        "endorsements": 4,
        "duration_months": 41
      },
      {
        "name": "Sentence Transformers",
        "proficiency": "expert",
        "endorsements": 32,
        "duration_months": 80
      },
      {
        "name": "LoRA",
        "proficiency": "advanced",
        "endorsements": 43,
        "duration_months": 33
      },
      {
        "name": "LangChain",
        "proficiency": "expert",
        "endorsements": 50,
        "duration_months": 46
      }
    ],
    "certifications": [
      {
        "name": "LangChain for LLM Application Development",
        "issuer": "DeepLearning.AI",
        "year": 2018
      },
      {
        "name": "AWS Certified Machine Learning Specialty",
        "issuer": "AWS",
        "year": 2018
      }
    ],
    "languages": [
      {
        "language": "English",
        "proficiency": "native"
      },
      {
        "language": "Hindi",
        "proficiency": "professional"
      }
    ],
    "redrob_signals": {
      "profile_completeness_score": 80.1,
      "signup_date": "2025-07-17",
      "last_active_date": "2026-04-15",
      "open_to_work_flag": true,
      "profile_views_received_30d": 68,
      "applications_submitted_30d": 6,
      "recruiter_response_rate": 0.55,
      "avg_response_time_hours": 59.2,
      "skill_assessment_scores": {
        "Vector Search": 92.7,
        "MLflow": 78.6,
        "Recommendation Systems": 79.3,
        "Deep Learning": 79.9,
        "pgvector": 88.6
      },
      "connection_count": 221,
      "endorsements_received": 35,
      "notice_period_days": 0,
      "expected_salary_range_inr_lpa": {
        "min": 31.2,
        "max": 72.6
      },
      "preferred_work_mode": "hybrid",
      "willing_to_relocate": true,
      "github_activity_score": 75.2,
      "search_appearance_30d": 723,
      "saved_by_recruiters_30d": 53,
      "interview_completion_rate": 0.68,
      "offer_acceptance_rate": 0.53,
      "verified_email": true,
      "verified_phone": true,
      "linkedin_connected": true
    }
  },
  {
    "candidate_id": "CAND_0002025",
    "profile": {
      "anonymized_name": "Ira Dalal",
      "headline": "Senior AI Engineer | Building AI-native search & ranking systems",
      "summary": "Senior AI engineer with 5.9 years of hands-on experience building production ML systems, with a focus on search, retrieval, and ranking. Most recently, I designed the company's first hybrid retrieval system combining BM25 with dense vector recall, across a corpus of 30M+ candidate profiles. My day-to-day work spans embedding model selection and fine-tuning, hybrid retrieval architecture, learning-to-rank, behavioral-signal integration, and the offline/online evaluation that ties it all together. I've shipped systems in both early-stage product companies and at larger scale, and I've spent enough time on both that I know which tradeoffs apply where. I care more about shipping a working system in 6 weeks than a theoretically perfect one in 6 months. Currently exploring my next move \u2014 looking for senior IC or tech-lead roles where I can own the intelligence layer end-to-end.",
      "location": "Trivandrum, Kerala",
      "country": "India",
      "years_of_experience": 5.9,
      "current_title": "Senior AI Engineer",
      "current_company": "Apple",
      "current_company_size": "10001+",
      "current_industry": "Consumer Electronics"
    },
    "career_history": [
      {
        "company": "Apple",
        "title": "Senior AI Engineer",
        "start_date": "2022-12-14",
        "end_date": null,
        "duration_months": 42,
        "is_current": true,
        "industry": "Consumer Electronics",
        "company_size": "10001+",
        "description": "Built and shipped a production recommendation system at a marketplace product, going from offline experimentation to live A/B test in 5 months. The system combined collaborative filtering (matrix factorization), content-based features (TF-IDF + sentence-transformer embeddings), and a behavioral re-ranking layer. The most interesting technical challenge was the cold-start problem for new users; I designed an exploration-exploitation policy using Thompson sampling that improved new-user retention by 11% in the first month."
      },
      {
        "company": "Aganitha",
        "title": "Lead AI Engineer",
        "start_date": "2020-08-19",
        "end_date": "2022-12-07",
        "duration_months": 28,
        "is_current": false,
        "industry": "AI/ML",
        "company_size": "51-200",
        "description": "Fine-tuned LLaMA-2-7B and Mistral-7B variants using LoRA and QLoRA for domain-specific candidate-JD matching. Built the data curation pipeline that generated 200K high-quality preference pairs from recruiter labels, plus the eval harness using both ranking metrics and human-quality scores. Deployed the model via BentoML on Kubernetes with sub-200ms p95 latency by quantizing to INT8 and batching at the request level. Cost per inference dropped from $0.04 with GPT-3.5-fallback to under $0.001."
      }
    ],
    "education": [
      {
        "institution": "IIIT Bangalore",
        "degree": "M.Sc",
        "field_of_study": "Data Science",
        "start_year": 2012,
        "end_year": 2016,
        "grade": "7.58 CGPA",
        "tier": "tier_1"
      },
      {
        "institution": "IIIT Bangalore",
        "degree": "M.S.",
        "field_of_study": "Data Science",
        "start_year": 2013,
        "end_year": 2017,
        "grade": "8.80 CGPA",
        "tier": "tier_1"
      }
    ],
    "skills": [
      {
        "name": "Diffusion Models",
        "proficiency": "intermediate",
        "endorsements": 7,
        "duration_months": 31
      },
      {
        "name": "FAISS",
        "proficiency": "expert",
        "endorsements": 47,
        "duration_months": 86
      },
      {
        "name": "TensorFlow",
        "proficiency": "expert",
        "endorsements": 36,
        "duration_months": 85
      },
      {
        "name": "scikit-learn",
        "proficiency": "expert",
        "endorsements": 13,
        "duration_months": 55
      },
      {
        "name": "OpenSearch",
        "proficiency": "advanced",
        "endorsements": 41,
        "duration_months": 50
      },
      {
        "name": "Haystack",
        "proficiency": "expert",
        "endorsements": 38,
        "duration_months": 64
      },
      {
        "name": "Weaviate",
        "proficiency": "advanced",
        "endorsements": 43,
        "duration_months": 37
      },
      {
        "name": "Sentence Transformers",
        "proficiency": "expert",
        "endorsements": 3,
        "duration_months": 81
      },
      {
        "name": "QLoRA",
        "proficiency": "expert",
        "endorsements": 10,
        "duration_months": 81
      },
      {
        "name": "NLP",
        "proficiency": "expert",
        "endorsements": 51,
        "duration_months": 38
      },
      {
        "name": "Pinecone",
        "proficiency": "advanced",
        "endorsements": 4,
        "duration_months": 38
      },
      {
        "name": "Recommendation Systems",
        "proficiency": "expert",
        "endorsements": 40,
        "duration_months": 56
      },
      {
        "name": "Deep Learning",
        "proficiency": "expert",
        "endorsements": 57,
        "duration_months": 38
      },
      {
        "name": "Python",
        "proficiency": "expert",
        "endorsements": 30,
        "duration_months": 54
      },
      {
        "name": "LangChain",
        "proficiency": "expert",
        "endorsements": 32,
        "duration_months": 84
      },
      {
        "name": "Weights & Biases",
        "proficiency": "advanced",
        "endorsements": 34,
        "duration_months": 57
      },
      {
        "name": "OpenCV",
        "proficiency": "advanced",
        "endorsements": 21,
        "duration_months": 23
      },
      {
        "name": "Prompt Engineering",
        "proficiency": "advanced",
        "endorsements": 41,
        "duration_months": 43
      },
      {
        "name": "Fine-tuning LLMs",
        "proficiency": "advanced",
        "endorsements": 46,
        "duration_months": 59
      },
      {
        "name": "YOLO",
        "proficiency": "advanced",
        "endorsements": 23,
        "duration_months": 27
      }
    ],
    "certifications": [
      {
        "name": "NLP Specialization",
        "issuer": "Coursera/DeepLearning.AI",
        "year": 2021
      }
    ],
    "languages": [
      {
        "language": "English",
        "proficiency": "native"
      },
      {
        "language": "Hindi",
        "proficiency": "conversational"
      }
    ],
    "redrob_signals": {
      "profile_completeness_score": 81.8,
      "signup_date": "2025-05-15",
      "last_active_date": "2026-05-26",
      "open_to_work_flag": true,
      "profile_views_received_30d": 125,
      "applications_submitted_30d": 17,
      "recruiter_response_rate": 0.8,
      "avg_response_time_hours": 20.9,
      "skill_assessment_scores": {},
      "connection_count": 760,
      "endorsements_received": 39,
      "notice_period_days": 30,
      "expected_salary_range_inr_lpa": {
        "min": 32.5,
        "max": 63.6
      },
      "preferred_work_mode": "flexible",
      "willing_to_relocate": false,
      "github_activity_score": 96.9,
      "search_appearance_30d": 949,
      "saved_by_recruiters_30d": 22,
      "interview_completion_rate": 0.81,
      "offer_acceptance_rate": 0.46,
      "verified_email": true,
      "verified_phone": true,
      "linkedin_connected": true
    }
  },
  {
    "candidate_id": "CAND_0046525",
    "profile": {
      "anonymized_name": "Tanvi Mukherjee",
      "headline": "Senior Machine Learning Engineer | Building AI-native search & ranking systems",
      "summary": "Senior AI engineer with 6.1 years of hands-on experience building production ML systems, with a focus on search, retrieval, and ranking. Most recently, I designed the company's first hybrid retrieval system combining BM25 with dense vector recall, handling peak QPS of 8K with sub-200ms p95. My day-to-day work spans embedding model selection and fine-tuning, hybrid retrieval architecture, learning-to-rank, behavioral-signal integration, and the offline/online evaluation that ties it all together. I've shipped systems in both early-stage product companies and at larger scale, and I've spent enough time on both that I know which tradeoffs apply where. I care more about shipping a working system in 6 weeks than a theoretically perfect one in 6 months. Currently exploring my next move \u2014 looking for senior IC or tech-lead roles where I can own the intelligence layer end-to-end.",
      "location": "Pune, Maharashtra",
      "country": "India",
      "years_of_experience": 6.1,
      "current_title": "Senior Machine Learning Engineer",
      "current_company": "Genpact AI",
      "current_company_size": "10001+",
      "current_industry": "AI Services"
    },
    "career_history": [
      {
        "company": "Genpact AI",
        "title": "Senior Machine Learning Engineer",
        "start_date": "2022-06-17",
        "end_date": null,
        "duration_months": 48,
        "is_current": true,
        "industry": "AI Services",
        "company_size": "10001+",
        "description": "Led the migration from keyword-based to embedding-based search across a 30M+ candidate corpus over 8 months. Designed three successive ranker variants and ran them in A/B testing alongside the legacy keyword system. The final embedding ranker improved recruiter engagement metrics by 24% and reduced the average time-to-shortlist by 38%. Most of the engineering effort went into the boring infrastructure: index versioning, embedding versioning, rollback paths, and the dashboards that let recruiters trust the new system. Mentored two junior engineers through this rollout."
      },
      {
        "company": "LinkedIn",
        "title": "Senior Machine Learning Engineer",
        "start_date": "2020-03-29",
        "end_date": "2022-04-18",
        "duration_months": 25,
        "is_current": false,
        "industry": "Internet",
        "company_size": "10001+",
        "description": "Built a RAG-based ranking pipeline serving 50M+ queries per month for an internal recruiter-facing search product. The architecture combined BM25 + dense retrieval (BGE embeddings, FAISS HNSW) with an LLM-based re-ranker on the top-50, falling back to a learning-to-rank model when latency budget was tight. Designed the offline evaluation framework from scratch \u2014 NDCG, MRR, recall@K calibrated against online A/B engagement metrics. Drove the migration over 4 months including the recruiter-feedback loop that surfaced reranking edge cases."
      }
    ],
    "education": [
      {
        "institution": "Manipal Institute of Technology",
        "degree": "M.S.",
        "field_of_study": "Computer Engineering",
        "start_year": 2009,
        "end_year": 2013,
        "grade": "9.36 CGPA",
        "tier": "tier_2"
      },
      {
        "institution": "IIT Hyderabad",
        "degree": "M.Sc",
        "field_of_study": "Information Technology",
        "start_year": 2017,
        "end_year": 2020,
        "grade": "6.85 CGPA",
        "tier": "tier_1"
      }
    ],
    "skills": [
      {
        "name": "Elasticsearch",
        "proficiency": "advanced",
        "endorsements": 24,
        "duration_months": 31
      },
      {
        "name": "Redux",
        "proficiency": "beginner",
        "endorsements": 6,
        "duration_months": 11
      },
      {
        "name": "LangChain",
        "proficiency": "advanced",
        "endorsements": 12,
        "duration_months": 27
      },
      {
        "name": "Machine Learning",
        "proficiency": "expert",
        "endorsements": 13,
        "duration_months": 70
      },
      {
        "name": "LlamaIndex",
        "proficiency": "expert",
        "endorsements": 10,
        "duration_months": 66
      },
      {
        "name": "Information Retrieval",
        "proficiency": "advanced",
        "endorsements": 45,
        "duration_months": 59
      },
      {
        "name": "TensorFlow",
        "proficiency": "advanced",
        "endorsements": 15,
        "duration_months": 19
      },
      {
        "name": "LLMs",
        "proficiency": "advanced",
        "endorsements": 4,
        "duration_months": 56
      },
      {
        "name": "NLP",
        "proficiency": "advanced",
        "endorsements": 9,
        "duration_months": 38
      },
      {
        "name": "Sentence Transformers",
        "proficiency": "expert",
        "endorsements": 15,
        "duration_months": 74
      },
      {
        "name": "YOLO",
        "proficiency": "advanced",
        "endorsements": 56,
        "duration_months": 48
      },
      {
        "name": "Forecasting",
        "proficiency": "advanced",
        "endorsements": 19,
        "duration_months": 56
      },
      {
        "name": "pgvector",
        "proficiency": "advanced",
        "endorsements": 46,
        "duration_months": 20
      },
      {
        "name": "Image Classification",
        "proficiency": "intermediate",
        "endorsements": 5,
        "duration_months": 13
      },
      {
        "name": "Weights & Biases",
        "proficiency": "intermediate",
        "endorsements": 6,
        "duration_months": 23
      },
      {
        "name": "TTS",
        "proficiency": "advanced",
        "endorsements": 38,
        "duration_months": 46
      },
      {
        "name": "Qdrant",
        "proficiency": "expert",
        "endorsements": 2,
        "duration_months": 44
      }
    ],
    "certifications": [
      {
        "name": "NLP Specialization",
        "issuer": "Coursera/DeepLearning.AI",
        "year": 2023
      }
    ],
    "languages": [
      {
        "language": "English",
        "proficiency": "professional"
      },
      {
        "language": "Hindi",
        "proficiency": "native"
      }
    ],
    "redrob_signals": {
      "profile_completeness_score": 62.8,
      "signup_date": "2026-01-22",
      "last_active_date": "2026-05-23",
      "open_to_work_flag": true,
      "profile_views_received_30d": 108,
      "applications_submitted_30d": 7,
      "recruiter_response_rate": 0.88,
      "avg_response_time_hours": 12.0,
      "skill_assessment_scores": {
        "Elasticsearch": 77.1,
        "LangChain": 96.5,
        "Machine Learning": 86.7,
        "LlamaIndex": 96.1,
        "Information Retrieval": 66.4
      },
      "connection_count": 1801,
      "endorsements_received": 239,
      "notice_period_days": 60,
      "expected_salary_range_inr_lpa": {
        "min": 28.4,
        "max": 51.9
      },
      "preferred_work_mode": "onsite",
      "willing_to_relocate": true,
      "github_activity_score": 36.7,
      "search_appearance_30d": 663,
      "saved_by_recruiters_30d": 38,
      "interview_completion_rate": 0.81,
      "offer_acceptance_rate": 0.48,
      "verified_email": true,
      "verified_phone": true,
      "linkedin_connected": true
    }
  },
  {
    "candidate_id": "CAND_0046064",
    "profile": {
      "anonymized_name": "Saanvi Naidu",
      "headline": "Senior NLP Engineer | LLMs, RAG, Vector Search | ex-Top Tech",
      "summary": "Senior AI engineer with 8.9 years of hands-on experience building production ML systems, with a focus on search, retrieval, and ranking. Most recently, I rebuilt the candidate-JD matching pipeline from scratch, taking it from 0.72 to 0.91 NDCG@10, operating at single-digit-millisecond p95 retrieval latency. My day-to-day work spans embedding model selection and fine-tuning, hybrid retrieval architecture, learning-to-rank, behavioral-signal integration, and the offline/online evaluation that ties it all together. I've shipped systems in both early-stage product companies and at larger scale, and I've spent enough time on both that I know which tradeoffs apply where. I believe most ranking problems are solved by careful feature engineering and rigorous eval, not by bigger models. Currently exploring my next move \u2014 looking for senior IC or tech-lead roles where I can own the intelligence layer end-to-end.",
      "location": "Coimbatore, Tamil Nadu",
      "country": "India",
      "years_of_experience": 8.9,
      "current_title": "Senior NLP Engineer",
      "current_company": "Salesforce",
      "current_company_size": "10001+",
      "current_industry": "Software"
    },
    "career_history": [
      {
        "company": "Salesforce",
        "title": "Senior NLP Engineer",
        "start_date": "2023-06-12",
        "end_date": null,
        "duration_months": 36,
        "is_current": true,
        "industry": "Software",
        "company_size": "10001+",
        "description": "Fine-tuned LLaMA-2-7B and Mistral-7B variants using LoRA and QLoRA for domain-specific candidate-JD matching. Built the data curation pipeline that generated 200K high-quality preference pairs from recruiter labels, plus the eval harness using both ranking metrics and human-quality scores. Deployed the model via BentoML on Kubernetes with sub-200ms p95 latency by quantizing to INT8 and batching at the request level. Cost per inference dropped from $0.04 with GPT-3.5-fallback to under $0.001."
      },
      {
        "company": "Verloop.io",
        "title": "Lead AI Engineer",
        "start_date": "2020-06-27",
        "end_date": "2023-04-13",
        "duration_months": 34,
        "is_current": false,
        "industry": "Conversational AI",
        "company_size": "51-200",
        "description": "Built a RAG-based ranking pipeline serving 50M+ queries per month for an internal recruiter-facing search product. The architecture combined BM25 + dense retrieval (BGE embeddings, FAISS HNSW) with an LLM-based re-ranker on the top-50, falling back to a learning-to-rank model when latency budget was tight. Designed the offline evaluation framework from scratch \u2014 NDCG, MRR, recall@K calibrated against online A/B engagement metrics. Drove the migration over 4 months including the recruiter-feedback loop that surfaced reranking edge cases."
      },
      {
        "company": "Amazon",
        "title": "Senior ML Engineer \u2014 Search & Ranking",
        "start_date": "2017-07-13",
        "end_date": "2020-06-27",
        "duration_months": 36,
        "is_current": false,
        "industry": "Internet",
        "company_size": "10001+",
        "description": "Owned the end-to-end ranking pipeline at a recommendations-heavy consumer product: candidate sourcing \u2192 embedding generation (using a fine-tuned BGE-large) \u2192 Pinecone retrieval \u2192 learning-to-rank re-scoring (XGBoost) \u2192 behavioral-signal integration. The hardest part wasn't the ML \u2014 it was the evaluation: building offline metrics that actually predicted what the recommendation would do to live engagement. After three iterations we landed on a calibration approach using simulated A/B tests that has held up over the last 18 months."
      }
    ],
    "education": [
      {
        "institution": "IIT Hyderabad",
        "degree": "M.Tech",
        "field_of_study": "Artificial Intelligence",
        "start_year": 2003,
        "end_year": 2006,
        "grade": "7.18 CGPA",
        "tier": "tier_1"
      },
      {
        "institution": "BITS Pilani",
        "degree": "B.Tech",
        "field_of_study": "Artificial Intelligence",
        "start_year": 2012,
        "end_year": 2017,
        "grade": "8.90 CGPA",
        "tier": "tier_1"
      }
    ],
    "skills": [
      {
        "name": "Python",
        "proficiency": "expert",
        "endorsements": 41,
        "duration_months": 40
      },
      {
        "name": "Image Classification",
        "proficiency": "advanced",
        "endorsements": 48,
        "duration_months": 21
      },
      {
        "name": "OpenCV",
        "proficiency": "advanced",
        "endorsements": 27,
        "duration_months": 34
      },
      {
        "name": "Pinecone",
        "proficiency": "expert",
        "endorsements": 58,
        "duration_months": 85
      },
      {
        "name": "Haystack",
        "proficiency": "expert",
        "endorsements": 18,
        "duration_months": 75
      },
      {
        "name": "Six Sigma",
        "proficiency": "intermediate",
        "endorsements": 1,
        "duration_months": 12
      },
      {
        "name": "TTS",
        "proficiency": "advanced",
        "endorsements": 39,
        "duration_months": 18
      },
      {
        "name": "Diffusion Models",
        "proficiency": "intermediate",
        "endorsements": 7,
        "duration_months": 30
      },
      {
        "name": "BM25",
        "proficiency": "expert",
        "endorsements": 58,
        "duration_months": 64
      },
      {
        "name": "YOLO",
        "proficiency": "advanced",
        "endorsements": 36,
        "duration_months": 36
      },
      {
        "name": "OpenSearch",
        "proficiency": "advanced",
        "endorsements": 18,
        "duration_months": 21
      },
      {
        "name": "PEFT",
        "proficiency": "expert",
        "endorsements": 57,
        "duration_months": 92
      },
      {
        "name": "Deep Learning",
        "proficiency": "advanced",
        "endorsements": 60,
        "duration_months": 42
      },
      {
        "name": "Elasticsearch",
        "proficiency": "expert",
        "endorsements": 49,
        "duration_months": 78
      },
      {
        "name": "QLoRA",
        "proficiency": "advanced",
        "endorsements": 58,
        "duration_months": 45
      },
      {
        "name": "Semantic Search",
        "proficiency": "advanced",
        "endorsements": 46,
        "duration_months": 43
      }
    ],
    "certifications": [],
    "languages": [
      {
        "language": "English",
        "proficiency": "native"
      },
      {
        "language": "Hindi",
        "proficiency": "native"
      }
    ],
    "redrob_signals": {
      "profile_completeness_score": 75.3,
      "signup_date": "2025-07-13",
      "last_active_date": "2026-04-26",
      "open_to_work_flag": true,
      "profile_views_received_30d": 323,
      "applications_submitted_30d": 3,
      "recruiter_response_rate": 0.78,
      "avg_response_time_hours": 40.8,
      "skill_assessment_scores": {
        "Python": 64.1
      },
      "connection_count": 1838,
      "endorsements_received": 132,
      "notice_period_days": 30,
      "expected_salary_range_inr_lpa": {
        "min": 36.6,
        "max": 53.4
      },
      "preferred_work_mode": "flexible",
      "willing_to_relocate": false,
      "github_activity_score": 67.3,
      "search_appearance_30d": 802,
      "saved_by_recruiters_30d": 25,
      "interview_completion_rate": 0.8,
      "offer_acceptance_rate": -1,
      "verified_email": true,
      "verified_phone": true,
      "linkedin_connected": true
    }
  }
];
