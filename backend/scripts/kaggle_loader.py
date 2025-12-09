"""
Kaggle Dataset Loader
Downloads and processes datasets from Kaggle for training the NLP models
"""

import os
import json
import pandas as pd
from pathlib import Path
from typing import List, Dict, Optional
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class KaggleDatasetLoader:
    """Load and process Kaggle datasets"""
    
    def __init__(self, datasets_dir: str = "datasets"):
        self.datasets_dir = Path(datasets_dir)
        self.datasets_dir.mkdir(exist_ok=True)
        
        # Try to import kaggle
        try:
            import kaggle
            self.kaggle = kaggle
            self.has_kaggle = True
        except ImportError:
            self.has_kaggle = False
            logger.warning("Kaggle package not installed. Run: pip install kaggle")
    
    def setup_kaggle_credentials(self, username: str, key: str):
        """Setup Kaggle API credentials"""
        kaggle_dir = Path.home() / ".kaggle"
        kaggle_dir.mkdir(exist_ok=True)
        
        kaggle_json = kaggle_dir / "kaggle.json"
        credentials = {"username": username, "key": key}
        
        with open(kaggle_json, 'w') as f:
            json.dump(credentials, f)
        
        # Set proper permissions
        kaggle_json.chmod(0o600)
        logger.info(f"✓ Kaggle credentials saved to {kaggle_json}")
    
    def download_dataset(self, dataset_name: str) -> bool:
        """Download a dataset from Kaggle"""
        if not self.has_kaggle:
            logger.error("Kaggle package required. Install with: pip install kaggle")
            return False
        
        try:
            output_path = self.datasets_dir / dataset_name.split('/')[-1]
            logger.info(f"Downloading {dataset_name}...")
            
            self.kaggle.api.dataset_download_files(
                dataset_name,
                path=output_path,
                unzip=True
            )
            
            logger.info(f"✓ Downloaded to {output_path}")
            return True
        except Exception as e:
            logger.error(f"✗ Failed to download {dataset_name}: {str(e)}")
            return False
    
    def load_job_postings_dataset(self) -> pd.DataFrame:
        """Load and process job postings dataset"""
        datasets = {
            "google_jobs": "jamessyno/job-postings-from-google-fiona",
            "linkedin_jobs": "datadazing/job-postings-from-linkedin",
            "linkedin_jobs_2": "andrewmvd/linkedin-jobs-dataset"
        }
        
        all_jobs = []
        
        for dataset_key, dataset_name in datasets.items():
            dataset_path = self.datasets_dir / dataset_name.split('/')[-1]
            
            if not dataset_path.exists():
                logger.info(f"Dataset {dataset_key} not found. Downloading...")
                if not self.download_dataset(dataset_name):
                    continue
            
            # Load CSV files from dataset
            csv_files = list(dataset_path.glob("*.csv"))
            
            for csv_file in csv_files:
                try:
                    df = pd.read_csv(csv_file)
                    logger.info(f"Loaded {csv_file.name}: {len(df)} records")
                    all_jobs.append(df)
                except Exception as e:
                    logger.warning(f"Failed to load {csv_file.name}: {str(e)}")
        
        if not all_jobs:
            logger.warning("No job datasets loaded")
            return pd.DataFrame()
        
        combined_df = pd.concat(all_jobs, ignore_index=True)
        logger.info(f"✓ Combined dataset: {len(combined_df)} job postings")
        
        return combined_df
    
    def load_resume_dataset(self) -> pd.DataFrame:
        """Load resume dataset if available"""
        # Popular resume datasets on Kaggle
        dataset_name = "jamessyno/resumes-cv-dataset"
        dataset_path = self.datasets_dir / dataset_name.split('/')[-1]
        
        if not dataset_path.exists():
            logger.info("Resume dataset not found. Downloading...")
            if not self.download_dataset(dataset_name):
                logger.warning("Resume dataset not available")
                return pd.DataFrame()
        
        try:
            csv_files = list(dataset_path.glob("*.csv"))
            if csv_files:
                df = pd.read_csv(csv_files[0])
                logger.info(f"✓ Loaded resume dataset: {len(df)} records")
                return df
        except Exception as e:
            logger.warning(f"Failed to load resume dataset: {str(e)}")
        
        return pd.DataFrame()
    
    def process_job_dataset(self, df: pd.DataFrame) -> List[Dict]:
        """Process raw job dataset into standardized format"""
        processed_jobs = []
        
        # Common column mappings
        title_cols = ['job_title', 'title', 'job_name', 'position']
        desc_cols = ['job_description', 'description', 'desc', 'about_the_job']
        company_cols = ['company_name', 'company', 'employer']
        
        for idx, row in df.iterrows():
            try:
                # Extract title
                title = None
                for col in title_cols:
                    if col in df.columns and pd.notna(row.get(col)):
                        title = row[col]
                        break
                
                # Extract description
                description = None
                for col in desc_cols:
                    if col in df.columns and pd.notna(row.get(col)):
                        description = row[col]
                        break
                
                # Extract company
                company = None
                for col in company_cols:
                    if col in df.columns and pd.notna(row.get(col)):
                        company = row[col]
                        break
                
                if not (title and description):
                    continue
                
                processed_jobs.append({
                    'id': f"job_{idx}",
                    'title': str(title),
                    'description': str(description),
                    'company': str(company) if company else "Unknown",
                    'raw_data': row.to_dict()
                })
            
            except Exception as e:
                logger.debug(f"Skipped row {idx}: {str(e)}")
                continue
        
        logger.info(f"✓ Processed {len(processed_jobs)} job postings")
        return processed_jobs
    
    def save_processed_data(self, data: List[Dict], filename: str):
        """Save processed data to JSON"""
        output_file = self.datasets_dir / filename
        with open(output_file, 'w') as f:
            json.dump(data, f, indent=2)
        logger.info(f"✓ Saved processed data to {output_file}")


if __name__ == "__main__":
    # Example usage
    loader = KaggleDatasetLoader()
    
    # Setup Kaggle credentials (if needed)
    # loader.setup_kaggle_credentials("your_username", "your_key")
    
    # Load and process job dataset
    job_df = loader.load_job_postings_dataset()
    if not job_df.empty:
        processed_jobs = loader.process_job_dataset(job_df)
        loader.save_processed_data(processed_jobs, "processed_jobs.json")
