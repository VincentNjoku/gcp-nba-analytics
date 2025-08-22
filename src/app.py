"""
Simple GCP NBA App with ML Predictions
"""
import streamlit as st
import pandas as pd
import numpy as np
import os
from google.cloud import bigquery
from ml_service import MLService

st.set_page_config(page_title="GCP NBA Analytics", layout="wide")

def load_data():
    """Load data from BigQuery"""
    try:
        # Get project ID from environment variable
        project_id = os.getenv('GCP_PROJECT_ID')
        if not project_id:
            st.error("❌ Please set GCP_PROJECT_ID environment variable")
            return None
        
        client = bigquery.Client(project=project_id)
        query = f"SELECT * FROM `{project_id}.nba_analytics.team_stats`"
        df = client.query(query).to_dataframe()
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None

def main():
    st.title("☁️ GCP NBA Analytics with ML")
    
    # Check environment
    project_id = os.getenv('GCP_PROJECT_ID', 'Not Set')
    st.sidebar.info(f"**Project:** {project_id}")
    
    # Load data
    df = load_data()
    
    if df is not None:
        st.success(f"✅ Loaded {len(df)} records from BigQuery")
        
        # Show basic stats
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Records", len(df))
        with col2:
            st.metric("Years", f"{df['Year'].min()}-{df['Year'].max()}")
        with col3:
            st.metric("Data Source", "BigQuery")
        
        # Tabs
        tab1, tab2, tab3 = st.tabs(["📊 Data", "🤖 ML Predictions", "📈 Analytics"])
        
        with tab1:
            st.header("📊 NBA Data from BigQuery")
            
            # Show data
            st.subheader("Team Statistics")
            st.dataframe(df.head(20))
            
            # Improved bar chart
            st.subheader("Points by Era")
            era_avg = df.groupby('Era')['PTS'].mean().round(1)
            
            # Create a cleaner chart with better styling
            chart_data = pd.DataFrame({
                'Era': era_avg.index,
                'Avg Points': era_avg.values
            })
            
            # Use st.bar_chart with better configuration
            st.bar_chart(
                chart_data.set_index('Era'),
                height=300,  # Smaller height
                use_container_width=True
            )
            
            # Add a clean data table below the chart
            st.caption("📊 Average points per game by era")
            st.dataframe(
                chart_data.style.format({'Avg Points': '{:.1f}'}),
                hide_index=True,
                use_container_width=True
            )
            
            # Era distribution
            st.subheader("Teams by Era")
            era_counts = df['Era'].value_counts()
            st.bar_chart(era_counts, height=300)
        
        with tab2:
            st.header("🤖 ML Era Predictions")
            
            # Initialize ML service
            ml_service = MLService()
            
            # Model training section
            st.subheader("Train ML Model")
            if st.button("🚀 Train New Model"):
                with st.spinner("Training model..."):
                    accuracy = ml_service.train_model(df)
                    if accuracy:
                        st.success(f"✅ Model trained successfully! Accuracy: {accuracy:.3f}")
                        # Save the model
                        ml_service.save_model()
                    else:
                        st.error("❌ Model training failed")
            
            # Prediction section
            st.subheader("Predict NBA Era")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Enter Team Stats:**")
                pts = st.number_input("Points per Game:", value=105.0, min_value=80.0, max_value=130.0)
                fga = st.number_input("Field Goal Attempts:", value=87.0, min_value=70.0, max_value=110.0)
                three_pa = st.number_input("3-Point Attempts:", value=20.0, min_value=5.0, max_value=45.0)
                three_pct = st.number_input("3-Point %:", value=0.35, min_value=0.20, max_value=0.45, step=0.01)
                ast = st.number_input("Assists:", value=24.0, min_value=15.0, max_value=35.0)
                tov = st.number_input("Turnovers:", value=15.0, min_value=10.0, max_value=25.0)
                
                if st.button("🔮 Predict Era"):
                    try:
                        # Calculate derived stats
                        three_rate = three_pa / fga if fga > 0 else 0
                        pace = fga + 0.44 * (pts * 0.2) + tov
                        ortg = pts / pace if pace > 0 else 0
                        
                        team_stats = {
                            'PTS': pts, 'FGA': fga, '3PA': three_pa, '3P%': three_pct,
                            'AST': ast, 'TOV': tov, '3P_Rate': three_rate, 'Pace': pace, 'ORtg': ortg
                        }
                        
                        # Make prediction
                        result = ml_service.predict_era(team_stats)
                        
                        # Display results
                        st.success(f"**Prediction: {result['era']}**")
                        st.info(f"**Confidence:** {result['confidence']:.1%}")
                        
                        # Show calculated stats
                        st.subheader("Calculated Stats")
                        col_a, col_b, col_c = st.columns(3)
                        with col_a:
                            st.metric("3P Rate", f"{three_rate:.1%}")
                        with col_b:
                            st.metric("Pace", f"{pace:.1f}")
                        with col_c:
                            st.metric("ORtg", f"{ortg:.3f}")
                            
                    except Exception as e:
                        st.error(f"❌ Prediction failed: {e}")
            
            with col2:
                st.write("**Sample Teams by Era:**")
                for era in df['Era'].unique()[:3]:
                    sample = df[df['Era'] == era].iloc[0]
                    with st.expander(f"🏀 {era}"):
                        st.write(f"**Team:** {sample['Team']} ({sample['Year']})")
                        st.write(f"**PTS:** {sample['PTS']:.1f}")
                        st.write(f"**3PA:** {sample['3PA']:.1f}")
                        st.write(f"**AST:** {sample['AST']:.1f}")
                        st.write(f"**Pace:** {sample['Pace']:.1f}")
        
        with tab3:
            st.header("📈 Advanced Analytics")
            
            # Era comparison
            st.subheader("Era Comparison")
            era_stats = df.groupby('Era')[['PTS', '3PA', '3P_Rate', 'Pace', 'ORtg']].mean().round(2)
            st.dataframe(era_stats, use_container_width=True)
            
            # Correlation heatmap
            st.subheader("Feature Correlations")
            numeric_cols = ['PTS', 'FGA', '3PA', '3P%', 'AST', 'TOV', '3P_Rate', 'Pace', 'ORtg']
            correlation = df[numeric_cols].corr()
            st.dataframe(correlation.round(3), use_container_width=True)
            
    else:
        st.error("❌ No data available")

if __name__ == "__main__":
    main() 