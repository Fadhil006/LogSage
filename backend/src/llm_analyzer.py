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
    
    def generate_cluster_insight(self, cluster_template, sample_logs, cluster_id):
        """
        Generate comprehensive insight for a log cluster to be stored in ChromaDB.
        Returns natural language explanation and suggested fix.
        
        This uses a carefully crafted prompt template to get consistent, actionable insights.
        """
        
        prompt = f"""You are an expert log analyst. Analyze this log pattern and provide clear, actionable insights.

Cluster ID: {cluster_id}
Log Template Pattern: {cluster_template}

Sample Log Entries:
"""
        for i, log in enumerate(sample_logs[:5], 1):
            prompt += f"\n{i}. {log}"
        
        prompt += """

Provide your analysis in this EXACT format (no extra text):

EXPLANATION:
[Write 2-3 concise sentences explaining what this log pattern represents. Focus on: What action/event is happening? Is this normal or problematic? What system/component does this affect?]

FIX:
[Provide specific, actionable steps. If it's an error: suggest how to fix it. If it's a warning: explain when to act. If it's normal: mention what metric/pattern to monitor. Keep it under 3 sentences.]

Rules:
- Be developer-friendly and practical
- Use clear, non-technical language where possible
- Focus on actionable insights
- Keep it concise (max 150 words total)"""

        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(
                    temperature=LLM_TEMPERATURE,
                )
            )
            
            # Parse the response to extract explanation and fix
            response_text = response.text.strip()
            
            explanation = ""
            fix = ""
            
            # Try to parse structured response
            if "EXPLANATION:" in response_text and "FIX:" in response_text:
                parts = response_text.split("EXPLANATION:")
                if len(parts) > 1:
                    rest = parts[1].split("FIX:")
                    explanation = rest[0].strip()
                    if len(rest) > 1:
                        fix = rest[1].strip()
                        # Clean up any trailing sections
                        if "Rules:" in fix:
                            fix = fix.split("Rules:")[0].strip()
            
            # Fallback if parsing failed or empty results
            if not explanation or not fix:
                # Try to split by newlines and find sections
                lines = response_text.split('\n')
                in_explanation = False
                in_fix = False
                exp_lines = []
                fix_lines = []
                
                for line in lines:
                    line = line.strip()
                    if line.upper().startswith('EXPLANATION'):
                        in_explanation = True
                        in_fix = False
                        continue
                    elif line.upper().startswith('FIX'):
                        in_explanation = False
                        in_fix = True
                        continue
                    
                    if in_explanation and line:
                        exp_lines.append(line)
                    elif in_fix and line:
                        fix_lines.append(line)
                
                explanation = ' '.join(exp_lines) if exp_lines else explanation
                fix = ' '.join(fix_lines) if fix_lines else fix
            
            # Final fallback
            if not explanation:
                explanation = "This log pattern requires analysis. Please review the sample logs below."
            if not fix:
                fix = "Monitor this pattern for unusual frequency or error rates."
            
            return {
                "explanation": explanation,
                "fix": fix,
                "raw_response": response_text
            }
            
        except Exception as e:
            return {
                "explanation": f"Error generating insight: {str(e)}",
                "fix": "Unable to generate fix due to error.",
                "raw_response": ""
            }
