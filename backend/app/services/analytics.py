# backend/app/services/analytics.py
from app.db.models import get_stats
from typing import Dict

def summary() -> Dict:
    """
    Fonction utilitaire pour obtenir un résumé simple.
    """
    return get_stats()
