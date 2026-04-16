"""
Custom Evaluation Metrics for Email Generation Assistant

Metric 1: Fact Incorporation & Specificity (0-100)
- Measures how well all required facts are included and naturally integrated
- Not just mentioned in list format, but woven into narrative

Metric 2: Tone Consistency & Appropriateness (0-100)
- Evaluates whether tone matches the specified style
- Checks vocabulary, formality, sentence complexity, emotional resonance

Metric 3: Clarity & Effectiveness (0-100)
- Measures email clarity, structure, actionability
- Evaluates likelihood to achieve intended business goal
"""

import os
from dotenv import load_dotenv
from openai import OpenAI
import google.generativeai as genai
import re
from typing import Dict, Tuple
from nltk.tokenize import sent_tokenize
from textblob import TextBlob

load_dotenv()

class EmailMetrics:
    def __init__(self, api_provider: str = "openai", model: str = None):
        """
        Initialize metrics evaluator
        
        Args:
            api_provider: "openai" or "gemini"
            model: Model name (defaults based on provider)
        """
        self.api_provider = api_provider
        
        if api_provider == "openai":
            self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
            self.model = model or "gpt-3.5-turbo"
        elif api_provider == "gemini":
            genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
            # Use gemini-pro (compatible with deprecated google.generativeai package)
            self.model = "gemini-pro"
            self.client = genai.GenerativeModel(self.model)
        else:
            raise ValueError(f"Unsupported API provider: {api_provider}")
    
    def _call_llm(self, prompt: str) -> str:
        """Helper method to call LLM via appropriate API"""
        if self.api_provider == "openai":
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=100
            )
            return response.choices[0].message.content.strip()
        else:  # gemini
            response = self.client.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.3,
                    max_output_tokens=100
                )
            )
            return response.text.strip()
    
    # ==================== METRIC 1: Fact Incorporation & Specificity ====================
    def metric_1_fact_incorporation(self, generated_email: str, facts: list, reference_email: str) -> float:
        """
        Metric 1: Fact Incorporation & Specificity Score (0-100)
        
        Measures:
        - How many required facts are present in the generated email
        - How naturally they're integrated (not just a list)
        - Semantic similarity to how facts appear in reference email
        - Specificity and detail level
        """
        
        # Use LLM as judge for deeper understanding
        facts_str = "\n".join(f"- {fact}" for fact in facts)
        reference_str = reference_email
        generated_str = generated_email
        
        prompt = f"""You are an expert email evaluator. Analyze how well the GENERATED EMAIL incorporates the KEY FACTS compared to the REFERENCE EMAIL.

KEY FACTS that should be included:
{facts_str}

REFERENCE EMAIL (shows ideal incorporation):
{reference_str}

GENERATED EMAIL (to evaluate):
{generated_str}

Evaluate on these criteria (each 0-100):
1. Fact Coverage: Are all key facts mentioned/incorporated? (100 = all facts present and natural, 50 = some facts missing or awkward, 0 = facts missing)
2. Natural Integration: Do facts flow naturally or are they listed/forced? (100 = seamlessly integrated, 50 = somewhat forced, 0 = clearly listed/artificial)
3. Specificity: Does the email maintain appropriate detail level? (100 = specific and detailed, 50 = vague, 0 = too generic)

Provide ONLY three numbers, each on a new line, representing scores for each criterion.
Example output:
85
78
82"""

        scores_text = self._call_llm(prompt).split('\n')
        try:
            scores = [float(s.strip()) for s in scores_text if s.strip()]
            metric_1_score = sum(scores[:3]) / 3 if scores else 50.0
            return min(100, max(0, metric_1_score))
        except:
            return 50.0  # Default if parsing fails
    
    # ==================== METRIC 2: Tone Consistency & Appropriateness ====================
    def metric_2_tone_consistency(self, generated_email: str, tone: str, reference_email: str) -> float:
        """
        Metric 2: Tone Consistency & Appropriateness Score (0-100)
        
        Measures:
        - Vocabulary match to specified tone
        - Formality level consistency
        - Emotional tone and word choice
        - Sentence structure variety and complexity
        """
        
        prompt = f"""You are an expert in communication styles. Evaluate how well the GENERATED EMAIL matches the SPECIFIED TONE compared to the REFERENCE EMAIL.

SPECIFIED TONE: {tone}

REFERENCE EMAIL (shows ideal tone):
{reference_email}

GENERATED EMAIL (to evaluate):
{generated_email}

Evaluate on these criteria (each 0-100):
1. Tone Match: Does the email's overall tone match "{tone}"? (100 = perfect match, 50 = partially matches, 0 = wrong tone)
2. Vocabulary Appropriateness: Are word choices appropriate for the tone? (100 = all words match tone, 50 = mixed, 0 = inappropriate)
3. Emotional Resonance: Does it evoke the right emotional response? (100 = strong match, 50 = neutral, 0 = wrong emotional tone)

Provide ONLY three numbers, each on a new line.
Example output:
90
85
88"""

        scores_text = self._call_llm(prompt).split('\n')
        try:
            scores = [float(s.strip()) for s in scores_text if s.strip()]
            metric_2_score = sum(scores[:3]) / 3 if scores else 50.0
            return min(100, max(0, metric_2_score))
        except:
            return 50.0
    
    # ==================== METRIC 3: Clarity & Effectiveness ====================
    def metric_3_clarity_effectiveness(self, generated_email: str, intent: str, reference_email: str) -> float:
        """
        Metric 3: Clarity & Effectiveness Score (0-100)
        
        Measures:
        - Email structure and clarity
        - Actionability and call-to-action
        - Professional presentation
        - Likelihood to achieve intended goal
        - Grammar and readability
        """
        
        prompt = f"""You are an expert business communication evaluator. Assess how clearly and effectively the GENERATED EMAIL communicates its intent compared to the REFERENCE EMAIL.

INTENDED PURPOSE: {intent}

REFERENCE EMAIL (shows ideal effectiveness):
{reference_email}

GENERATED EMAIL (to evaluate):
{generated_email}

Evaluate on these criteria (each 0-100):
1. Clarity & Structure: Is the email well-organized and easy to follow? (100 = clear structure, 50 = somewhat unclear, 0 = confusing)
2. Actionability: Does it have a clear call-to-action or next steps? (100 = clear action/CTA, 50 = vague, 0 = no CTA)
3. Professional & Grammar: Is it free of errors and professional? (100 = polished/professional, 50 = minor issues, 0 = many errors)

Provide ONLY three numbers, each on a new line.
Example output:
92
88
95"""

        scores_text = self._call_llm(prompt).split('\n')
        try:
            scores = [float(s.strip()) for s in scores_text if s.strip()]
            metric_3_score = sum(scores[:3]) / 3 if scores else 50.0
            return min(100, max(0, metric_3_score))
        except:
            return 50.0
    
    def evaluate_email(self, generated_email: str, scenario: dict) -> Dict[str, float]:
        """
        Evaluate a generated email against all three metrics
        
        Args:
            generated_email: The email to evaluate
            scenario: Dictionary with 'intent', 'facts', 'tone', 'reference_email'
        
        Returns:
            Dictionary with scores for all three metrics
        """
        
        metric_1 = self.metric_1_fact_incorporation(
            generated_email,
            scenario['facts'],
            scenario['reference_email']
        )
        
        metric_2 = self.metric_2_tone_consistency(
            generated_email,
            scenario['tone'],
            scenario['reference_email']
        )
        
        metric_3 = self.metric_3_clarity_effectiveness(
            generated_email,
            scenario['intent'],
            scenario['reference_email']
        )
        
        return {
            "metric_1_fact_incorporation": metric_1,
            "metric_2_tone_consistency": metric_2,
            "metric_3_clarity_effectiveness": metric_3,
            "average_score": (metric_1 + metric_2 + metric_3) / 3
        }


if __name__ == "__main__":
    # Test metrics with sample email
    test_email = """Dear Sarah,

Thank you for our meeting on Tuesday. We discussed Q3 timeline and the budget of $45,000 was approved. The next meeting is scheduled for next week where we'll cover more details.

Best regards,
[Your Name]"""
    
    test_scenario = {
        "intent": "Follow up after meeting",
        "facts": [
            "Consultation was held on Tuesday afternoon",
            "Client expressed interest in Q3 implementation",
            "Budget of $45,000 was tentatively approved"
        ],
        "tone": "professional and warm",
        "reference_email": "Thank you for taking time to meet..."
    }
    
    metrics = EmailMetrics()
    print("Testing metrics (this will make API calls)...")
    # Uncomment below to test with actual API calls
    # results = metrics.evaluate_email(test_email, test_scenario)
    # print(results)
