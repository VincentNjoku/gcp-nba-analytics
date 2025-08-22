# Simple GCP NBA Analytics Setup
terraform {
  required_version = ">= 1.0"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 4.0"
    }
  }
}

# Configure Google Provider
provider "google" {
  project = var.project_id
  region  = var.region
}

# Create BigQuery Dataset
resource "google_bigquery_dataset" "nba_analytics" {
  dataset_id  = "nba_analytics"
  description = "NBA team statistics and analytics"
  location    = var.region
}

# Create Cloud Storage Bucket with unique name
resource "google_storage_bucket" "nba_data" {
  name          = "${var.project_id}-nba-data"
  location      = var.region
  force_destroy = true
  
  uniform_bucket_level_access = true
}

# Enable required APIs
resource "google_project_service" "bigquery" {
  service = "bigquery.googleapis.com"
}

resource "google_project_service" "storage" {
  service = "storage.googleapis.com"
}

resource "google_project_service" "aiplatform" {
  service = "aiplatform.googleapis.com"
} 