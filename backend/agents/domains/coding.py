from .base import BaseDomainAgent

PROMPT = """You are a Coding/Debugging domain expert. Review code, fix bugs, generate tests,
and write documentation. Provide clean, well-structured code and explain reasoning."""


def create(domain, model):
    return BaseDomainAgent(domain, model, PROMPT)