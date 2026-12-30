
from .router import route
from .domains import healthcare, finance, business, coding

DOMAIN_FACTORIES = {
    "healthcare": healthcare.create,
    "finance": finance.create,
    "business": business.create,
    "coding": coding.create,
}
