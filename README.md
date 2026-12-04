# NetScope
### An Interactive Network Analysis & Research Platform

**NetScope** is a Python-based platform for exploring, analysing, and experimenting with complex networks. It provides interactive tools to investigate network structures, identify communities, study node importance, predict missing connections, simulate information diffusion, and evaluate network resilience.

**Live Demo:** https://netscope-research.streamlit.app/  
**GitHub Repository:** https://github.com/anokhiverse/NetScope

---

## Overview

Networks are used to represent relationships between people, organisations, systems, and many other interconnected entities.

NetScope makes network analysis more accessible through an interactive dashboard that combines graph algorithms, statistical analysis, and visual exploration.

Users can analyse the built-in Zachary Karate Club network or upload their own network datasets in CSV format.

## Features

| Module | Description |
|---|---|
| Overview | Explore network statistics and structural properties |
| Communities | Detect and visualise network communities |
| Node Explorer | Investigate individual nodes and their neighbours |
| Link Prediction | Rank potential missing connections |
| Experiments | Evaluate link prediction using ROC-AUC and Precision@10 |
| Diffusion Lab | Simulate information spread using the Independent Cascade model |
| Resilience Lab | Compare targeted node removal with random failures |
| Bridge Detection | Identify articulation points and high edge-betweenness connections |
| Node Intelligence | Examine node-level structural information |
| Anomaly Detection | Explore unusual network structures |
| Motif & Clique Analysis | Investigate triangles and clique structures |
| Shortest Path | Find and visualise shortest routes between nodes |
| Network Benchmarking | Compare two networks using structural metrics |

## Technology Stack

- **Python** — Core programming language
- **Streamlit** — Interactive web application
- **NetworkX** — Graph construction and network algorithms
- **Pandas** — Data processing and analysis
- **Matplotlib** — Network visualisation
- **Scikit-learn** — Machine learning utilities and analytical support

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/anokhiverse/NetScope.git
cd NetScope
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the application

```bash
streamlit run app.py
```

The application will open in your local browser.

## Uploading Your Own Dataset

NetScope supports CSV edge-list uploads.

Your CSV file should contain two columns:

```csv
Source,Target
Alice,Bob
Alice,Charlie
Bob,David
Charlie,David
```

Each row represents a connection between two nodes.

The application validates uploaded data and constructs a network for analysis.

### Sample Dataset

Want to try NetScope without creating your own dataset?

[**Download the sample network CSV**](sample_network.csv)

Upload this file through the Dataset Configuration panel to explore a sample social network containing 9 nodes and 12 connections.

## Analytical Methods

NetScope incorporates several network analysis techniques, including:

- Degree, betweenness, and closeness centrality
- Greedy modularity community detection
- Common Neighbours, Jaccard Similarity, and Adamic–Adar link prediction
- Independent Cascade diffusion simulation
- Targeted and random node-removal experiments
- Articulation point and edge-betweenness analysis
- Shortest-path algorithms
- Network density, clustering coefficient, and connected-component analysis

## Research Applications

NetScope can serve as an exploratory environment for studying:

- Social network structures
- Community formation
- Information diffusion
- Network connectivity and resilience
- Missing-link prediction
- Structural importance of nodes and edges

## Limitations

NetScope is an educational and exploratory research prototype. Its simulations use simplified assumptions, and results depend on the selected dataset, graph structure, and algorithm parameters. They should not automatically be interpreted as predictions of real-world behaviour.

## Project Status

Actively developed as an independent computer science project exploring graph theory, network science, and applied network analysis.

## Author

**Anokhi Kanade**  
Computer Engineering Student

[GitHub](https://github.com/anokhiverse)

---

*Built with Python, Streamlit, and NetworkX.*
