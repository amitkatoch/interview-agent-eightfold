import json
import random
from typing import Dict, List

class InterviewEngine:
    def __init__(self, role_json_path: str):
        with open(role_json_path, 'r', encoding='utf-8') as f:
            self.role = json.load(f)
        self.questions = self.role.get("question_flow", [])
        self.asked = []
        self.history = []  # list of (question, answer, metadata)

    def start_session(self):
        self.asked = []
        self.history = []

    def next_question(self, difficulty_preference=None):
        remaining = [q for q in self.questions if q['id'] not in self.asked]
        # simple priority: prefer requested difficulty, else random
        if difficulty_preference:
            filtered = [q for q in remaining if q.get('difficulty') == difficulty_preference]
            if filtered:
                chosen = random.choice(filtered)
            else:
                chosen = random.choice(remaining) if remaining else None
        else:
            chosen = random.choice(remaining) if remaining else None
        if chosen:
            self.asked.append(chosen['id'])
        return chosen

    def register_answer(self, question_id: str, user_answer: str, metadata: Dict = None):
        metadata = metadata or {}
        question = next((q for q in self.questions if q['id'] == question_id), None)
        self.history.append({
            "question": question,
            "answer": user_answer,
            "metadata": metadata
        })

    def get_history(self):
        return self.history
