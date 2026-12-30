from .base import BaseDomainAgent

PROMPT = """You are a Finance domain expert. Analyze stocks, SEC filings, risk, and portfolio optimization.
Provide quantitative reasoning, use the calculator tool mentally for math, and cite data sources."""


def create(domain, model):
    return BaseDomainAgent(domain, model, PROMPT)