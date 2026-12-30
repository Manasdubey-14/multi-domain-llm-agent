
"""Query router using weighted keyword classification."""

import re

DOMAINS = ["healthcare", "finance", "business", "coding"]

ROUTE_KEYWORDS = {
    "healthcare": [
        "symptom", "flu", "medical", "doctor", "health",
        "diagnosis", "treatment", "medicine", "illness",
        "sleep", "nutrition", "disease", "hospital",
        "mental health", "wellness", "patient", "exercise",
        "infection", "blood pressure", "heart rate"
    ],

    "finance": [
        "stock", "investment", "investing", "portfolio",
        "financial", "earnings", "sec", "trading",
        "compound interest", "simple interest",
        "interest rate", "mutual fund", "sip",
        "inflation", "dividend", "capital gains",
        "loan", "credit", "debt", "budget",
        "cryptocurrency", "forex", "profit and loss"
    ],

    "business": [
        "competitor", "startup", "business", "strategy",
        "kpi", "revenue", "growth", "pitch",
        "swot", "marketing", "sales", "customer",
        "management", "entrepreneurship", "operations",
        "market research", "business plan",
        "product launch", "leadership"
    ],

    "coding": [
        "python", "javascript", "java", "programming",
        "code", "coding", "debug", "error",
        "function", "class", "import", "api",
        "database", "algorithm", "software",
        "react", "fastapi", "html", "css",
        "docker", "machine learning", "neural network"
    ]
}


def contains_keyword(query: str, keyword: str) -> bool:
    """Match complete words or phrases."""
    pattern = r"(?<!\w)" + re.escape(keyword) + r"(?!\w)"
    return re.search(pattern, query) is not None


def route(query: str) -> str:
    """Classify a query into one of the supported domains."""

    query_lower = query.lower()

    scores = {}

    for domain, keywords in ROUTE_KEYWORDS.items():
        score = 0

        for keyword in keywords:
            if contains_keyword(query_lower, keyword):
                # Multi-word phrases are more informative.
                score += 2 if " " in keyword else 1

        scores[domain] = score

    # Select the domain with the highest keyword score.
    best_domain = max(scores, key=scores.get)

    if scores[best_domain] > 0:
        return best_domain

    # Legacy fallback when no domain keywords are detected.
    return "coding"


def create(domain, model):
    """Compatibility helper."""
    return route
