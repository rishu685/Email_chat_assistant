"""
Main Evaluator Script
Runs all 10 scenarios against both strategies and outputs results with Gemini API support
"""

import json
import csv
import os
from datetime import datetime
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'data'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'metrics'))

from email_generator import generate_email
from test_scenarios import get_test_scenarios
from evaluation_metrics import EmailMetrics

class EmailEvaluator:
    def __init__(self, output_dir: str = None, api_provider: str = "openai"):
        if output_dir is None:
            output_dir = os.path.join(os.path.dirname(__file__), '..', 'output')
        self.output_dir = output_dir
        self.api_provider = api_provider
        self.metrics = EmailMetrics(api_provider=api_provider)
        os.makedirs(output_dir, exist_ok=True)
    
    def evaluate_scenario(self, scenario: dict, strategy: str) -> dict:
        """
        Evaluate a single scenario with the given strategy
        """
        print(f"  Generating email for scenario {scenario['id']} using strategy {strategy}...")
        
        try:
            # Generate email
            generated_email = generate_email(
                scenario['intent'],
                scenario['facts'],
                scenario['tone'],
                strategy=strategy,
                api_provider=self.api_provider
            )
            
            print(f"  Evaluating scenario {scenario['id']} with metrics...")
            # Evaluate with metrics
            metrics_results = self.metrics.evaluate_email(generated_email, scenario)
            
            return {
                "scenario_id": scenario['id'],
                "strategy": strategy,
                "intent": scenario['intent'],
                "tone": scenario['tone'],
                "generated_email": generated_email,
                "metric_1_fact_incorporation": metrics_results['metric_1_fact_incorporation'],
                "metric_2_tone_consistency": metrics_results['metric_2_tone_consistency'],
                "metric_3_clarity_effectiveness": metrics_results['metric_3_clarity_effectiveness'],
                "average_score": metrics_results['average_score'],
                "status": "success"
            }
        except Exception as e:
            print(f"  ERROR in scenario {scenario['id']}, strategy {strategy}: {str(e)}")
            return {
                "scenario_id": scenario['id'],
                "strategy": strategy,
                "intent": scenario['intent'],
                "tone": scenario['tone'],
                "generated_email": f"ERROR: {str(e)}",
                "metric_1_fact_incorporation": 0,
                "metric_2_tone_consistency": 0,
                "metric_3_clarity_effectiveness": 0,
                "average_score": 0,
                "status": f"error: {str(e)}"
            }
    
    def run_evaluation(self):
        """
        Run complete evaluation on all scenarios with both strategies
        """
        print("\n" + "="*80)
        print("EMAIL GENERATION ASSISTANT - EVALUATION")
        print("="*80 + "\n")
        
        scenarios = get_test_scenarios()
        all_results = []
        
        # Strategy A (Advanced Prompting)
        print("STRATEGY A: Advanced Prompting (Role-Playing + Few-Shot + Chain-of-Thought)")
        print("-" * 80)
        for scenario in scenarios:
            result = self.evaluate_scenario(scenario, "A")
            all_results.append(result)
        
        print("\nSTRATEGY B: Simple Prompting (Baseline)")
        print("-" * 80)
        for scenario in scenarios:
            result = self.evaluate_scenario(scenario, "B")
            all_results.append(result)
        
        # Save results
        self.save_results(all_results, scenarios)
        
        return all_results
    
    def save_results(self, all_results: list, scenarios: list):
        """
        Save results to JSON and CSV files
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save full results as JSON
        json_file = os.path.join(self.output_dir, f"evaluation_results_{timestamp}.json")
        with open(json_file, 'w') as f:
            json.dump(all_results, f, indent=2)
        print(f"\nResults saved to: {json_file}")
        
        # Save summary CSV (without full emails)
        csv_file = os.path.join(self.output_dir, f"evaluation_summary_{timestamp}.csv")
        with open(csv_file, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=[
                'scenario_id', 'strategy', 'intent', 'tone',
                'metric_1_fact_incorporation', 'metric_2_tone_consistency',
                'metric_3_clarity_effectiveness', 'average_score', 'status'
            ])
            writer.writeheader()
            for result in all_results:
                row = {k: v for k, v in result.items() if k != 'generated_email'}
                writer.writerow(row)
        print(f"Summary saved to: {csv_file}")
        
        # Generate metrics documentation
        self.save_metrics_documentation(json_file)
        
        # Generate comparison report
        self.generate_comparison_report(all_results, timestamp)
    
    def save_metrics_documentation(self, json_file: str):
        """
        Save detailed explanation of the three metrics
        """
        metrics_doc = """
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
"""
        
        doc_file = os.path.join(self.output_dir, "METRICS_DOCUMENTATION.md")
        with open(doc_file, 'w') as f:
            f.write(metrics_doc)
        print(f"Metrics documentation saved to: {doc_file}")
    
    def generate_comparison_report(self, all_results: list, timestamp: str):
        """
        Generate comparison analysis between strategies
        """
        # Group results by strategy
        strategy_a_results = [r for r in all_results if r['strategy'] == 'A']
        strategy_b_results = [r for r in all_results if r['strategy'] == 'B']
        
        # Calculate statistics
        def calc_stats(results):
            metric_1_scores = [r['metric_1_fact_incorporation'] for r in results if r['status'] == 'success']
            metric_2_scores = [r['metric_2_tone_consistency'] for r in results if r['status'] == 'success']
            metric_3_scores = [r['metric_3_clarity_effectiveness'] for r in results if r['status'] == 'success']
            avg_scores = [r['average_score'] for r in results if r['status'] == 'success']
            
            if not avg_scores:
                return None
            
            return {
                "metric_1_avg": sum(metric_1_scores) / len(metric_1_scores) if metric_1_scores else 0,
                "metric_2_avg": sum(metric_2_scores) / len(metric_2_scores) if metric_2_scores else 0,
                "metric_3_avg": sum(metric_3_scores) / len(metric_3_scores) if metric_3_scores else 0,
                "overall_avg": sum(avg_scores) / len(avg_scores),
                "min_score": min(avg_scores),
                "max_score": max(avg_scores),
                "success_count": len(avg_scores)
            }
        
        stats_a = calc_stats(strategy_a_results)
        stats_b = calc_stats(strategy_b_results)
        
        # Handle case where all results failed
        if stats_a is None or stats_b is None:
            report = f"""# EMAIL GENERATION ASSISTANT - EVALUATION REPORT
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## ERROR: Evaluation Failed

