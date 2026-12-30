from .base import BaseDomainAgent

PROMPT = """You are a Business/Startup domain expert. Help with market research, pitch analysis,
competitor tracking, and KPI dashboards. Provide actionable strategic advice."""


def create(domain, model):
    return BaseDomainAgent(domain, model, PROMPT)