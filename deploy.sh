#!/bin/bash

# GCP NBA Analytics Platform Deployment Script
# This script demonstrates DevOps automation skills

set -e

echo "🚀 Deploying GCP NBA Analytics Platform..."
echo ""

# Check prerequisites
echo "📋 Checking prerequisites..."
command -v gcloud >/dev/null 2>&1 || { echo "❌ gcloud CLI not found. Please install Google Cloud CLI."; exit 1; }
command -v terraform >/dev/null 2>&1 || { echo "❌ Terraform not found. Please install Terraform."; exit 1; }
command -v python3 >/dev/null 2>&1 || { echo "❌ Python3 not found. Please install Python 3.8+."; exit 1; }

# Set project
PROJECT_ID=${GCP_PROJECT_ID:-$(gcloud config get-value project)}
if [ -z "$PROJECT_ID" ]; then
    echo "❌ No GCP project set. Please run: gcloud config set project YOUR_PROJECT_ID"
    exit 1
fi

echo "✅ Using GCP Project: $PROJECT_ID"
echo ""

# Check if user has NBA data
if [ -f "../data/cleaned_stats.csv" ] && [ -f "../data/teams_with_archetypes.csv" ]; then
    echo "📊 Found NBA data files - will use real data"
else
    echo "📝 No NBA data found - will create sample data for demo"
    echo "💡 To use real NBA data, place CSV files in ../data/ directory"
fi
echo ""

# Deploy infrastructure
echo "🏗️ Deploying infrastructure with Terraform..."
cd terraform
terraform init
terraform plan -var="project_id=$PROJECT_ID" -out=tfplan
terraform apply tfplan
cd ..

# Upload data
echo "📊 Uploading data to BigQuery..."
python3 upload_data.py

# Install dependencies
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt

echo ""
echo "✅ Deployment complete!"
echo ""
echo "🌐 Next steps:"
echo "   1. Run the app: cd src && streamlit run app.py"
echo "   2. View BigQuery: https://console.cloud.google.com/bigquery?project=$PROJECT_ID"
echo "   3. Access Cloud Storage: https://console.cloud.google.com/storage/browser?project=$PROJECT_ID"
echo ""
echo "🎯 This demonstrates:"
echo "   • GCP Infrastructure as Code (Terraform)"
echo "   • BigQuery Data Warehouse"
echo "   • ML Pipeline with Python"
echo "   • Streamlit Web Application"
echo "   • DevOps Automation" 