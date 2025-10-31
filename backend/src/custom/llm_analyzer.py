import google.generativeai as genai
from config import GEMINI_API_KEY, LLM_MODEL, LLM_TEMPERATURE

class LLMLogAnalyzer:
    def __init__(self):
        genai.configure(api_key=GEMINI_API_KEY)
        self.model = genai.GenerativeModel(LLM_MODEL)
    
    def analyze_rare_patterns(self, rare_patterns, total_lines):
        prompt = f"""Analyze these rare log patterns.

Total lines: {total_lines}

Patterns:
"""
        for pattern in rare_patterns[:5]:
            prompt += f"\n- Count: {pattern['count']}, Template: {pattern['template']}"
        
        prompt += """

For critical patterns, provide:
- Severity (INFO/WARNING/ERROR/CRITICAL)
- Issue
- Action

Keep it brief."""

        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(
                    temperature=LLM_TEMPERATURE,
                )
            )
            return response.text
        except Exception as e:
            return f"Error analyzing patterns: {str(e)}"
    
    def classify_new_pattern(self, log_line, template):
        prompt = f"""Classify this log pattern:

Log: {log_line}
Template: {template}

Category: <Auth/DB/Network/System/App>
Severity: <INFO/WARN/ERROR/CRITICAL>
Status: <Normal/Anomaly>
Why: <brief explanation>"""

        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(
                    temperature=LLM_TEMPERATURE,
                )
            )
            return response.text
        except Exception as e:
            return f"Error classifying pattern: {str(e)}"
    
    def suggest_pattern_refinement(self, template, examples):
        prompt = f"""Template: {template}

Examples:
"""
        for ex in examples[:3]:
            prompt += f"\n- {ex}"
        
        prompt += """

Is this correct? Suggest improvements if needed."""

        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(
                    temperature=LLM_TEMPERATURE,
                )
            )
            return response.text
        except Exception as e:
            return f"Error suggesting refinement: {str(e)}"
    
    def refine_cluster_template(self, template, sample_logs, cluster_id):
        prompt = f"""Refine this log pattern:

Cluster: {cluster_id}
Template: {template}

Samples:
"""
        for log in sample_logs[:3]:
            prompt += f"\n- {log}"
        
        prompt += """

Provide:
Refined Template: <improved template>
Label: <descriptive name>
Severity: <INFO/WARNING/ERROR/CRITICAL>
Merge With: <cluster IDs or None>
Explanation: <brief explanation>"""

        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(
                    temperature=LLM_TEMPERATURE,
                )
            )
            return response.text
        except Exception as e:
            return f"Error refining template: {str(e)}"
    
    def suggest_preprocessing_rules(self, sample_logs):
        prompt = f"""Suggest preprocessing rules for these logs:

Sample Logs:
"""
        for log in sample_logs[:10]:
            prompt += f"\n- {log}"
        
        prompt += """

List:
1. Regex masks (pattern -> replacement)
2. Normalization rules"""

        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(
                    temperature=LLM_TEMPERATURE,
                )
            )
            return response.text
        except Exception as e:
            return f"Error suggesting preprocessing: {str(e)}"
    
    def explain_anomaly(self, log_line, template, context=None):
        prompt = f"""Explain this log anomaly:

Log Entry: {log_line}
Template: {template}
"""
        if context:
            prompt += f"Context: {context}\n"
        
        prompt += """

Provide:
1. What happened
2. Likely cause
3. Recommended action
4. Related systems to check"""

        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(
                    temperature=LLM_TEMPERATURE,
                )
            )
            return response.text
        except Exception as e:
            return f"Error explaining anomaly: {str(e)}"
    
    def merge_similar_clusters(self, cluster_templates):
        prompt = f"""Find templates that should be merged:

Templates:
"""
        for i, (cid, template) in enumerate(cluster_templates[:10], 1):
            prompt += f"\n{i}. [{cid}] {template}"
        
        prompt += """

List merge groups:
Group 1: [IDs] - <reason>
Group 2: [IDs] - <reason>

Only list if truly equivalent."""

        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(
                    temperature=LLM_TEMPERATURE,
                )
            )
            return response.text
        except Exception as e:
            return f"Error merging clusters: {str(e)}"