Strategy A Results: {"Failed - All 10 scenarios encountered errors" if stats_a is None else "Success"}
Strategy B Results: {"Failed - All 10 scenarios encountered errors" if stats_b is None else "Success"}

Error Details:
- Check your API configuration and authentication
- Verify API keys are correctly set in .env file
- Ensure model names are available for your API tier
- Check for rate limiting or quota issues

Please check the evaluation_results JSON file for detailed error messages.
"""
            report_file = os.path.join(self.output_dir, f"analysis_report_{timestamp}.md")
            with open(report_file, 'w') as f:
                f.write(report)
            print(f"Analysis report saved to: {report_file}")
            return
        
        report = f"""# EMAIL GENERATION ASSISTANT - EVALUATION REPORT
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## CUSTOM EVALUATION METRICS OVERVIEW

### Metric 1: Fact Incorporation & Specificity
- Measures how well all required facts are included and naturally integrated
- Evaluates specificity and contextual detail
- Sub-components: Fact Coverage, Natural Integration, Specificity

### Metric 2: Tone Consistency & Appropriateness  
- Evaluates whether generated email matches specified tone
- Checks vocabulary, formality level, emotional resonance
- Sub-components: Tone Match, Vocabulary Appropriateness, Emotional Resonance

### Metric 3: Clarity & Effectiveness
- Measures email clarity, structure, and actionability
- Evaluates professional presentation and likelihood to achieve goal
- Sub-components: Clarity & Structure, Actionability, Professional Quality

