"""
Dataset Preprocessing & NLP Enhancement
Processes raw Kaggle datasets for better analysis
"""

import json
import pandas as pd
import logging
from pathlib import Path
from typing import List, Dict, Set
from collections import Counter
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from app.services.skill_extractor import SkillExtractor
from app.utils.config import settings

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class DatasetPreprocessor:
    """Process and enhance raw datasets"""
    
    def __init__(self):
        self.skill_extractor = SkillExtractor()
        self.datasets_dir = Path(settings.datasets_dir)
        
        # Common skills database
        self.tech_skills = {
            "python", "java", "javascript", "c++", "c#", "golang", "rust",
            "ruby", "php", "swift", "kotlin", "typescript", "scala",
            "react", "angular", "vue", "django", "flask", "spring",
            "sql", "mongodb", "postgresql", "mysql", "redis", "elasticsearch",
            "aws", "azure", "gcp", "docker", "kubernetes", "jenkins",
            "git", "linux", "windows", "macos", "unix",
            "html", "css", "bootstrap", "tailwind",
            "machine learning", "deep learning", "nlp", "computer vision",
            "tensorflow", "pytorch", "scikit-learn", "pandas", "numpy",
            "rest api", "graphql", "microservices", "agile", "scrum"
        }
    
    def load_raw_dataset(self, dataset_path: str) -> pd.DataFrame:
        """Load raw CSV dataset"""
        try:
            df = pd.read_csv(dataset_path)
            logger.info(f"✓ Loaded {dataset_path}: {len(df)} rows")
            return df
        except Exception as e:
            logger.error(f"✗ Failed to load {dataset_path}: {str(e)}")
            return pd.DataFrame()
    
    def extract_and_enhance_jobs(self, df: pd.DataFrame) -> List[Dict]:
        """Extract and enhance job postings with NLP"""
        enhanced_jobs = []
        
        for idx, row in df.iterrows():
            if idx % 100 == 0:
                logger.info(f"Processing row {idx}/{len(df)}...")
            
            try:
                # Get title and description
                title = self._get_field(row, ['job_title', 'title', 'job_name'])
                description = self._get_field(row, ['job_description', 'description', 'desc', 'about_the_job'])
                company = self._get_field(row, ['company_name', 'company', 'employer'])
                
                if not (title and description):
                    continue
                
                # Combine text for skill extraction
                combined_text = f"{title} {description}"
                
                # Extract skills
                skills = self.skill_extractor.extract_skills(combined_text)
                
                # Enhance with additional processing
                job_data = {
                    'id': f"job_{idx}",
                    'title': title,
                    'description': description,
                    'company': company or "Unknown",
                    'skills': list(set(skills)),  # Deduplicate
                    'skill_count': len(set(skills)),
                    'keywords': self._extract_keywords(description),
                    'level': self._detect_level(title),
                    'domain': self._detect_domain(description),
                    'salary': self._extract_salary(row),
                    'location': self._get_field(row, ['location', 'city', 'country']),
                    'raw_row': row.to_dict()
                }
                
                enhanced_jobs.append(job_data)
            
            except Exception as e:
                logger.debug(f"Skipped row {idx}: {str(e)}")
                continue
        
        logger.info(f"✓ Enhanced {len(enhanced_jobs)} jobs")
        return enhanced_jobs
    
    def generate_skill_statistics(self, jobs: List[Dict]) -> Dict:
        """Generate statistics about skills in dataset"""
        all_skills = []
        
        for job in jobs:
            all_skills.extend(job.get('skills', []))
        
        skill_counts = Counter(all_skills)
        
        stats = {
            'total_jobs': len(jobs),
            'unique_skills': len(skill_counts),
            'avg_skills_per_job': len(all_skills) / len(jobs) if jobs else 0,
            'top_skills': dict(skill_counts.most_common(20)),
            'skill_distribution': {
                'high_demand': dict(skill_counts.most_common(10)),
                'medium_demand': dict(list(skill_counts.most_common(50))[10:40]),
                'niche_skills': len(skill_counts) - 40
            }
        }
        
        return stats
    
    def save_enhanced_dataset(self, jobs: List[Dict], output_file: str):
        """Save enhanced dataset to JSON"""
        output_path = self.datasets_dir / output_file
        with open(output_path, 'w') as f:
            json.dump(jobs, f, indent=2, default=str)
        logger.info(f"✓ Saved enhanced dataset to {output_path}")
    
    def save_statistics(self, stats: Dict, output_file: str):
        """Save statistics to JSON"""
        output_path = self.datasets_dir / output_file
        with open(output_path, 'w') as f:
            json.dump(stats, f, indent=2, default=str)
        logger.info(f"✓ Saved statistics to {output_path}")
    
    @staticmethod
    def _get_field(row, field_names: List[str]) -> str:
        """Get field from row by trying multiple column names"""
        for field in field_names:
            if field in row.index and pd.notna(row[field]):
                return str(row[field]).strip()
        return ""
    
    @staticmethod
    def _extract_keywords(text: str) -> List[str]:
        """Extract keywords from text"""
        # Simple keyword extraction
        keywords = []
        words = text.lower().split()
        
        # Look for technical terms
        tech_terms = [
            "api", "database", "cloud", "security", "testing",
            "performance", "scalability", "architecture", "deployment"
        ]
        
        for term in tech_terms:
            if term in text.lower():
                keywords.append(term)
        
        return keywords[:10]
    
    @staticmethod
    def _detect_level(title: str) -> str:
        """Detect job level from title"""
        title_lower = title.lower()
        
        if any(word in title_lower for word in ["senior", "lead", "principal", "manager", "director", "staff"]):
            return "senior"
        elif any(word in title_lower for word in ["junior", "entry", "graduate", "intern", "associate"]):
            return "entry"
        elif any(word in title_lower for word in ["mid", "mid-level"]):
            return "mid"
        else:
            return "junior"
    
    @staticmethod
    def _detect_domain(text: str) -> str:
        """Detect job domain"""
        text_lower = text.lower()
        
        domains = {
            "backend": ["backend", "server", "api", "database", "nodejs", "python"],
            "frontend": ["frontend", "ui", "web", "react", "angular", "vue"],
            "fullstack": ["full stack", "fullstack", "mern", "mean"],
            "data": ["data science", "data engineer", "ml", "ai", "analytics"],
            "devops": ["devops", "cloud", "aws", "azure", "kubernetes", "docker"],
            "mobile": ["mobile", "ios", "android", "flutter", "react native"],
            "finance": ["finance", "trading", "banking", "fintech"],
        }
        
        for domain, keywords in domains.items():
            if any(keyword in text_lower for keyword in keywords):
                return domain
        
        return "general"
    
    @staticmethod
    def _extract_salary(row) -> Dict:
        """Extract salary information"""
        salary_fields = ['salary', 'salary_range', 'salary_min', 'salary_max', 'compensation']
        
        for field in salary_fields:
            if field in row.index and pd.notna(row[field]):
                return {"value": row[field]}
        
        return {"value": None}
    
    def create_skill_learning_paths(self, stats: Dict) -> Dict:
        """Create learning paths based on skill demand"""
        learning_paths = {}
        
        top_skills = list(stats['top_skills'].keys())
        
        paths = {
            "Web Development": ["html", "css", "javascript", "react", "nodejs", "mongodb"],
            "Data Science": ["python", "r", "sql", "pandas", "numpy", "tensorflow", "machine learning"],
            "Cloud & DevOps": ["aws", "docker", "kubernetes", "jenkins", "git", "linux"],
            "Mobile Development": ["swift", "kotlin", "react native", "flutter", "java"],
            "Backend Systems": ["java", "c++", "python", "sql", "microservices", "rest api"],
        }
        
        for path_name, skills in paths.items():
            demand_count = sum(
                stats['top_skills'].get(skill, 0) 
                for skill in skills 
                if skill in stats['top_skills']
            )
            
            learning_paths[path_name] = {
                "skills": skills,
                "demand_score": demand_count,
                "priority": "high" if demand_count > 100 else "medium" if demand_count > 50 else "low"
            }
        
        return learning_paths


