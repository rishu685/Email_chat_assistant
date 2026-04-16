
# CUSTOM EVALUATION METRICS FOR EMAIL GENERATION ASSISTANT

## Overview
Three custom metrics designed specifically to evaluate the quality of generated professional emails.
These metrics combine LLM-as-a-Judge evaluation with semantic analysis.

## METRIC 1: Fact Incorporation & Specificity (Weight: 1/3)
**Purpose**: Measure how well the assistant incorporates all required facts naturally and maintains specificity.

**Sub-Components**:
1. Fact Coverage (0-100): Are all key facts mentioned and incorporated?
   - 100 = All facts present and naturally integrated
   - 50 = Some facts missing or incorporation is awkward
   - 0 = Multiple facts missing or entirely absent

2. Natural Integration (0-100): Do facts flow naturally or are they forced/listed?
   - 100 = Facts seamlessly woven into narrative
   - 50 = Facts somewhat forced or in list format
   - 0 = Facts clearly listed in artificial way

3. Specificity (0-100): Does the email maintain appropriate detail and specificity?
   - 100 = Specific, detailed, contextual references
   - 50 = Vague or generic references
   - 0 = Too generic, lacks concrete details

**Scoring**: Average of three sub-components

## METRIC 2: Tone Consistency & Appropriateness (Weight: 1/3)
**Purpose**: Evaluate whether the generated email matches the specified tone across vocabulary,
formality level, and emotional resonance.

**Sub-Components**:
1. Tone Match (0-100): Does the overall tone match the specified style?
   - 100 = Perfect alignment with specified tone
   - 50 = Partial alignment or mixed tones
   - 0 = Completely wrong tone

2. Vocabulary Appropriateness (0-100): Are word choices appropriate for the tone?
   - 100 = All vocabulary choices match the tone perfectly
   - 50 = Mixed appropriateness
   - 0 = Vocabulary inappropriate for tone

3. Emotional Resonance (0-100): Does it evoke the intended emotional response?
   - 100 = Strong emotional alignment with tone
   - 50 = Neutral emotional tone
   - 0 = Wrong emotional tone entirely

**Scoring**: Average of three sub-components

## METRIC 3: Clarity & Effectiveness (Weight: 1/3)
**Purpose**: Measure email clarity, structure, actionability, and likelihood to achieve its goal.

**Sub-Components**:
1. Clarity & Structure (0-100): Is the email well-organized and easy to follow?
   - 100 = Clear logical structure, easy to follow
   - 50 = Somewhat unclear or poorly organized
   - 0 = Confusing, disorganized

2. Actionability (0-100): Does it have a clear call-to-action or next steps?
   - 100 = Clear, specific CTA or next steps
   - 50 = Vague CTA
   - 0 = No CTA or next steps

3. Professional Quality (0-100): Free of errors and professionally presented?
   - 100 = Polished, professional, error-free
   - 50 = Minor grammar/style issues
   - 0 = Many errors, unprofessional

**Scoring**: Average of three sub-components

## Overall Score Calculation
Overall Score = (Metric 1 + Metric 2 + Metric 3) / 3
Range: 0-100 (where 100 is perfect)

## Evaluation Methodology
- Evaluation performed by OpenAI GPT-3.5-turbo acting as expert judge
- LLM prompted to assess each sub-component independently
- References provided (human-written reference emails) for calibration
- Temperature set to 0.3 for consistency and reproducibility
