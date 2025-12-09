from typing import List, Dict
from app.models.schemas import SkillRecommendation, InterviewQuestion, ResumeImprovement
import random
import re
from difflib import SequenceMatcher

class RecommendationEngine:
    """Generate personalized recommendations"""
    
    @staticmethod
    def generate_skill_recommendations(
        current_skills: List[str],
        target_skills: List[str]
    ) -> List[SkillRecommendation]:
        """Generate skill gap recommendations"""
        recommendations = []
        missing_skills = [s for s in target_skills if s.lower() not in [c.lower() for c in current_skills]]
        
        for skill in missing_skills[:10]:  # Top 10
            priority = "high" if skill.lower() in ["python", "java", "react", "aws"] else "medium"
            
            recommendations.append(SkillRecommendation(
                skill=skill,
                priority=priority,
                resources=[
                    f"https://www.coursera.org/search?query={skill}",
                    f"https://www.udemy.com/courses/search/?q={skill}",
                ]
            ))
        
        return recommendations
    
    @staticmethod
    def generate_interview_questions(
        job_role: str,
        skills: List[str]
    ) -> List[InterviewQuestion]:
        """Generate practice interview questions"""
        questions = []
        
        # Technical questions
        technical_templates = [
            "Explain your experience with {skill}",
            "How would you implement {skill} in a production environment?",
            "What are the best practices for {skill}?",
            "Describe a challenging project where you used {skill}",
        ]
        
        for skill in skills[:5]:
            template = random.choice(technical_templates)
            questions.append(InterviewQuestion(
                question=template.format(skill=skill),
                category="Technical",
                difficulty="Medium"
            ))
        
        # Behavioral questions
        behavioral = [
            InterviewQuestion(
                question="Tell me about a time you faced a significant challenge at work and how you overcame it.",
                category="Behavioral",
                difficulty="Medium"
            ),
            InterviewQuestion(
                question="Describe a situation where you had to work with a difficult team member.",
                category="Behavioral",
                difficulty="Medium"
            ),
            InterviewQuestion(
                question="How do you prioritize tasks when working on multiple projects?",
                category="Behavioral",
                difficulty="Easy"
            ),
            InterviewQuestion(
                question="Give an example of when you demonstrated leadership.",
                category="Behavioral",
                difficulty="Hard"
            ),
        ]
        
        questions.extend(behavioral)
        
        return questions
    
    @staticmethod
    def generate_resume_improvements(
        resume_text: str,
        sections: Dict
    ) -> List[ResumeImprovement]:
        """Generate resume improvement suggestions"""
        improvements = []
        
        # Check for summary
        if not sections.get("Summary", False):
            improvements.append(ResumeImprovement(
                section="Summary",
                current="Missing professional summary",
                suggestion="Add a 2-3 sentence summary highlighting your key strengths, experience, and career goals",
                impact="High"
            ))
        
        # Check for quantifiable achievements
        if not any(char.isdigit() for char in resume_text):
            improvements.append(ResumeImprovement(
                section="Experience",
                current="Lacks quantifiable achievements",
                suggestion="Add metrics and numbers (e.g., 'Increased efficiency by 30%', 'Managed team of 5')",
                impact="High"
            ))
        
        # Check for action verbs
        weak_verbs = ["did", "worked on", "responsible for"]
        if any(verb in resume_text.lower() for verb in weak_verbs):
            improvements.append(ResumeImprovement(
                section="Experience",
                current="Uses weak action verbs",
                suggestion="Replace with strong action verbs: 'Developed', 'Implemented', 'Led', 'Achieved', 'Optimized'",
                impact="Medium"
            ))
        
        return improvements

    @staticmethod
    def generate_sample_answer(question: str, skills: List[str] = None) -> str:
        """Create a concise model answer for a given interview question."""
        q = question.lower()
        skills = skills or []
        # Behavioral questions -> STAR format
        if any(term in q for term in ["tell me about a time", "describe a situation", "give an example", "how did you"]):
            sample = (
                "Situation: Briefly describe the context. Task: State the goal. "
                "Action: Explain what you did and what skills you used. "
                "Result: Share measurable outcomes or lessons learned."
            )
            if skills:
                sample += " Skills to highlight: " + ", ".join(skills[:5])
            return sample

        # Technical design/implementation questions
        if any(term in q for term in ["how would you implement", "design", "implement", "architecture"]):
            parts = ["Outline the approach, list core components, discuss trade-offs, and mention testing/deployment."]
            if skills:
                parts.append("Mention using: " + ", ".join(skills[:5]))
            return " ".join(parts)

        # Experience or explain questions
        if any(term in q for term in ["explain your experience", "what is", "explain"]):
            return "Provide a concise background, specific examples, and the impact of your work. Mention relevant tools and measurable results."

        # Default: brief structured answer
        default = "Give a concise, structured answer: brief summary, key steps or skills, and a result or takeaway."
        if skills:
            default += " Skills to highlight: " + ", ".join(skills[:5])
        return default

    @staticmethod
    def evaluate_interview_answer(question: str, user_answer: str, skills: List[str] = None) -> Dict:
        """Evaluate the user's answer and provide feedback, score and an improved sample answer.

        Uses simple heuristics: keyword coverage + token similarity via SequenceMatcher.
        """
        skills = skills or []
        sample = RecommendationEngine.generate_sample_answer(question, skills)

        # Keyword coverage
        user_lower = (user_answer or "").lower()
        keywords_found = [kw for kw in skills if kw.lower() in user_lower]
        coverage = len(keywords_found) / max(1, len(skills)) if skills else 0.0

        # Token similarity (fallback semantic proxy)
        sm = SequenceMatcher(None, re.sub(r"\s+", " ", user_lower).strip(), re.sub(r"\s+", " ", sample.lower()).strip())
        sim_score = sm.ratio()

        # Combine: 70% semantic, 30% keyword coverage
        score = sim_score * 0.7 + coverage * 0.3
        score_pct = int(round(min(max(score, 0.0), 1.0) * 100))

        feedback_items = []
        if score_pct >= 80:
            feedback_items.append("Strong answer: clear structure and relevant skills mentioned.")
        elif score_pct >= 50:
            feedback_items.append("Good answer but can be improved: add more concrete examples and measurable results.")
        else:
            feedback_items.append("Needs improvement: use STAR format for behavioral questions, highlight measurable outcomes and relevant skills.")

        if skills:
            feedback_items.append(f"Mentioned {len(keywords_found)}/{len(skills)} target skills: {', '.join(keywords_found) if keywords_found else 'none'}")
            missing = [s for s in skills if s not in keywords_found]
            if missing:
                feedback_items.append("Consider mentioning: " + ", ".join(missing[:5]))

        polished = sample
        if score_pct < 60:
            polished += " Example template: [Situation] ... [Action] ... [Result] ..."

        return {
            "score": score_pct,
            "similarity": round(sim_score, 3),
            "feedback": feedback_items,
            "sample_answer": polished
        }
