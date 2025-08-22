# ☁️ GCP NBA Analytics Platform

**Complete cloud-powered NBA analytics with ML predictions**

## 🚀 **What This Does**

- **BigQuery**: Cloud data warehouse for NBA statistics
- **ML Pipeline**: Train and deploy Random Forest models
- **Streamlit App**: Interactive analytics and predictions
- **Terraform**: Infrastructure as Code for GCP resources

## ⚡ **Quick Start (3 Steps)**

```bash
# 1. Clone and setup
git clone <your-repo-url>
cd nba_comparison/gcp

# 2. Set your GCP project
export GCP_PROJECT_ID="your-project-id"

# 3. Deploy everything
./deploy.sh
```

## 🏗️ **Architecture**

```
CSV Files → BigQuery → ML Training → Streamlit App
    ↓           ↓         ↓           ↓
Local Data → Cloud DB → ML Models → Web Interface
```

## 🛠️ **Prerequisites**

- GCP Project with billing enabled
- Google Cloud CLI installed
- Python 3.8+ and pip
- Terraform installed

## 📋 **Complete Setup Guide**

### **Step 1: Clone and Setup**
```bash
git clone <your-repo-url>
cd nba_comparison/gcp
```

### **Step 2: Install Dependencies**
```bash
pip install -r requirements.txt
```

### **Step 3: GCP Authentication**
```bash
# Login to GCP
gcloud auth login

# Set your project (replace with your actual project ID)
gcloud config set project YOUR_PROJECT_ID

# Set application default credentials
gcloud auth application-default login
```

### **Step 4: One-Click Deployment**
```bash
# Set your project ID
export GCP_PROJECT_ID="your-project-id"

# Run the automated deployment script
./deploy.sh
```

**That's it!** The script will:
- Deploy all GCP infrastructure with Terraform
- Upload sample NBA data (or use your own if available)
- Install dependencies
- Give you next steps

### **Alternative: Manual Steps**
If you prefer step-by-step control:
```bash
# Set environment variables
export GCP_PROJECT_ID="your-project-id"
export GCP_REGION="us-central1"

# Deploy infrastructure
cd terraform
terraform init
terraform plan
terraform apply
cd ..

# Upload data
python3 upload_data.py

# Run application
cd src
streamlit run app.py
```

## 📁 **Project Structure**

```
gcp/
├── terraform/           # Infrastructure as Code
│   ├── main.tf         # GCP resources
│   └── variables.tf    # Configuration
├── src/                # Application code
│   ├── app.py         # Streamlit app
│   └── ml_service.py  # ML pipeline
├── upload_data.py      # Data migration
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## 🎯 **Features**

### **Data Analytics**
- Real-time BigQuery data loading
- Interactive charts and tables
- Era-based statistical analysis

### **Machine Learning**
- Random Forest era classification
- Model training and evaluation
- Real-time predictions
- Feature engineering (3P_Rate, Pace, ORtg)

### **GCP Integration**
- BigQuery data warehouse
- Cloud Storage for models
- Vertex AI ready for production ML

## 🔧 **Configuration**

### **Environment Variables**
```bash
export GCP_PROJECT_ID="your-project-id"
export GCP_REGION="us-central1"
```

### **Terraform Variables**
Edit `terraform/variables.tf`:
```hcl
variable "project_id" {
  description = "GCP Project ID"
  type        = string
  default     = "your-project-id"  # Change this!
}
```

## 🚨 **Troubleshooting**

### **"Permission Denied"**
```bash
gcloud auth login
gcloud auth application-default login
```

### **"Project Not Found"**
```bash
gcloud config set project YOUR_PROJECT_ID
gcloud config get-value project
```

### **"Dataset Not Found"**
```bash
bq ls
bq mk --dataset YOUR_PROJECT_ID:nba_analytics
```

### **"Import Error"**
```bash
pip install -r requirements.txt
```

## 💰 **Costs**

**Monthly (Development):**
- BigQuery: $5-10 (first 1TB free)
- Cloud Storage: $2-5 (first 5GB free)
- **Total: ~$7-15/month**

**Start with free tier!**

## 🎓 **Learning Outcomes**

This project demonstrates:
- **Cloud Architecture**: GCP service integration
- **ML Engineering**: End-to-end ML pipelines
- **Data Engineering**: ETL and data warehousing
- **DevOps**: Infrastructure as Code with Terraform
- **Full-Stack**: Web applications with ML

## 📚 **Resources**

- [GCP Free Tier](https://cloud.google.com/free)
- [BigQuery Documentation](https://cloud.google.com/bigquery/docs)
- [Vertex AI Guide](https://cloud.google.com/vertex-ai/docs)
- [Terraform GCP Provider](https://registry.terraform.io/providers/hashicorp/google/latest)

## 🤝 **Contributing**

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 **License**

This project is open source and available under the [MIT License](LICENSE).

---

**Built with Google Cloud Platform** | NBA Analytics + ML Platform 🏀☁️🤖 