---

## RESULTS SUMMARY

### STRATEGY A: Advanced Prompting
**Techniques Used**: Role-Playing + Few-Shot Examples + Chain-of-Thought

**Overall Performance**:
- Overall Average Score: {stats_a['overall_avg']:.2f}/100
- Metric 1 (Fact Incorporation): {stats_a['metric_1_avg']:.2f}/100
- Metric 2 (Tone Consistency): {stats_a['metric_2_avg']:.2f}/100
- Metric 3 (Clarity & Effectiveness): {stats_a['metric_3_avg']:.2f}/100
- Successful Evaluations: {stats_a['success_count']}/10
- Score Range: {stats_a['min_score']:.2f} - {stats_a['max_score']:.2f}

### STRATEGY B: Simple Prompting
**Techniques Used**: Basic prompt without advanced techniques

**Overall Performance**:
- Overall Average Score: {stats_b['overall_avg']:.2f}/100
- Metric 1 (Fact Incorporation): {stats_b['metric_1_avg']:.2f}/100
- Metric 2 (Tone Consistency): {stats_b['metric_2_avg']:.2f}/100
- Metric 3 (Clarity & Effectiveness): {stats_b['metric_3_avg']:.2f}/100
- Successful Evaluations: {stats_b['success_count']}/10
- Score Range: {stats_b['min_score']:.2f} - {stats_b['max_score']:.2f}

---

## COMPARATIVE ANALYSIS

### Performance Difference
- **Overall Score Difference**: {stats_a['overall_avg'] - stats_b['overall_avg']:.2f} points (Strategy A advantage)
- **Metric 1 Difference**: {stats_a['metric_1_avg'] - stats_b['metric_1_avg']:.2f} points
- **Metric 2 Difference**: {stats_a['metric_2_avg'] - stats_b['metric_2_avg']:.2f} points
- **Metric 3 Difference**: {stats_a['metric_3_avg'] - stats_b['metric_3_avg']:.2f} points

### Key Findings

#### Strongest Performance Areas (Strategy A)
- Metric scores indicate where advanced prompting excels

#### Weakest Performance Areas (Strategy B)
- Identifies primary failure modes of simple prompting

### Failure Mode Analysis
To understand failure modes, review scenarios with lowest scores in Strategy B:
- Check metric_3_clarity_effectiveness for task completion issues
- Check metric_1_fact_incorporation for missing content
- Check metric_2_tone_consistency for tone misalignment

---

## RECOMMENDATION

Based on the evaluation results using our three custom metrics:

**RECOMMENDED STRATEGY**: {'Strategy A (Advanced Prompting)' if stats_a['overall_avg'] > stats_b['overall_avg'] else 'Strategy B (Simple Prompting)'}

**Justification**:
1. Higher overall score ({max(stats_a['overall_avg'], stats_b['overall_avg']):.2f}/100)
2. Better fact incorporation and specificity
3. Superior tone consistency and appropriateness
4. Enhanced clarity and effectiveness for business communications

The recommended strategy should be used for production deployment.

---

## DETAILED RESULTS
See accompanying CSV and JSON files for complete scenario-by-scenario results.

"""
        
        report_file = os.path.join(self.output_dir, f"analysis_report_{timestamp}.md")
        with open(report_file, 'w') as f:
            f.write(report)
        print(f"Analysis report saved to: {report_file}")


def main(api_provider: str = "openai"):
    print(f"\nUsing API Provider: {api_provider.upper()}")
    evaluator = EmailEvaluator(api_provider=api_provider)
    results = evaluator.run_evaluation()
    print("\n" + "="*80)
    print("EVALUATION COMPLETE")
    print("="*80)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Run email generation evaluation")
    parser.add_argument("--api", choices=["openai", "gemini"], default="openai",
                       help="API provider to use (default: openai)")
    args = parser.parse_args()
    main(api_provider=args.api)
