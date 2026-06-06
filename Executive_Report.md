# 🎬 DVD Rental Warehouse Analytics: Infrastructure & Executive Insights Report
**Date:** June 2026  
**Author:** Data Engineering & Analytics Lead  
**Context:** Comprehensive Final Examination Deliverable  

---

## 📌 1. Project Architecture & Infrastructure Overview
This project establishes a scalable, production-grade business intelligence data architecture by decoupling local development from underlying database storage layers using containerization tools.

```mermaid
graph TD
    A[dvdrental.tar Backup File] -->|pg_restore Engine| B(PostgreSQL Docker Container)
    B -->|Live Network Port 5432| C[1_setup_validate.py]
    B -->|Live Network Port 5432| D[2_data_exploration.py]
    B -->|Live Network Port 5432| E[3_data_relationships.py]
    B -->|Live Network Port 5432| F[4_analysis.py]
    B -->|Live Network Port 5432| G[5_dashboard.py / Streamlit Frontend]
    C & D & E & F -->|Data Extraction| H[exports/tables/ .csv]
    C & D & E & F -->|Visualization Engine| I[exports/plots/ .png]
    H & I -->|Pre-rendered Assets Layer| G