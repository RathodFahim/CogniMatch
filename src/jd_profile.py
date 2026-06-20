"""
Hardcoded Job Description profile for the Senior AI Engineer role at Redrob AI.

This module provides a structured representation of the target JD, eliminating
the need for runtime JD parsing.  All keyword lists are lowercased and
deduplicated for downstream matching.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Full JD text (used for TF-IDF / BM25 document representation)
# ---------------------------------------------------------------------------
_JD_TEXT = """
Senior AI Engineer — Redrob AI (Series A, AI-native Talent Intelligence Platform)

Location: Pune / Noida, India
Experience: 5–9 years

About the role:
We are building a next-generation, AI-native talent intelligence platform that
reimagines how companies discover, evaluate, and engage candidates. As a Senior
AI Engineer you will own the core ranking and retrieval stack — from embedding
pipelines to learning-to-rank models — and ship systems that process millions
of candidate profiles in real time.

Required skills (must have ALL):
- Production experience with embeddings-based retrieval systems using
  sentence-transformers, OpenAI embeddings, BGE, or E5
- Hands-on with vector databases and hybrid search: Pinecone, Weaviate,
  Qdrant, Milvus, OpenSearch, Elasticsearch, or FAISS
- Strong Python engineering skills
- Evaluation frameworks for ranking quality: NDCG, MRR, MAP, A/B testing

Preferred skills:
- LLM fine-tuning techniques: LoRA, QLoRA, PEFT
- Learning-to-rank: XGBoost ranker, neural LTR
- HR-tech / recruiting technology domain experience
- Distributed systems and inference optimization
- Open-source AI/ML contributions

Anti-patterns (things we explicitly do NOT want):
- Consulting-only entire career (TCS, Infosys, Wipro, Accenture, Cognizant, Capgemini)
- Pure research / academic background without production deployment experience
- Recent-only AI experience (<12 months, LangChain tutorial level)
- Title-chasing — switching companies every 1.5 years solely for title upgrades
- No recent production code — moved entirely to architecture or management roles
- CV / speech / robotics specialists without NLP or information retrieval exposure
"""


@dataclass(frozen=True)
class ParsedJD:
    """Structured representation of the target Job Description."""

    role_title: str = "Senior AI Engineer"
    company: str = "Redrob AI"
    domain: str = "AI-native Talent Intelligence Platform"
    location_preferences: list[str] = field(
        default_factory=lambda: ["pune", "noida"]
    )
    experience_range: tuple[float, float] = (5.0, 9.0)

    # ── Required skills (candidate MUST demonstrate all categories) ──────
    required_skills: list[str] = field(default_factory=lambda: [
        # Embeddings & retrieval
        "embeddings", "sentence-transformers", "sentence transformers",
        "openai embeddings", "bge", "e5", "retrieval",
        "embeddings-based retrieval", "embedding",
        # Vector DBs & hybrid search
        "vector database", "vector db", "hybrid search",
        "pinecone", "weaviate", "qdrant", "milvus",
        "opensearch", "elasticsearch", "faiss",
        # Python
        "python",
        # Evaluation / ranking metrics
        "ndcg", "mrr", "map", "a/b testing", "ab testing",
        "evaluation", "ranking", "ranking evaluation",
    ])

    preferred_skills: list[str] = field(default_factory=lambda: [
        # LLM fine-tuning
        "lora", "qlora", "peft", "llm fine-tuning", "fine-tuning",
        "fine tuning", "llm", "large language model",
        # Learning-to-rank
        "learning-to-rank", "learning to rank", "ltr",
        "xgboost", "neural ltr", "xgboost ranker",
        # HR-tech
        "hr-tech", "hrtech", "recruiting", "talent",
        "talent intelligence", "hr technology", "recruiting technology",
        # Distributed systems / inference
        "distributed systems", "inference optimization",
        "model serving", "triton", "tensorrt", "onnx",
        # OSS contributions
        "open-source", "open source", "github", "oss",
    ])

    # ── Required skill categories (for per-category scoring) ─────────────
    required_skill_categories: dict[str, list[str]] = field(
        default_factory=lambda: {
            "embeddings_retrieval": [
                "embeddings", "sentence-transformers", "sentence transformers",
                "openai embeddings", "bge", "e5", "retrieval",
                "embeddings-based retrieval", "embedding",
            ],
            "vector_db_search": [
                "vector database", "vector db", "hybrid search",
                "pinecone", "weaviate", "qdrant", "milvus",
                "opensearch", "elasticsearch", "faiss",
            ],
            "python": [
                "python",
            ],
            "ranking_evaluation": [
                "ndcg", "mrr", "map", "a/b testing", "ab testing",
                "evaluation", "ranking", "ranking evaluation",
            ],
        }
    )

    anti_pattern_titles: list[str] = field(default_factory=lambda: [
        "marketing manager", "hr manager", "accountant",
        "graphic designer", "content writer", "sales executive",
        "customer support", "civil engineer", "mechanical engineer",
        "operations manager",
    ])

    # ── Keywords for BM25 matching ───────────────────────────────────────
    keywords: list[str] = field(default_factory=lambda: list(set(
        # Union of required + preferred + domain terms
        [
            # Required
            "embeddings", "sentence-transformers", "sentence transformers",
            "openai embeddings", "bge", "e5", "retrieval",
            "embeddings-based retrieval", "embedding",
            "vector database", "vector db", "hybrid search",
            "pinecone", "weaviate", "qdrant", "milvus",
            "opensearch", "elasticsearch", "faiss",
            "python",
            "ndcg", "mrr", "map", "a/b testing", "ab testing",
            "evaluation", "ranking", "ranking evaluation",
            # Preferred
            "lora", "qlora", "peft", "llm fine-tuning", "fine-tuning",
            "fine tuning", "llm", "large language model",
            "learning-to-rank", "learning to rank", "ltr",
            "xgboost", "neural ltr", "xgboost ranker",
            "hr-tech", "hrtech", "recruiting", "talent",
            "talent intelligence", "hr technology", "recruiting technology",
            "distributed systems", "inference optimization",
            "model serving", "triton", "tensorrt", "onnx",
            "open-source", "open source", "github", "oss",
            # General domain terms
            "machine learning", "deep learning", "nlp",
            "natural language processing", "information retrieval",
            "ai", "artificial intelligence", "neural network",
            "transformer", "bert", "gpt", "pytorch", "tensorflow",
            "scikit-learn", "sklearn", "pandas", "numpy",
            "docker", "kubernetes", "aws", "gcp", "azure",
            "mlops", "ml pipeline", "feature engineering",
        ]
    )))

    def get_jd_text(self) -> str:
        """Return the full JD as a single string for TF-IDF vectorisation."""
        return _JD_TEXT.strip()


# Module-level singleton for convenience
JD = ParsedJD()

def get_parsed_jd() -> dict:
    import dataclasses
    return dataclasses.asdict(JD)

def get_jd_text() -> str:
    return JD.get_jd_text()

logger.info("ParsedJD loaded: role=%s, company=%s", JD.role_title, JD.company)
