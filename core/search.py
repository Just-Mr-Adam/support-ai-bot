from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sqlalchemy.orm import Session

from core.models import KnowledgeBaseEntry

def find_in_kb(session: Session, user_question: str, threshold: float = 0.5):
    kb_entries = session.query(KnowledgeBaseEntry).all()
    
    if not kb_entries:
        return None

    kb_questions = [entry.question for entry in kb_entries]

    vectorizer = TfidfVectorizer()
    kb_vectors = vectorizer.fit_transform(kb_questions)

    user_vector = vectorizer.transform([user_question])

    similarities = cosine_similarity(user_vector, kb_vectors)[0]

    best_match_index = similarities.argmax()
    best_score = similarities[best_match_index]

    if best_score >= threshold:
        return kb_entries[best_match_index]
    
    return None