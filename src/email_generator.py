"""
Email Generation Assistant with Advanced Prompt Engineering
Implements Role-Playing, Few-Shot Examples, and Chain-of-Thought techniques
Supports both OpenAI and Gemini APIs
"""

import os
from dotenv import load_dotenv
from openai import OpenAI
import google.generativeai as genai

load_dotenv()

class EmailGenerator:
    def __init__(self, model: str = "gpt-3.5-turbo", api_provider: str = "openai"):
        """
        Initialize Email Generator
        
        Args:
            model: Model name (e.g., "gpt-3.5-turbo" for OpenAI, "gemini-1.5-flash" for Gemini)
            api_provider: "openai" or "gemini"
        """
        self.api_provider = api_provider
        self.model = model
        
        if api_provider == "openai":
            self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        elif api_provider == "gemini":
            genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
            # Use gemini-pro (compatible with deprecated google.generativeai package)
            self.model = "gemini-pro"
            self.client = genai.GenerativeModel(self.model)
        else:
            raise ValueError(f"Unsupported API provider: {api_provider}")
    
    def generate_email_strategy_a(self, intent: str, facts: list, tone: str) -> str:
        """
        Strategy A: Advanced Prompt Engineering
        Uses Role-Playing + Few-Shot Examples + Chain-of-Thought
        """
        
        # Few-shot examples
        few_shot_examples = """
EXAMPLE 1:
Intent: Follow up after meeting
Facts: Discussed Q3 roadmap, agreed on timeline, need budget approval
Tone: Professional and friendly
Output: Dear [Recipient],

Thank you for taking the time to meet with me yesterday to discuss our Q3 roadmap. I appreciated your insights and our alignment on the project timeline.

As we discussed, the next critical step is obtaining budget approval for the initiatives we outlined. I'd like to schedule a brief meeting with the finance team this week to move this forward.

I'll send a calendar invite by end of day tomorrow. Please let me know if you have any availability.

Best regards,
[Your Name]

---

EXAMPLE 2:
Intent: Request for proposal details
Facts: Looking for pricing, implementation timeline, support options
Tone: Urgent and direct
Output: Hi there,

I need to move quickly on this initiative. Can you provide the following by EOD tomorrow?

1. Detailed pricing breakdown
2. Implementation timeline and milestones
3. Support and SLA options

Time is of the essence for our team, so any expedited details would be appreciated.

Thanks,
[Your Name]
"""

        facts_str = "\n".join(f"- {fact}" for fact in facts)
        
        system_prompt = f"""You are an expert professional email ghostwriter with 15+ years of experience crafting compelling business communications. Your emails are known for being clear, concise, persuasive, and perfectly tailored to the intended tone.

Your task is to compose a professional email based on the provided criteria.

{few_shot_examples}

---

INSTRUCTIONS:

Think through this step-by-step following the Chain-of-Thought approach:
1. Identify the core message and what action/response you want
2. Determine the best structure (greeting, context, key points, call-to-action, closing)
3. Select vocabulary and phrasing that matches the tone
4. Ensure all provided facts are seamlessly integrated
5. Review for clarity, professionalism, and tone consistency

Now generate the email:

Intent: {intent}
Facts to include:
{facts_str}
Tone: {tone}

Requirements:
- Include ALL facts naturally in the email body
- Match the specified tone exactly
- Keep email concise (200-300 words)
- Include appropriate greeting and closing
- Be specific and actionable where relevant

Please write the professional email following the Chain-of-Thought reasoning provided above."""

        if self.api_provider == "openai":
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": "Please write the professional email."}
                ],
                temperature=0.7,
                max_tokens=500
            )
            return response.choices[0].message.content
        else:  # gemini
            response = self.client.generate_content(
                system_prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.7,
                    max_output_tokens=500
                )
            )
            return response.text
    
    def generate_email_strategy_b(self, intent: str, facts: list, tone: str) -> str:
        """
        Strategy B: Simpler prompt without advanced techniques
        Used for model comparison
        """
        
        facts_str = "\n".join(f"- {fact}" for fact in facts)
        
        simple_prompt = f"""Write a professional email with the following:
Intent: {intent}
Facts to include: {facts_str}
Tone: {tone}

Make sure to include all the facts and match the tone."""

        if self.api_provider == "openai":
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "user", "content": simple_prompt}
                ],
                temperature=0.7,
                max_tokens=500
            )
            return response.choices[0].message.content
        else:  # gemini
            response = self.client.generate_content(
                simple_prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.7,
                    max_output_tokens=500
                )
            )
            return response.text

def generate_email(intent: str, facts: list, tone: str, strategy: str = "A", api_provider: str = "openai", model: str = None) -> str:
    """
    Main function to generate emails
    
    Args:
        intent: The core purpose of the email
        facts: List of key facts to include
        tone: Desired tone (e.g., "formal", "casual", "urgent", "empathetic")
        strategy: "A" for advanced prompting, "B" for simple prompting
        api_provider: "openai" or "gemini"
        model: Model name (defaults to "gpt-3.5-turbo" for OpenAI, "gemini-1.5-flash" for Gemini)
    
    Returns:
        Generated email text
    """
    if model is None:
        model = "gpt-3.5-turbo" if api_provider == "openai" else "gemini-1.5-flash"
    
    generator = EmailGenerator(model=model, api_provider=api_provider)
    
    if strategy == "A":
        return generator.generate_email_strategy_a(intent, facts, tone)
    else:
        return generator.generate_email_strategy_b(intent, facts, tone)


if __name__ == "__main__":
    # Test the generator
    test_intent = "Follow up after an initial consultation"
    test_facts = [
        "Discussed implementation timeline of 6 weeks",
        "Agreed on budget of $50,000",
        "Next meeting scheduled for Friday"
    ]
    test_tone = "professional and warm"
    
    print("Strategy A (Advanced Prompting):")
    print(generate_email(test_intent, test_facts, test_tone, strategy="A"))
    print("\n" + "="*80 + "\n")
    print("Strategy B (Simple Prompting):")
    print(generate_email(test_intent, test_facts, test_tone, strategy="B"))