def process_all_datasets():
    """Process all available datasets"""
    preprocessor = DatasetPreprocessor()
    
    datasets_dir = Path(settings.datasets_dir)
    
    # Find all CSV files
    csv_files = list(datasets_dir.glob("**/*.csv"))
    
    if not csv_files:
        logger.warning("No CSV files found in datasets directory")
        return
    
    all_enhanced_jobs = []
    combined_stats = {
        'total_jobs': 0,
        'all_skills': Counter(),
        'all_domains': Counter(),
        'all_levels': Counter()
    }
    
    for csv_file in csv_files[:3]:  # Limit to first 3 files
        logger.info(f"\n--- Processing {csv_file.name} ---")
        
        df = preprocessor.load_raw_dataset(str(csv_file))
        if df.empty:
            continue
        
        enhanced = preprocessor.extract_and_enhance_jobs(df)
        all_enhanced_jobs.extend(enhanced)
        
        # Collect statistics
        for job in enhanced:
            combined_stats['all_skills'].update(job.get('skills', []))
            combined_stats['all_domains'][job.get('domain')] += 1
            combined_stats['all_levels'][job.get('level')] += 1
    
    # Save combined dataset
    if all_enhanced_jobs:
        preprocessor.save_enhanced_dataset(
            all_enhanced_jobs,
            "enhanced_jobs_complete.json"
        )
        
        # Generate statistics
        stats = preprocessor.generate_skill_statistics(all_enhanced_jobs)
        preprocessor.save_statistics(stats, "job_dataset_statistics.json")
        
        # Create learning paths
        learning_paths = preprocessor.create_skill_learning_paths(stats)
        preprocessor.save_statistics(learning_paths, "skill_learning_paths.json")
        
        logger.info("\n" + "="*60)
        logger.info(f"✓ Processed {len(all_enhanced_jobs)} total jobs")
        logger.info(f"✓ Found {len(stats['top_skills'])} unique skills")
        logger.info(f"✓ Top skill: {list(stats['top_skills'].keys())[0]}")
        logger.info("="*60)


if __name__ == "__main__":
    process_all_datasets()
