"""
Simple NBA Data Upload to BigQuery
"""
import os
import pandas as pd
from google.cloud import bigquery

def create_sample_data():
    """Create sample NBA data if no CSV files exist"""
    print("📝 Creating sample NBA data...")
    
    # Sample team stats (minimal but realistic)
    sample_stats = {
        'Team': ['Lakers', 'Celtics', 'Warriors', 'Bulls', 'Heat'],
        'Season': [2024, 2024, 2024, 2024, 2024],
        'Wins': [45, 42, 38, 35, 40],
        'Losses': [37, 40, 44, 47, 42],
        'Points_Per_Game': [115.2, 112.8, 118.5, 108.9, 113.1],
        'Points_Allowed': [112.1, 110.5, 116.8, 111.2, 111.8],
        '3P_Rate': [0.35, 0.38, 0.42, 0.32, 0.36],
        'Pace': [98.5, 97.2, 102.1, 95.8, 99.2],
        'ORtg': [112.3, 110.8, 115.6, 108.2, 111.9]
    }
    
    sample_archetypes = {
        'Team': ['Lakers', 'Celtics', 'Warriors', 'Bulls', 'Heat'],
        'Season': [2024, 2024, 2024, 2024, 2024],
        'Era': ['Modern', 'Modern', 'Modern', 'Modern', 'Modern'],
        'Archetype': ['Balanced', 'Defensive', 'Offensive', 'Defensive', 'Balanced']
    }
    
    return pd.DataFrame(sample_stats), pd.DataFrame(sample_archetypes)

def upload_csv_to_bigquery(csv_file, table_name, project_id, fallback_data=None):
    """Upload a CSV file to BigQuery with fallback to sample data"""
    try:
        # Try to read CSV first
        if os.path.exists(csv_file):
            print(f"📖 Reading {csv_file}...")
            df = pd.read_csv(csv_file)
            print(f"📊 Loaded {len(df)} rows from CSV")
        elif fallback_data is not None:
            print(f"📝 Using sample data for {table_name}...")
            df = fallback_data
            print(f"📊 Using {len(df)} sample rows")
        else:
            print(f"❌ No data found for {table_name}")
            return False
        
        # Create BigQuery client
        client = bigquery.Client(project=project_id)
        
        # Upload to BigQuery
        table_id = f"{project_id}.nba_analytics.{table_name}"
        print(f"📤 Uploading to {table_id}...")
        
        job_config = bigquery.LoadJobConfig(
            write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
            autodetect=True
        )
        
        job = client.load_table_from_dataframe(
            df, table_id, job_config=job_config
        )
        job.result()
        
        print(f"✅ Successfully uploaded {len(df)} rows to {table_name}")
        return True
        
    except Exception as e:
        print(f"❌ Failed to upload {table_name}: {e}")
        return False

def main():
    """Main function"""
    # Get project ID from environment variable
    project_id = os.getenv('GCP_PROJECT_ID')
    if not project_id:
        print("❌ Please set GCP_PROJECT_ID environment variable")
        print("Run: export GCP_PROJECT_ID='your-project-id'")
        return
    
    print("🚀 NBA Data Upload to BigQuery")
    print("=" * 40)
    
    # Check if we have real data or need to create sample data
    csv_files_exist = (
        os.path.exists("../data/cleaned_stats.csv") and 
        os.path.exists("../data/teams_with_archetypes.csv")
    )
    
    if not csv_files_exist:
        print("📝 No CSV files found. Creating sample data for demonstration...")
        print("💡 To use your own NBA data, place CSV files in the ../data/ directory")
        sample_stats, sample_archetypes = create_sample_data()
    else:
        sample_stats = sample_archetypes = None
    
    # Upload team stats
    upload_csv_to_bigquery(
        "../data/cleaned_stats.csv", 
        "team_stats", 
        project_id, 
        fallback_data=sample_stats
    )
    
    # Upload archetypes
    upload_csv_to_bigquery(
        "../data/teams_with_archetypes.csv", 
        "team_archetypes", 
        project_id, 
        fallback_data=sample_archetypes
    )
    
    print("\n🎉 Upload complete!")
    if not csv_files_exist:
        print("\n💡 This demo used sample data. For real NBA analysis:")
        print("   1. Get NBA stats from basketball-reference.com")
        print("   2. Clean and format as CSV")
        print("   3. Place in ../data/ directory")
        print("   4. Re-run this script")

if __name__ == "__main__":
    main() 