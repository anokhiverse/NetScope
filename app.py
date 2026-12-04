import io
import random
import math
import time

import streamlit as st
import networkx as nx
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from itertools import combinations

# =====================================================
# NETSCOPE 2.0
# Social Network Analysis & Link Prediction Research Lab
# =====================================================

st.set_page_config(
    page_title="NetScope | Research Lab",
    page_icon="🔗",
    layout="wide"
)

# ---------------- DESIGN ----------------


# ---------------- NETSCOPE PROFESSIONAL THEME ----------------

st.markdown("""
<style>

/* ==========================================
   NETSCOPE — PREMIUM DARK UI
   ========================================== */

:root {
    --bg: #080F1D;
    --surface: #111D30;
    --card: #15243A;
    --card-hover: #1B2E48;
    --border: #293D59;
    --text: #F1F5F9;
    --muted: #9BAEC5;
    --cyan: #22D3EE;
    --violet: #A78BFA;
    --teal: #34D399;
    --amber: #FBBF24;
}

/* Main background */
.stApp,
[data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--text) !important;
}

[data-testid="stHeader"] {
    background: rgba(8, 15, 29, 0.92) !important;
}

.block-container {
    max-width: 1550px !important;
    padding: 2rem 2.5rem 4rem !important;
}

/* Typography */
html, body, [class*="css"] {
    font-family: "Inter", "Segoe UI", sans-serif !important;
}

h1 {
    color: #F8FAFC !important;
    font-size: 2.8rem !important;
    font-weight: 800 !important;
    letter-spacing: -1.5px !important;
}

h2 {
    color: #F1F5F9 !important;
    font-size: 1.8rem !important;
    font-weight: 750 !important;
    letter-spacing: -0.6px !important;
}

h3 {
    color: #E2E8F0 !important;
    font-size: 1.25rem !important;
    font-weight: 700 !important;
}

p, li, label {
    color: #C5D2E2 !important;
    line-height: 1.7 !important;
}

[data-testid="stCaptionContainer"] {
    color: var(--muted) !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0E192B !important;
    border-right: 1px solid var(--border) !important;
}

[data-testid="stSidebar"] > div:first-child {
    background: #0E192B !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #F8FAFC !important;
}

[data-testid="stSidebar"] label {
    color: #CBD5E1 !important;
}

/* Navigation tabs — polished horizontal scroll */
[data-testid="stTabs"] [data-baseweb="tab-list"] {
    gap: 7px !important;
    background: #101C2F !important;
    border: 1px solid var(--border) !important;
    border-radius: 13px !important;
    padding: 9px !important;
    overflow-x: auto !important;
    scrollbar-width: thin;
    scrollbar-color: #38516F #101C2F;
}

[data-testid="stTabs"] button[data-baseweb="tab"] {
    flex-shrink: 0 !important;
    background: transparent !important;
    color: #9BAEC5 !important;
    border: 1px solid transparent !important;
    border-radius: 9px !important;
    padding: 11px 15px !important;
    font-size: 0.88rem !important;
    font-weight: 650 !important;
    white-space: nowrap !important;
}

[data-testid="stTabs"] button[data-baseweb="tab"]:hover {
    background: #1B2E48 !important;
    color: var(--cyan) !important;
}

[data-testid="stTabs"] button[data-baseweb="tab"][aria-selected="true"] {
    background: #123447 !important;
    color: var(--cyan) !important;
    border: 1px solid #1A7184 !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #192B43, #111D30) !important;
    border: 1px solid #304663 !important;
    border-radius: 16px !important;
    padding: 22px !important;
    box-shadow: 0 8px 24px rgba(0,0,0,0.16) !important;
    transition: all 0.2s ease !important;
}

[data-testid="stMetric"]:hover {
    border-color: var(--cyan) !important;
    transform: translateY(-3px);
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #AFC0D5 !important;
    font-size: 0.85rem !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div,
[data-testid="stMetricValue"] p {
    color: #F8FAFC !important;
    font-size: 2rem !important;
    font-weight: 800 !important;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(135deg, #0891B2, #0E7490) !important;
    color: white !important;
    border: 1px solid #22D3EE !important;
    border-radius: 10px !important;
    padding: 0.58rem 1.2rem !important;
    font-weight: 700 !important;
    transition: all 0.2s ease !important;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #155E75 !important;
    border-color: #67E8F9 !important;
    transform: translateY(-2px);
}

/* Inputs and dropdowns */
[data-baseweb="select"] > div {
    background: #15243A !important;
    border: 1px solid #38516F !important;
    border-radius: 10px !important;
}

[data-baseweb="select"] * {
    color: #F1F5F9 !important;
}

input, textarea {
    background: #15243A !important;
    color: #F8FAFC !important;
    border-color: #38516F !important;
    border-radius: 9px !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: #122037 !important;
    border: 1px dashed #3B6585 !important;
    border-radius: 14px !important;
    padding: 12px !important;
}

/* Data tables */
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    overflow: hidden !important;
}

/* Expanders */
[data-testid="stExpander"] {
    background: #111F33 !important;
    border: 1px solid var(--border) !important;
    border-radius: 13px !important;
}

[data-testid="stExpander"] summary {
    color: #E2E8F0 !important;
    font-weight: 650 !important;
}

/* Alerts */
[data-testid="stAlert"] {
    background: #14243A !important;
    border: 1px solid #344B68 !important;
    border-radius: 12px !important;
}

[data-testid="stAlert"] p {
    color: #E2E8F0 !important;
}

/* Charts and plot containers */
[data-testid="stImage"],
[data-testid="stPlotlyChart"],
[data-testid="stPyplot"] {
    border-radius: 14px !important;
}

/* Sliders and checkboxes */
[data-testid="stSlider"] label,
[data-testid="stCheckbox"] label {
    color: #CBD5E1 !important;
}

/* Dividers */
hr {
    border-color: #293D59 !important;
    margin: 1.5rem 0 !important;
}

/* Footer */
.netscope-footer {
    text-align: center;
    color: #8194AD;
    font-size: 0.85rem;
    padding: 25px;
    border-top: 1px solid var(--border);
}

/* Responsive layout */
@media (max-width: 768px) {
    .block-container {
        padding: 1.2rem 1rem 2rem !important;
    }

    h1 {
        font-size: 2.1rem !important;
    }

    [data-testid="stMetric"] {
        padding: 14px !important;
    }
}
  



</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------


st.markdown("""
<div style="padding: 10px 0 22px 0;">
    <div style="display:flex; align-items:center; gap:14px;">
        <span style="font-size:38px;">🔗</span>
        <span style="font-size:46px; font-weight:800;
        color:#F8FAFC; letter-spacing:-1.5px;">
            NetScope
        </span>
        <span style="background:#123447; color:#67E8F9;
        padding:5px 11px; border-radius:20px;
        font-size:11px; font-weight:700;">
            RESEARCH LAB
        </span>
    </div>
    <div style="font-size:22px; font-weight:600;
    color:#CBD5E1; margin-top:12px;">
        Social Network Intelligence & Link Prediction
    </div>
    <div style="font-size:14px; color:#94A3B8;
    margin-top:7px;">
        Discover relationships, analyse communities and
        investigate network behaviour through graph science.
    </div>
</div>
""", unsafe_allow_html=True)

st.divider()

st.markdown(
    '<p class="small-muted">An experimental platform for exploring '
    'network structure, community formation and missing-link prediction.</p>',
    unsafe_allow_html=True
)

st.divider()


# ---------------- DATA & DATASET UPLOAD ----------------

@st.cache_data
def load_network():
    graph = nx.karate_club_graph()
    return nx.convert_node_labels_to_integers(
        graph, first_label=1
    )


@st.cache_data
def load_uploaded_network(file_bytes):
    df = pd.read_csv(io.BytesIO(file_bytes))

    column_lookup = {
        str(col).strip().lower(): col
        for col in df.columns
    }

    source_aliases = ["source", "from", "node1", "user1"]
    target_aliases = ["target", "to", "node2", "user2"]

    source_col = next(
        (column_lookup[c] for c in source_aliases
         if c in column_lookup), None
    )

    target_col = next(
        (column_lookup[c] for c in target_aliases
         if c in column_lookup), None
    )

    if source_col is None or target_col is None:
        raise ValueError(
            "CSV needs Source and Target columns."
        )

    edges = df[[source_col, target_col]].dropna().copy()

    edges[source_col] = edges[source_col].astype(str).str.strip()
    edges[target_col] = edges[target_col].astype(str).str.strip()

    edges = edges[
        (edges[source_col] != "") &
        (edges[target_col] != "")
    ]

    graph = nx.from_pandas_edgelist(
        edges,
        source=source_col,
        target=target_col
    )

    graph.remove_edges_from(nx.selfloop_edges(graph))

    if graph.number_of_nodes() < 2 or graph.number_of_edges() == 0:
        raise ValueError("Dataset must contain at least one valid connection.")

    return graph


st.markdown("### Dataset configuration")

with st.expander("Upload and analyse your own network", expanded=False):

    st.write(
        "Upload a CSV edge list. Each row represents "
        "a relationship between two nodes."
    )

    st.code(
        "Source,Target\nAlice,Bob\nAlice,Charlie\nBob,David",
        language="csv"
    )

    uploaded_file = st.file_uploader(
        "Choose network CSV",
        type=["csv"],
        key="network_csv"
    )

    if uploaded_file is not None:
        try:
            G = load_uploaded_network(uploaded_file.getvalue())
            dataset_name = uploaded_file.name
            st.success("Custom network loaded successfully.")

        except Exception as error:
            st.error(f"Could not load dataset: {error}")
            G = load_network()
            dataset_name = "Zachary Karate Club (fallback)"
    else:
        G = load_network()
        dataset_name = "Zachary Karate Club"


# ---------------- AUTOMATIC NETWORK ANALYSIS ----------------

communities = list(
    nx.community.greedy_modularity_communities(G)
)

community_map = {}

for index, group in enumerate(communities):
    for node in group:
        community_map[node] = index

modularity = (
    nx.community.modularity(G, communities)
    if G.number_of_edges() > 0 else 0
)

degree = nx.degree_centrality(G)
betweenness = nx.betweenness_centrality(G)
closeness = nx.closeness_centrality(G)

# ---------------- SIDEBAR ----------------

# ---------------- SIDEBAR ----------------

st.sidebar.title("🔗 NetScope")
st.sidebar.caption("NETWORK RESEARCH PLATFORM")
st.sidebar.divider()

st.sidebar.markdown("### NAVIGATION")

active_page = st.sidebar.radio(
    "Select Research Module",
    [
        "Overview",
        "Communities",
        "Node Explorer",
        "Link Prediction",
        "Experiments",
        "Diffusion Lab",
        "Resilience Lab",
        "Bridge Detection",
        "Node Intelligence",
        "Anomaly Detection",
        "Motif & Clique Analysis",
        "Shortest Path",
        "Network Benchmarking"
    ],
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.title("Research Controls")

st.sidebar.markdown("### Network settings")

show_labels = st.sidebar.checkbox(
    "Show node labels", value=True
)

node_size_metric = st.sidebar.selectbox(
    "Node size represents",
    ["Degree Centrality", "Betweenness Centrality",
     "Closeness Centrality"]
)

centrality_options = {
    "Degree Centrality": degree,
    "Betweenness Centrality": betweenness,
    "Closeness Centrality": closeness
}

selected_centrality = centrality_options[node_size_metric]

st.sidebar.divider()

st.sidebar.markdown("### Dataset information")
st.sidebar.write(f"**Dataset:** {dataset_name}")
st.sidebar.write("**Type:** Undirected social network")
st.sidebar.write(f"**Nodes:** {G.number_of_nodes()}")
st.sidebar.write(f"**Edges:** {G.number_of_edges()}")
# ---------------- GRAPH DRAWING ----------------


def draw_network(graph, color_map, size_map,
                 labels=True, highlight=None,
                 highlight_nodes=None, highlight_edges=None):

    fig, ax = plt.subplots(figsize=(11, 7))
    fig.patch.set_facecolor("#0B1120")
    ax.set_facecolor("#0B1120")

    positions = nx.spring_layout(
        graph, seed=42, k=0.75
    )

    nodes = list(graph.nodes())

    node_colors = [
        color_map.get(node, 0)
        for node in nodes
    ]

    node_sizes = [
        250 + 1800 * size_map.get(node, 0)
        for node in nodes
    ]

    # Preserve existing single-node highlighting
    if highlight is not None:
        node_sizes = [
            1300 if node == highlight else size
            for node, size in zip(nodes, node_sizes)
        ]

    # Draw normal network edges
    nx.draw_networkx_edges(
        graph,
        positions,
        ax=ax,
        edge_color="#52647E",
        alpha=0.40,
        width=1.3
    )

    # Highlight selected edges
    if highlight_edges:

        selected_edges = [
            (u, v) for u, v in graph.edges()
            if frozenset((u, v)) in {
                frozenset(edge) for edge in highlight_edges
            }
        ]

        nx.draw_networkx_edges(
            graph,
            positions,
            ax=ax,
            edgelist=selected_edges,
            edge_color="#FBBF24",
            width=4,
            alpha=1
        )

    # Draw all nodes
    nx.draw_networkx_nodes(
        graph,
        positions,
        ax=ax,
        node_color=node_colors,
        cmap=ListedColormap([
            "#22D3EE",
            "#8B5CF6",
            "#14B8A6",
            "#F59E0B",
            "#F472B6"
        ]),
        node_size=node_sizes,
        alpha=0.95
    )

    # Highlight selected triangle/clique nodes
    if highlight_nodes:

        selected_nodes = [
            node for node in highlight_nodes
            if node in graph
        ]

        nx.draw_networkx_nodes(
            graph,
            positions,
            ax=ax,
            nodelist=selected_nodes,
            node_color="#FBBF24",
            node_size=1100,
            edgecolors="white",
            linewidths=2.5,
            alpha=1
        )

    # Draw labels
    if labels:
        nx.draw_networkx_labels(
            graph,
            positions,
            ax=ax,
            font_size=9,
            font_color="white",
            font_weight="bold"
        )

    ax.axis("off")
    plt.tight_layout()

    return fig


# ---------------- LINK PREDICTION ----------------

def prediction_score(graph, u, v, method):

    common = set(graph.neighbors(u)) & set(graph.neighbors(v))

    if method == "Common Neighbours":
        return len(common)

    if method == "Jaccard Similarity":
        union = set(graph.neighbors(u)) | set(graph.neighbors(v))
        return len(common) / len(union) if union else 0

    if method == "Adamic-Adar":
        return sum(
            1 / math.log(graph.degree(w))
            for w in common
            if graph.degree(w) > 1
        )

    return 0


def rank_missing_links(graph, method):
    candidates = []

    for u, v in nx.non_edges(graph):
        score = prediction_score(graph, u, v, method)

        if score > 0:
            candidates.append({
                "Node A": u,
                "Node B": v,
                "Score": score
            })

    return pd.DataFrame(candidates).sort_values(
        "Score", ascending=False
    ) if candidates else pd.DataFrame(
        columns=["Node A", "Node B", "Score"]
    )


# ---------------- EXPERIMENT ----------------

def evaluate_auc(positive_scores, negative_scores):
    if not positive_scores or not negative_scores:
        return None

    wins = 0
    ties = 0

    for positive in positive_scores:
        for negative in negative_scores:
            if positive > negative:
                wins += 1
            elif positive == negative:
                ties += 1

    return (wins + 0.5 * ties) / (
        len(positive_scores) * len(negative_scores)
    )


def run_experiment(method, seed=42):

    rng = random.Random(seed)

    edges = list(G.edges())
    shuffled = edges.copy()
    rng.shuffle(shuffled)

    test_count = max(1, int(len(edges) * 0.20))

    test_positive = shuffled[:test_count]
    train_edges = shuffled[test_count:]

    train_graph = nx.Graph()
    train_graph.add_nodes_from(G.nodes())
    train_graph.add_edges_from(train_edges)

    negative_candidates = list(nx.non_edges(G))

    test_negative = rng.sample(
        negative_candidates,
        min(test_count, len(negative_candidates))
    )

    positive_scores = [
        prediction_score(train_graph, u, v, method)
        for u, v in test_positive
    ]

    negative_scores = [
        prediction_score(train_graph, u, v, method)
        for u, v in test_negative
    ]

    auc = evaluate_auc(positive_scores, negative_scores)

    all_test = [
        (score, 1) for score in positive_scores
    ] + [
        (score, 0) for score in negative_scores
    ]

    all_test.sort(key=lambda item: item[0], reverse=True)

    k = min(10, len(all_test))
    precision_at_k = (
        sum(label for _, label in all_test[:k]) / k
        if k else 0
    )

    return {
        "Method": method,
        "ROC-AUC": auc,
        "Precision@10": precision_at_k,
        "Positive Test Edges": len(test_positive),
        "Negative Test Edges": len(test_negative)
    }


# =====================================================
# NETSCOPE 3.0: RESEARCH FUNCTIONS
# =====================================================

def simulate_diffusion(graph, seeds, probability, random_seed):
    """Independent Cascade diffusion simulation."""

    rng = random.Random(random_seed)
    active = set(seeds)
    newly_active = set(seeds)
    rounds = 0

    while newly_active:
        next_active = set()

        for node in newly_active:
            for neighbour in graph.neighbors(node):
                if neighbour not in active:
                    if rng.random() < probability:
                        next_active.add(neighbour)

        active.update(next_active)
        newly_active = next_active
        rounds += 1

    return len(active), rounds


def diffusion_experiment(graph, seeds, probability,
                         repetitions=100):

    outcomes = []

    for trial in range(repetitions):
        reached, rounds = simulate_diffusion(
            graph, seeds, probability, trial
        )
        outcomes.append({
            "Reached Nodes": reached,
            "Rounds": rounds
        })

    df = pd.DataFrame(outcomes)

    return {
        "mean": df["Reached Nodes"].mean(),
        "std": df["Reached Nodes"].std(),
        "min": df["Reached Nodes"].min(),
        "max": df["Reached Nodes"].max(),
        "results": df
    }


def resilience_experiment(graph, repetitions=30):
    """Compare targeted and random node removal."""

    nodes = list(graph.nodes())
    total = len(nodes)

    fractions = [i / 10 for i in range(9)]

    # Targeted attack: remove highest-degree nodes first
    degree_order = sorted(
        nodes,
        key=lambda n: graph.degree(n),
        reverse=True
    )

    targeted_results = []

    for fraction in fractions:
        count = int(fraction * total)
        removed = set(degree_order[:count])

        remaining = graph.subgraph(
            set(nodes) - removed
        ).copy()

        if remaining.number_of_nodes() == 0:
            score = 0
        else:
            largest = max(
                nx.connected_components(remaining),
                key=len
            )
            score = len(largest) / total

        targeted_results.append(score)

    # Random failure: average over repeated random orders
    random_results = []

    for fraction in fractions:
        count = int(fraction * total)
        trial_scores = []

        for seed in range(repetitions):
            rng = random.Random(seed)
            shuffled = nodes.copy()
            rng.shuffle(shuffled)

            removed = set(shuffled[:count])

            remaining = graph.subgraph(
                set(nodes) - removed
            ).copy()

            if remaining.number_of_nodes() == 0:
                score = 0
            else:
                largest = max(
                    nx.connected_components(remaining),
                    key=len
                )
                score = len(largest) / total

            trial_scores.append(score)

        random_results.append(
            sum(trial_scores) / len(trial_scores)
        )

    return fractions, targeted_results, random_results


def find_bridge_nodes(graph):
    """Identify articulation points and important bridge edges."""

    articulation = list(
        nx.articulation_points(graph)
    )

    edge_scores = nx.edge_betweenness_centrality(
        graph,
        normalized=True
    )

    top_edges = sorted(
        edge_scores.items(),
        key=lambda item: item[1],
        reverse=True
    )[:10]

    return articulation, top_edges

# =====================================================
# MAIN DASHBOARD
# =====================================================




# ---------------- DIFFUSION LAB ----------------

if active_page == "Diffusion Lab":

    st.subheader("📡 Information Diffusion Simulator")

    st.write(
        "Investigate how information can spread through "
        "a social network using the Independent Cascade model."
    )

    st.markdown("""
    **Research question:** How does the choice of initial
    information sources affect the eventual reach of a message?
    """)

    selected_seeds = st.multiselect(
            "Choose initial information sources",
            list(G.nodes()),
            default=list(G.nodes())[:1]
        )
    probability = st.slider(
        "Transmission probability",
        min_value=0.05,
        max_value=1.0,
        value=0.20,
        step=0.05
    )

    repetitions = st.slider(
        "Simulation repetitions",
        min_value=20,
        max_value=500,
        value=100,
        step=20
    )

    if st.button("Run Diffusion Study", key="diffusion_run"):

        if not selected_seeds:
            st.warning("Select at least one starting node.")

        else:
            result = diffusion_experiment(
                G,
                selected_seeds,
                probability,
                repetitions
            )

            top_nodes = sorted(
                G.nodes(),
                key=lambda n: G.degree(n),
                reverse=True
            )[:len(selected_seeds)]

            baseline = diffusion_experiment(
                G,
                top_nodes,
                probability,
                repetitions
            )

            a, b, c = st.columns(3)

            a.metric(
                "Average Reach",
                f"{result['mean']:.2f} / {G.number_of_nodes()}"
            )

            b.metric(
                "Reach Standard Deviation",
                f"{result['std']:.2f}"
            )

            c.metric(
                "Maximum Observed Reach",
                result["max"]
            )

            comparison = pd.DataFrame({
                "Strategy": [
                    "Selected Sources",
                    "Highest-Degree Sources"
                ],
                "Average Reach": [
                    result["mean"],
                    baseline["mean"]
                ]
            })

            st.markdown("### Strategy Comparison")
            st.dataframe(
                comparison.round(3),
                use_container_width=True,
                hide_index=True
            )

            st.markdown("### Simulation Distribution")

            st.bar_chart(
                result["results"]["Reached Nodes"]
                .value_counts()
                .sort_index()
            )

            st.caption(
                "Independent Cascade is a simplified probabilistic "
                "model. Transmission probability is an experimental "
                "assumption, not a measured real-world rate."
            )

# ---------------- RESILIENCE LAB ----------------

if active_page == "Resilience Lab":

    st.subheader("🛡️ Network Resilience Analysis")

    st.write(
        "Compare the effect of targeted removal of highly "
        "connected nodes with random node failures."
    )

    st.markdown("""
    **Research question:** Is a network more vulnerable to
    targeted disruption than random failures?
    """)

    repetitions = st.slider(
        "Random failure trials",
        min_value=10,
        max_value=100,
        value=30,
        step=10
    )

    if st.button("Run Resilience Analysis"):

        fractions, targeted, random_failure = (
            resilience_experiment(G, repetitions)
        )

        results = pd.DataFrame({
            "Nodes Removed (%)": [
                int(f * 100) for f in fractions
            ],
            "Targeted Removal": targeted,
            "Random Failure": random_failure
        })

        st.markdown("### Network Connectivity Under Stress")

        st.line_chart(
            results.set_index("Nodes Removed (%)")
        )

        st.markdown("### Experimental Results")

        st.dataframe(
            results.round(3),
            use_container_width=True,
            hide_index=True
        )

        st.info(
            "The y-axis represents the fraction of original nodes "
            "remaining in the largest connected component."
        )

        st.caption(
            "Targeted removal uses the original degree ranking. "
            "Random failure results are averaged over repeated "
            "random removal orders."
        )

# ---------------- BRIDGE DETECTION ----------------

if active_page == "Bridge Detection":

    st.subheader("🌉 Bridge & Bottleneck Detection")

    st.write(
        "Identify nodes and connections that can link "
        "different parts of a network."
    )

    articulation, top_edges = find_bridge_nodes(G)

    st.markdown("### Articulation Points")

    st.write(
        "An articulation point is a node whose removal "
        "increases the number of connected components."
    )

    if articulation:
        st.metric(
            "Critical Articulation Nodes",
            len(articulation)
        )

        st.write(
            "Identified nodes:",
            ", ".join(map(str, sorted(articulation)))
        )
    else:
        st.success(
            "No articulation points were identified."
        )

    st.markdown("### Important Connections")

    edge_df = pd.DataFrame([
        {
            "Node A": u,
            "Node B": v,
            "Edge Betweenness": score
        }
        for (u, v), score in top_edges
    ])

    st.dataframe(
        edge_df.round(4),
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### Research Interpretation")

    st.write(
        "High edge betweenness indicates that an edge lies "
        "on many shortest paths. Such edges may be important "
        "communication routes between network regions."
    )

    st.caption(
        "High betweenness does not automatically mean an edge "
        "is a real-world communication channel or a single point "
        "of failure. Articulation points specifically describe "
        "connectivity under node removal."
    )


# ---------------- OVERVIEW ----------------

if active_page == "Overview":

    st.subheader("Network at a glance")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Nodes", G.number_of_nodes())
    c2.metric("Total Connections", G.number_of_edges())
    c3.metric("Network Density", f"{nx.density(G):.3f}")
    c4.metric("Communities Found", len(communities))

    st.markdown("### Network Structure")

    fig = draw_network(
        G,
        community_map,
        selected_centrality,
        show_labels
    )

    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

    left, right = st.columns(2)

    with left:
        st.markdown("### Network Properties")
        st.write(f"Average degree: **{sum(dict(G.degree()).values()) / G.number_of_nodes():.2f}**")
        st.write(f"Connected components: **{nx.number_connected_components(G)}**")
        st.write(f"Average clustering coefficient: **{nx.average_clustering(G):.3f}**")

    with right:
        st.markdown("### Community Structure")
        st.write(f"Modularity score: **{modularity:.3f}**")
        st.write(
            "A higher modularity score indicates stronger "
            "community structure relative to the modularity null model."
        )

# ---------------- COMMUNITIES ----------------

if active_page == "Communities":

    st.subheader("Community Intelligence")

    st.metric("Modularity", f"{modularity:.4f}")

    fig = draw_network(
        G,
        community_map,
        degree,
        show_labels
    )

    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

    community_rows = []

    for index, group in enumerate(communities):
        community_rows.append({
            "Community": index + 1,
            "Number of Nodes": len(group),
            "Members": ", ".join(
                map(str, sorted(group))
            )
        })

    st.dataframe(
        pd.DataFrame(community_rows),
        use_container_width=True,
        hide_index=True
    )

# ---------------- NODE EXPLORER ----------------

if active_page == "Node Explorer":

    st.subheader("Explore Individual Nodes")

    selected_node = st.selectbox(
        "Select a node",
        list(G.nodes())
    )

    neighbors = list(G.neighbors(selected_node))

    c1, c2, c3 = st.columns(3)

    c1.metric("Direct Connections", G.degree(selected_node))
    c2.metric("Degree Centrality", f"{degree[selected_node]:.3f}")
    c3.metric("Community", community_map[selected_node] + 1)

    st.markdown("### Node Connections")
    st.write(
        "Direct neighbours:",
        ", ".join(map(str, neighbors))
    )

    ego = nx.ego_graph(G, selected_node)

    ego_colors = {
        node: community_map[node]
        for node in ego.nodes()
    }

    fig = draw_network(
        ego,
        ego_colors,
        degree,
        True,
        selected_node
    )

    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

    st.markdown("### Centrality Comparison")

    comparison = pd.DataFrame({
        "Metric": [
            "Degree",
            "Betweenness",
            "Closeness"
        ],
        "Score": [
            degree[selected_node],
            betweenness[selected_node],
            closeness[selected_node]
        ]
    })

    st.dataframe(
        comparison,
        use_container_width=True,
        hide_index=True
    )

# ---------------- LINK PREDICTION ----------------

if active_page == "Link Prediction":

    st.subheader("Missing Connection Discovery")

    st.write(
        "Choose a graph similarity algorithm to rank pairs "
        "of currently unconnected nodes."
    )

    method = st.selectbox(
        "Prediction Algorithm",
        [
            "Common Neighbours",
            "Jaccard Similarity",
            "Adamic-Adar"
        ]
    )

    ranked = rank_missing_links(G, method)

    st.markdown("### Highest-ranked potential connections")

    if not ranked.empty:
        ranked["Score"] = ranked["Score"].round(4)

        st.dataframe(
            ranked.head(15),
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "These are algorithmic candidates, not verified "
            "friendships or evidence that a connection will occur."
        )
    else:
        st.info("No candidate pairs with positive scores were found.")

# ---------------- EXPERIMENTS ----------------

if active_page == "Experiments":

    st.subheader("Research Experiment Lab")

    st.write(
        "Can structural similarity recover hidden edges "
        "from a partially observed network?"
    )

    st.markdown("""
    **Experimental protocol**
    1. Hold out 20% of existing edges.
    2. Use the remaining edges as the training network.
    3. Sample non-existing pairs as negative examples.
    4. Compare the three algorithms on the same split.
    """)

    seed = st.number_input(
        "Random seed",
        min_value=0,
        max_value=10000,
        value=42
    )

    if st.button("Run Comparative Experiment", type="primary"):

        methods = [
            "Common Neighbours",
            "Jaccard Similarity",
            "Adamic-Adar"
        ]

        results = [
            run_experiment(name, int(seed))
            for name in methods
        ]

        result_df = pd.DataFrame(results)

        st.markdown("### Experimental Results")

        st.dataframe(
            result_df.round(4),
            use_container_width=True,
            hide_index=True
        )

        st.markdown("### Algorithm Comparison")

        chart_data = result_df.set_index("Method")[
            ["ROC-AUC", "Precision@10"]
        ]

        st.bar_chart(chart_data)

        best = result_df.sort_values(
            "ROC-AUC", ascending=False
        ).iloc[0]

        st.success(
            f"Highest ROC-AUC in this run: {best['Method']} "
            f"({best['ROC-AUC']:.3f})"
        )

        st.caption(
            "This is a single random holdout experiment on a small "
            "benchmark. Repeat with multiple seeds before drawing "
            "strong conclusions. Precision@10 is based on the "
            "combined positive and negative test candidates."
        )

# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    "**NetScope 2.0** · Student Research Project · "
    "Graph Theory & Network Science"
)

st.caption(
    "Benchmark: Zachary Karate Club network. "
    "Results are exploratory and dataset-specific."
)

# =====================================================
# NODE INTELLIGENCE LAB
# =====================================================

if active_page == "Node Intelligence":

    st.subheader("🧠 Node Intelligence & Risk Analysis")

    st.write(
        "Identify influential nodes, discover network vulnerabilities "
        "and investigate how removing a node affects network connectivity."
    )

    # -------- INFLUENCE METRICS --------

    pagerank_scores = nx.pagerank(G)
    degree_scores = nx.degree_centrality(G)
    betweenness_scores = nx.betweenness_centrality(G)

    intelligence_df = pd.DataFrame({
        "Node": list(G.nodes()),
        "Degree Centrality": [
            degree_scores[n] for n in G.nodes()
        ],
        "Betweenness Centrality": [
            betweenness_scores[n] for n in G.nodes()
        ],
        "PageRank": [
            pagerank_scores[n] for n in G.nodes()
        ]
    })

    intelligence_df = intelligence_df.sort_values(
        "PageRank", ascending=False
    )

    st.markdown("### 🏆 Network Influence Ranking")

    st.write(
        "Compare three different measures of influence. "
        "A high score indicates structural importance under that metric."
    )

    metric_choice = st.selectbox(
        "Rank nodes by",
        [
            "PageRank",
            "Degree Centrality",
            "Betweenness Centrality"
        ],
        key="intelligence_metric"
    )

    ranked_df = intelligence_df.sort_values(
        metric_choice, ascending=False
    ).reset_index(drop=True)

    ranked_df.index = ranked_df.index + 1

    st.dataframe(
        ranked_df,
        use_container_width=True
    )

    top_node = ranked_df.iloc[0]["Node"]

    st.success(
        f"Most influential node by {metric_choice}: {top_node}"
    )

    st.markdown("---")

    # -------- CRITICAL NODE DETECTION --------

    st.markdown("### 🚨 Critical Node Detection")

    articulation_nodes = list(nx.articulation_points(G))

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Critical Nodes",
            len(articulation_nodes)
        )

    with col2:
        st.metric(
            "Connected Components",
            nx.number_connected_components(G)
        )

    if articulation_nodes:
        st.warning(
            "These nodes act as structural bridges. "
            "Removing one can increase the number of connected components."
        )

        st.write("Critical nodes:", articulation_nodes)
    else:
        st.success(
            "No articulation points were detected. "
            "The network has no single-node articulation bottleneck."
        )

    st.markdown("---")

    # -------- WHAT-IF NODE REMOVAL SIMULATION --------

    st.markdown("### 🧪 What-if Node Removal Simulation")

    st.write(
        "Select a node and simulate its removal. "
        "Compare the network before and after the removal."
    )

    selected_node = st.selectbox(
        "Select a node to remove",
        list(G.nodes()),
        key="removal_simulation_node"
    )

    simulated_graph = G.copy()
    simulated_graph.remove_node(selected_node)

    original_components = nx.number_connected_components(G)

    remaining_components = (
        nx.number_connected_components(simulated_graph)
        if simulated_graph.number_of_nodes() > 0 else 0
    )

    original_largest = (
        max(len(c) for c in nx.connected_components(G))
        if G.number_of_nodes() > 0 else 0
    )

    remaining_largest = (
        max(
            len(c)
            for c in nx.connected_components(simulated_graph)
        )
        if simulated_graph.number_of_nodes() > 0 else 0
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Original components",
            original_components
        )

    with col2:
        st.metric(
            "After removal",
            remaining_components,
            delta=remaining_components - original_components
        )

    with col3:
        st.metric(
            "Largest remaining group",
            remaining_largest,
            delta=remaining_largest - original_largest
        )

    if remaining_components > original_components:
        st.error(
            f"Removing node {selected_node} fragmented the network. "
            "This node is structurally important for connectivity."
        )
    else:
        st.info(
            f"Removing node {selected_node} did not increase "
            "the number of connected components."
        )

    st.markdown("---")

    # -------- RESEARCH INTERPRETATION --------

    st.markdown("### 📚 Research Interpretation")

    st.write(
        "**Degree Centrality:** Measures how many direct connections "
        "a node has relative to the possible connections."
    )

    st.write(
        "**Betweenness Centrality:** Measures how often a node lies "
        "on shortest paths between other nodes."
    )

    st.write(
        "**PageRank:** Estimates structural importance by considering "
        "the importance of a node's neighbours."
    )

    st.write(
        "**Articulation Point:** A node whose removal increases "
        "the number of connected components."
    )

    st.caption(
        "Research note: These are structural measures, not direct "
        "measurements of real-world influence. Node removal is a "
        "static network simulation and does not establish causation."
    )

# ============================================================
# ANOMALY DETECTION LAB
# ============================================================

if active_page == "Anomaly Detection":

    st.subheader("🚨 Network Anomaly & Fraud Detection")

    st.write(
        "Identify unusual network behaviour, investigate suspicious "
        "nodes and discover potentially coordinated groups."
    )

    st.info(
        "Research note: Anomaly scores are exploratory indicators. "
        "They do not establish that a node or group is involved in fraud."
    )

    if G.number_of_nodes() < 3 or G.number_of_edges() == 0:

        st.warning("The network needs at least 3 nodes and 1 connection.")

    else:

        # ----------------------------------------------------
        # 1. CALCULATE NODE-LEVEL NETWORK METRICS
        # ----------------------------------------------------

        degree = dict(G.degree())
        betweenness = nx.betweenness_centrality(G)
        clustering = nx.clustering(G)
        pagerank = nx.pagerank(G)

        def robust_z_scores(values):

            values = pd.Series(values, dtype=float)

            median = values.median()
            mad = (values - median).abs().median()

            if mad > 0:
                return 0.6745 * (values - median) / mad

            std = values.std()

            if std > 0:
                return (values - values.mean()) / std

            return pd.Series(0.0, index=values.index)

        # ----------------------------------------------------
        # 2. CREATE ANOMALY SCORE
        # ----------------------------------------------------

        anomaly_data = []

        for node in G.nodes():

            anomaly_data.append({
                "Node": str(node),
                "Degree": degree[node],
                "Betweenness": betweenness[node],
                "Clustering": clustering[node],
                "PageRank": pagerank[node]
            })

        anomaly_df = pd.DataFrame(anomaly_data)

        anomaly_df["Degree_Z"] = robust_z_scores(
            anomaly_df["Degree"]
        ).abs()

        anomaly_df["Betweenness_Z"] = robust_z_scores(
            anomaly_df["Betweenness"]
        ).abs()

        anomaly_df["Clustering_Z"] = robust_z_scores(
            anomaly_df["Clustering"]
        ).abs()

        # Weighted exploratory anomaly score
        anomaly_df["Anomaly Score"] = (
            0.40 * anomaly_df["Degree_Z"] +
            0.40 * anomaly_df["Betweenness_Z"] +
            0.20 * anomaly_df["Clustering_Z"]
        )

        threshold = st.slider(
            "Anomaly score threshold",
            min_value=0.5,
            max_value=4.0,
            value=2.0,
            step=0.1
        )

        anomaly_df["Status"] = anomaly_df["Anomaly Score"].apply(
            lambda score: "Potential anomaly"
            if score >= threshold else "Within expected range"
        )

        anomaly_df = anomaly_df.sort_values(
            "Anomaly Score",
            ascending=False
        ).reset_index(drop=True)

        # ----------------------------------------------------
        # 3. SUMMARY METRICS
        # ----------------------------------------------------

        suspicious_count = int(
            (anomaly_df["Anomaly Score"] >= threshold).sum()
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Nodes Analysed",
            G.number_of_nodes()
        )

        col2.metric(
            "Potential Anomalies",
            suspicious_count
        )

        col3.metric(
            "Network Connections",
            G.number_of_edges()
        )

        st.divider()

        # ----------------------------------------------------
        # 4. SUSPICIOUS NODE RANKING
        # ----------------------------------------------------

        st.subheader("🔍 Suspicious Node Ranking")

        st.write(
            "Nodes are ranked using deviations in degree, "
            "betweenness centrality and clustering coefficient."
        )

        display_df = anomaly_df[
            [
                "Node",
                "Degree",
                "Betweenness",
                "Clustering",
                "PageRank",
                "Anomaly Score",
                "Status"
            ]
        ].copy()

        display_df["Betweenness"] = display_df[
            "Betweenness"
        ].round(4)

        display_df["Clustering"] = display_df[
            "Clustering"
        ].round(4)

        display_df["PageRank"] = display_df[
            "PageRank"
        ].round(4)

        display_df["Anomaly Score"] = display_df[
            "Anomaly Score"
        ].round(3)

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        # ----------------------------------------------------
        # 5. INDIVIDUAL NODE INVESTIGATION
        # ----------------------------------------------------

        st.divider()

        st.subheader("🧠 Investigate a Network Node")

        node_options = list(G.nodes())

        selected_node = st.selectbox(
            "Select a node to investigate",
            node_options,
            key="anomaly_node_selector"
        )

        selected_row = anomaly_df[
            anomaly_df["Node"] == str(selected_node)
        ].iloc[0]

        st.write("### Node Intelligence Report")

        a, b, c = st.columns(3)

        a.metric(
            "Degree",
            degree[selected_node]
        )

        b.metric(
            "Betweenness",
            round(betweenness[selected_node], 4)
        )

        c.metric(
            "Anomaly Score",
            round(selected_row["Anomaly Score"], 3)
        )

        st.markdown("**Connections of this node:**")

        neighbours = list(G.neighbors(selected_node))

        if neighbours:
            st.write(", ".join(map(str, neighbours)))
        else:
            st.write("No direct connections.")

        st.markdown("**Interpretation:**")

        score = selected_row["Anomaly Score"]

        if score >= threshold:
            st.warning(
                "This node has an unusual combination of network "
                "properties. Investigate its connections and structural role."
            )
        else:
            st.success(
                "This node does not cross the selected anomaly threshold."
            )

        # ----------------------------------------------------
        # 6. POTENTIAL COORDINATED GROUP DETECTION
        # ----------------------------------------------------

        st.divider()

        st.subheader("🕸️ Potential Coordinated Groups")

        st.write(
            "Explore densely connected communities that may deserve "
            "further investigation."
        )

        communities = list(
            nx.community.greedy_modularity_communities(G)
        )

        min_group_size = st.slider(
            "Minimum group size",
            min_value=3,
            max_value=max(3, min(G.number_of_nodes(), 10)),
            value=3,
            key="anomaly_group_size"
        )

        min_density = st.slider(
            "Minimum internal group density",
            min_value=0.10,
            max_value=1.00,
            value=0.50,
            step=0.05,
            key="anomaly_group_density"
        )

        suspicious_groups = []

        for index, community in enumerate(communities):

            members = list(community)

            if len(members) < min_group_size:
                continue

            subgraph = G.subgraph(members)
            density = nx.density(subgraph)

            if density >= min_density:

                suspicious_groups.append({
                    "Group": index + 1,
                    "Members": ", ".join(map(str, members)),
                    "Group Size": len(members),
                    "Internal Density": round(density, 3)
                })

        if suspicious_groups:

            st.dataframe(
                pd.DataFrame(suspicious_groups),
                use_container_width=True,
                hide_index=True
            )

            st.warning(
                "These groups have relatively dense internal connections. "
                "Density alone does not establish coordinated or fraudulent activity."
            )

        else:

            st.info(
                "No groups matched the selected size and density thresholds. "
                "Try adjusting the filters."
            )

        # ----------------------------------------------------
        # 7. RESEARCH METHODOLOGY
        # ----------------------------------------------------

        st.divider()

        st.subheader("📚 Research Methodology")

        st.markdown("""
        **Metrics used in this analysis**

        - **Degree:** Measures the number of direct connections.
        - **Betweenness Centrality:** Measures how frequently a node
          lies on shortest paths between other nodes.
        - **Clustering Coefficient:** Measures how interconnected
          a node's neighbours are.
        - **PageRank:** Estimates structural importance through
          the importance of neighbouring nodes.
        - **Robust Z-score:** Measures how far a metric deviates
          from the network median relative to its median absolute deviation.

        **Limitations**

        - Anomaly scores are heuristic, not trained fraud classifiers.
        - Results depend on the selected dataset and thresholds.
        - Validation with labelled real-world data is needed
          before making operational decisions.
        """)
# ==========================================
# MOTIF & CLIQUE ANALYSIS
# ==========================================

if active_page == "Motif & Clique Analysis":

    st.header("🕸️ Network Motif & Clique Analysis")

    st.write(
        "Discover recurring structural patterns, "
        "triangles and tightly connected groups in your network."
    )

    # Work with an undirected graph
    motif_graph = G.to_undirected()

    if motif_graph.number_of_nodes() == 0:

        st.warning("No network data available.")

    else:

        # Triangle analysis
        triangle_counts = nx.triangles(motif_graph)
        total_triangles = sum(triangle_counts.values()) // 3

        # Clique analysis
        maximal_cliques = list(nx.find_cliques(motif_graph))

        large_cliques = [
            clique for clique in maximal_cliques
            if len(clique) >= 3
        ]

        largest_clique = max(
            maximal_cliques,
            key=len,
            default=[]
        )

        # Metrics
        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Triangles",
            total_triangles
        )

        col2.metric(
            "Cliques Found",
            len(large_cliques)
        )

        col3.metric(
            "Largest Clique Size",
            len(largest_clique)
        )

        st.divider()

        # Triangle participation
        st.subheader("🔺 Triangle Participation")

        triangle_data = [
            {
                "Node": str(node),
                "Triangles Participated": count
            }
            for node, count in triangle_counts.items()
        ]

        triangle_data.sort(
            key=lambda x: x["Triangles Participated"],
            reverse=True
        )

        st.dataframe(
            triangle_data,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # Clique detection
        st.subheader("🔗 Detected Cliques")

        if large_cliques:

            clique_data = []

            for index, clique in enumerate(
                sorted(large_cliques, key=len, reverse=True),
                start=1
            ):

                clique_data.append({
                    "Clique ID": index,
                    "Size": len(clique),
                    "Nodes": ", ".join(
                        sorted(map(str, clique))
                    )
                })

            st.dataframe(
                clique_data,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info(
                "No cliques containing three or more nodes were detected."
            )

        st.divider()

        # Largest clique
        st.subheader("🏆 Largest Clique")

        if largest_clique:

            st.metric(
                "Largest Fully Connected Group",
                len(largest_clique)
            )

            st.write(
                "Nodes:",
                ", ".join(sorted(map(str, largest_clique)))
            )

        st.divider()

        # Research interpretation
        st.subheader("📚 Research Interpretation")

        st.write(
            f"""
            - The network contains **{total_triangles} triangles**.
            - **{len(large_cliques)} maximal cliques** contain at least
              three nodes.
            - The largest clique contains **{len(largest_clique)} nodes**.
            - Nodes with higher triangle participation appear in more
              closed triadic relationships.
            """
        )


    # ==========================================
    # INTERACTIVE TRIANGLE VISUALIZER
    # ==========================================

    st.divider()

    st.subheader("🔺 Interactive Triangle Visualizer")

    st.write(
        "Select a detected triangle to highlight its nodes "
        "and connections in the network."
    )

    motif_graph = G.to_undirected()

    # Detect unique triangles
    triangles = []
    seen_triangles = set()

    for node in motif_graph.nodes():

        neighbors = list(motif_graph.neighbors(node))

        for u, v in combinations(neighbors, 2):

            if motif_graph.has_edge(u, v):

                triangle_key = frozenset([node, u, v])

                if triangle_key not in seen_triangles:

                    seen_triangles.add(triangle_key)

                    triangles.append(
                        tuple(sorted([node, u, v], key=str))
                    )

    st.metric("Detected Triangle Patterns", len(triangles))

    if triangles:

        selected_triangle_index = st.selectbox(
            "Choose a triangle to investigate",
            range(len(triangles)),
            format_func=lambda i: (
                f"Triangle {i + 1}: "
                + " – ".join(map(str, triangles[i]))
            ),
            key="triangle_visualizer_select"
        )

        selected_triangle = triangles[selected_triangle_index]

        triangle_edges = list(combinations(selected_triangle, 2))

        st.markdown("#### Selected Triangle")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Nodes in Triangle", 3)

        with col2:
            st.metric("Connections", 3)

        st.write(
            "**Participating nodes:**",
            ", ".join(map(str, selected_triangle))
        )
        
                # Generate colours for motif graph communities
        communities = list(
            nx.community.greedy_modularity_communities(motif_graph)
        )

        color_map = {}

        for community_id, community in enumerate(communities):
            for node in community:
                color_map[node] = community_id

        # Calculate node sizes
        degree_scores = nx.degree_centrality(motif_graph)

        max_score = max(degree_scores.values()) if degree_scores else 1

        size_map = {
            node: score / max_score
            for node, score in degree_scores.items()
        }
        # Draw highlighted triangle
        triangle_fig = draw_network(
            motif_graph,
            color_map,
            size_map,
            labels=True,
            highlight_nodes=selected_triangle,
            highlight_edges=triangle_edges
        )

        st.pyplot(triangle_fig, use_container_width=True)
        plt.close(triangle_fig)

        st.success(
            "Triangle highlighted successfully. "
            "Yellow nodes and edges represent the selected motif."
        )

    else:

        st.info(
            "No triangles were found in the current network."
        )
# ==========================================
# SHORTEST PATH & CONNECTIVITY ANALYSIS
# ==========================================

if active_page == "Shortest Path":

    st.header("🛣️ Shortest Path & Connectivity Analysis")

    st.write(
        "Explore the shortest route between two nodes "
        "and understand how nodes are connected."
    )

    # Use an undirected graph for connectivity analysis
    path_graph = G.to_undirected()

    nodes = sorted(path_graph.nodes(), key=str)

    if len(nodes) < 2:

        st.warning("At least two nodes are required.")

    else:

        col1, col2 = st.columns(2)

        with col1:
            source_node = st.selectbox(
                "Select starting node",
                nodes,
                key="shortest_source"
            )

        with col2:
            target_node = st.selectbox(
                "Select destination node",
                nodes,
                index=1,
                key="shortest_target"
            )

        if source_node == target_node:

            st.info("Please select two different nodes.")

        elif nx.has_path(
            path_graph,
            source_node,
            target_node
        ):

            shortest_path = nx.shortest_path(
                path_graph,
                source=source_node,
                target=target_node
            )

            path_length = len(shortest_path) - 1

            st.divider()

            st.subheader("📍 Shortest Path Results")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Path Length",
                path_length
            )

            col2.metric(
                "Nodes Visited",
                len(shortest_path)
            )

            col3.metric(
                "Intermediate Nodes",
                max(0, len(shortest_path) - 2)
            )

            st.success(
                "A connection exists between the selected nodes!"
            )

            st.markdown("### Route")

            route_text = " → ".join(
                map(str, shortest_path)
            )

            st.code(route_text)

            # Visualise shortest path
            fig, ax = plt.subplots(figsize=(11, 7))

            fig.patch.set_facecolor("#0B1120")
            ax.set_facecolor("#0B1120")

            positions = nx.spring_layout(
                path_graph,
                seed=42,
                k=0.75
            )

            nx.draw_networkx_edges(
                path_graph,
                positions,
                ax=ax,
                edge_color="#334155",
                alpha=0.25,
                width=1
            )

            nx.draw_networkx_nodes(
                path_graph,
                positions,
                ax=ax,
                node_color="#475569",
                node_size=350,
                alpha=0.65
            )

            nx.draw_networkx_edges(
                path_graph,
                positions,
                edgelist=list(
                    zip(shortest_path, shortest_path[1:])
                ),
                ax=ax,
                edge_color="#FACC15",
                width=3
            )

            nx.draw_networkx_nodes(
                path_graph,
                positions,
                nodelist=shortest_path,
                ax=ax,
                node_color="#FACC15",
                node_size=650
            )

            nx.draw_networkx_labels(
                path_graph,
                positions,
                ax=ax,
                font_color="white",
                font_size=9
            )

            ax.axis("off")

            st.pyplot(fig, use_container_width=True)

            plt.close(fig)

        else:

            st.error(
                "No path exists between the selected nodes."
            )

# ==========================================
# RESEARCH REPORT EXPORT
# ==========================================

st.divider()

st.header("📄 Export Research Report")

st.write(
    "Download your network statistics, connections "
    "and a summary of the current network."
)

if G.number_of_nodes() > 0:

    # Calculate network statistics
    report_nodes = G.number_of_nodes()
    report_edges = G.number_of_edges()
    report_density = nx.density(G)

    report_graph = G.to_undirected()

    report_components = nx.number_connected_components(
        report_graph
    )

    report_avg_degree = (
        sum(dict(G.degree()).values()) / report_nodes
    )

    # Create summary
    report_text = f"""
NETSCOPE 2.0 — NETWORK RESEARCH REPORT

NETWORK OVERVIEW
-------------------------
Total Nodes: {report_nodes}
Total Connections: {report_edges}
Network Density: {report_density:.4f}
Connected Components: {report_components}
Average Degree: {report_avg_degree:.2f}

RESEARCH NOTES
-------------------------
This report was generated using NetScope 2.0.
Results are based on the currently loaded network.
"""

    # Create node statistics CSV
    node_stats = pd.DataFrame({
        "Node": list(G.nodes()),
        "Degree": [
            G.degree(node) for node in G.nodes()
        ],
        "Degree Centrality": [
            nx.degree_centrality(G)[node]
            for node in G.nodes()
        ]
    })

    # Create edge list CSV
    edge_data = pd.DataFrame(
        list(G.edges()),
        columns=["Source", "Target"]
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.download_button(
            "📊 Download Node Statistics",
            node_stats.to_csv(index=False),
            "netscope_node_statistics.csv",
            "text/csv",
            use_container_width=True
        )

    with col2:
        st.download_button(
            "🔗 Download Edge List",
            edge_data.to_csv(index=False),
            "netscope_edge_list.csv",
            "text/csv",
            use_container_width=True
        )

    with col3:
        st.download_button(
            "📄 Download Research Report",
            report_text,
            "netscope_research_report.txt",
            "text/plain",
            use_container_width=True
        )

    st.success(
        "Your network research report is ready to download."
    )

else:
    st.warning("Load a network dataset to generate a report.")



if active_page == "Network Benchmarking":
    st.header("📈 Network Benchmarking")
    st.write(
        "Upload two network datasets to compare their structural properties."
    )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Network A")
        file_a = st.file_uploader(
            "Upload Network A CSV",
            type=["csv"],
            key="benchmark_file_a"
        )

    with col2:
        st.subheader("Network B")
        file_b = st.file_uploader(
            "Upload Network B CSV",
            type=["csv"],
            key="benchmark_file_b"
        )

    def build_comparison_graph(uploaded_file):
        df = pd.read_csv(uploaded_file)

        # Match column names regardless of capitalization or spaces
        column_lookup = {
            str(column).strip().lower(): column
            for column in df.columns
        }

        if "source" not in column_lookup or "target" not in column_lookup:
            raise ValueError(
                "CSV must contain Source and Target columns."
            )

        source_col = column_lookup["source"]
        target_col = column_lookup["target"]

        graph = nx.from_pandas_edgelist(
            df,
            source=source_col,
            target=target_col,
            create_using=nx.Graph()
        )

        graph.remove_edges_from(nx.selfloop_edges(graph))

        return graph

    if file_a is not None and file_b is not None:
        try:
            graph_a = build_comparison_graph(file_a)
            graph_b = build_comparison_graph(file_b)

            def get_network_metrics(graph):
                return {
                    "Nodes": graph.number_of_nodes(),
                    "Edges": graph.number_of_edges(),
                    "Density": nx.density(graph),
                    "Average Degree": (
                        sum(dict(graph.degree()).values())
                        / graph.number_of_nodes()
                        if graph.number_of_nodes() > 0 else 0
                    ),
                    "Connected Components": (
                        nx.number_connected_components(graph)
                    )
                }

            metrics_a = get_network_metrics(graph_a)
            metrics_b = get_network_metrics(graph_b)

            st.markdown("---")
            st.subheader("📊 Network Comparison")

            comparison_df = pd.DataFrame({
                "Metric": list(metrics_a.keys()),
                "Network A": list(metrics_a.values()),
                "Network B": list(metrics_b.values())
            })

            st.dataframe(
                comparison_df,
                use_container_width=True,
                hide_index=True
            )

            st.markdown("---")
            st.subheader("🔍 Key Findings")

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Network A Density",
                    f"{metrics_a['Density']:.4f}"
                )
                st.metric(
                    "Network A Nodes",
                    metrics_a["Nodes"]
                )

            with col2:
                st.metric(
                    "Network B Density",
                    f"{metrics_b['Density']:.4f}"
                )
                st.metric(
                    "Network B Nodes",
                    metrics_b["Nodes"]
                )

            if metrics_a["Density"] > metrics_b["Density"]:
                st.success(
                    "Network A is more densely connected than Network B."
                )
            elif metrics_b["Density"] > metrics_a["Density"]:
                st.success(
                    "Network B is more densely connected than Network A."
                )
            else:
                st.info("Both networks have equal density.")

            st.caption(
                "Note: Density measures the proportion of possible "
                "connections that are present. This comparison uses "
                "undirected graphs."
            )
            
            st.markdown("---")
            st.subheader("🕸️ Visual Network Comparison")

            def draw_comparison_graph(graph, title):
                fig, ax = plt.subplots(figsize=(7, 5))
                fig.patch.set_facecolor("#0B1120")
                ax.set_facecolor("#0B1120")

                pos = nx.spring_layout(
                    graph,
                    seed=42,
                    k=0.8
                )

                # Detect communities for node colouring
                if graph.number_of_edges() > 0:
                    communities = list(
                        nx.community.greedy_modularity_communities(graph)
                    )
                else:
                    communities = [{node} for node in graph.nodes()]

                color_map = {}
                for community_id, community in enumerate(communities):
                    for node in community:
                        color_map[node] = community_id

                node_colors = [
                    color_map[node] for node in graph.nodes()
                ]

                nx.draw_networkx_edges(
                    graph,
                    pos,
                    ax=ax,
                    edge_color="#64748B",
                    width=1.5,
                    alpha=0.7
                )

                nx.draw_networkx_nodes(
                    graph,
                    pos,
                    ax=ax,
                    node_color=node_colors,
                    cmap=plt.cm.plasma,
                    node_size=650,
                    edgecolors="white",
                    linewidths=1
                )

                nx.draw_networkx_labels(
                    graph,
                    pos,
                    ax=ax,
                    font_color="white",
                    font_size=9,
                    font_weight="bold"
                )

                ax.set_title(
                    title,
                    color="white",
                    fontsize=15,
                    fontweight="bold"
                )
                ax.axis("off")

                st.pyplot(fig)
                plt.close(fig)

            graph_col1, graph_col2 = st.columns(2)

            with graph_col1:
                draw_comparison_graph(
                    graph_a,
                    "Network A"
                )

            with graph_col2:
                draw_comparison_graph(
                    graph_b,
                    "Network B"
                )

            st.caption(
                "Each colour represents a detected community. "
                "Node positions are generated using a force-directed layout."
            )
            
            st.markdown("---")
            st.subheader("🔬 Interactive Node Exploration Simulator")

            selected_network = st.selectbox(
                "Choose a network to explore",
                ["Network A", "Network B"],
                key="explorer_network"
            )

            active_graph = (
                graph_a if selected_network == "Network A"
                else graph_b
            )

            selected_node = st.selectbox(
                "Select a node",
                sorted(active_graph.nodes(), key=str),
                key="explorer_selected_node"
            )

            # Find direct neighbours
            neighbours = list(active_graph.neighbors(selected_node))

            # Calculate node degree
            node_degree = active_graph.degree(selected_node)

            metric1, metric2 = st.columns(2)

            with metric1:
                st.metric("Selected Node", str(selected_node))

            with metric2:
                st.metric("Direct Connections", node_degree)

            st.write("**Direct Neighbours:**")

            if neighbours:
                st.write(", ".join(map(str, sorted(neighbours, key=str))))
            else:
                st.info("This node has no direct neighbours.")

            # Generate graph layout
            sim_fig, sim_ax = plt.subplots(figsize=(10, 6))
            sim_fig.patch.set_facecolor("#0B1120")
            sim_ax.set_facecolor("#0B1120")

            sim_pos = nx.spring_layout(
                active_graph,
                seed=42,
                k=0.8
            )

            # Draw all edges in muted grey
            nx.draw_networkx_edges(
                active_graph,
                sim_pos,
                ax=sim_ax,
                edge_color="#475569",
                width=1.2,
                alpha=0.35
            )

            # Highlight connections of selected node
            highlighted_edges = [
                (selected_node, neighbour)
                for neighbour in neighbours
            ]

            nx.draw_networkx_edges(
                active_graph,
                sim_pos,
                edgelist=highlighted_edges,
                ax=sim_ax,
                edge_color="#FACC15",
                width=3
            )

            # Assign node colours
            node_colours = []

            for node in active_graph.nodes():
                if node == selected_node:
                    node_colours.append("#06B6D4")
                elif node in neighbours:
                    node_colours.append("#F59E0B")
                else:
                    node_colours.append("#64748B")

            nx.draw_networkx_nodes(
                active_graph,
                sim_pos,
                ax=sim_ax,
                node_color=node_colours,
                node_size=750,
                edgecolors="white",
                linewidths=1
            )

            nx.draw_networkx_labels(
                active_graph,
                sim_pos,
                ax=sim_ax,
                font_color="white",
                font_size=9,
                font_weight="bold"
            )

            sim_ax.set_title(
                f"Exploring Node {selected_node}",
                color="white",
                fontsize=15
            )

            sim_ax.axis("off")

            st.pyplot(sim_fig)
            plt.close(sim_fig)

            st.markdown(
                "🔵 Selected node   🟠 Direct neighbours   "
                "🟡 Highlighted connections"
            )

            st.markdown("---")
            st.subheader("🌊 Network Diffusion Simulation")

            st.write(
                "Simulate how information spreads through the selected network."
            )

            diffusion_start = st.selectbox(
                "Choose starting node",
                sorted(active_graph.nodes(), key=str),
                key="diffusion_start_node"
            )

            spread_probability = st.slider(
                "Probability of spreading",
                min_value=0.0,
                max_value=1.0,
                value=0.5,
                step=0.05,
                key="diffusion_probability"
            )

            max_rounds = st.slider(
                "Maximum simulation rounds",
                min_value=1,
                max_value=15,
                value=8,
                key="diffusion_round_limit"
            )

            if st.button(
                "▶ Run Diffusion Simulation",
                key="run_benchmark_diffusion"
            ):
                rng = random.Random(42)

                activated = {diffusion_start}
                diffusion_rounds = [set(activated)]

                for round_number in range(max_rounds):
                    newly_activated = set()

                    for node in activated:
                        for neighbour in active_graph.neighbors(node):
                            if (
                                neighbour not in activated
                                and neighbour not in newly_activated
                            ):
                                if rng.random() < spread_probability:
                                    newly_activated.add(neighbour)

                    if not newly_activated:
                        break

                    activated.update(newly_activated)
                    diffusion_rounds.append(set(activated))

                st.session_state["benchmark_diffusion_rounds"] = [
                    list(nodes) for nodes in diffusion_rounds
                ]
                st.session_state["benchmark_diffusion_network"] = selected_network

            # Display simulation results
            saved_rounds = st.session_state.get(
                "benchmark_diffusion_rounds"
            )

            if (
                saved_rounds
                and st.session_state.get("benchmark_diffusion_network")
                == selected_network
            ):
                st.success("Diffusion simulation completed!")


                
                if st.button(
                    "▶ Play Simulation",
                    key="play_benchmark_diffusion"
                ):
                    animation_placeholder = st.empty()

                    for animation_round in range(len(saved_rounds)):
                        with animation_placeholder.container():
                            active_now = set(saved_rounds[animation_round])

                            st.subheader(
                                f"🌊 Diffusion - Round {animation_round}"
                            )

                            st.metric(
                                "Activated Nodes",
                                len(active_now)
                            )

                            animation_fig, animation_ax = plt.subplots(
                                figsize=(10, 6)
                            )

                            animation_fig.patch.set_facecolor("#0B1120")
                            animation_ax.set_facecolor("#0B1120")

                            animation_pos = nx.spring_layout(
                                active_graph,
                                seed=42,
                                k=0.8
                            )

                            nx.draw_networkx_edges(
                                active_graph,
                                animation_pos,
                                ax=animation_ax,
                                edge_color="#475569",
                                alpha=0.4
                            )

                            animation_colors = [
                                "#22C55E" if node in active_now
                                else "#64748B"
                                for node in active_graph.nodes()
                            ]

                            nx.draw_networkx_nodes(
                                active_graph,
                                animation_pos,
                                ax=animation_ax,
                                node_color=animation_colors,
                                node_size=750,
                                edgecolors="white"
                            )

                            nx.draw_networkx_labels(
                                active_graph,
                                animation_pos,
                                ax=animation_ax,
                                font_color="white"
                            )

                            animation_ax.set_title(
                                f"Round {animation_round}",
                                color="white"
                            )

                            animation_ax.axis("off")

                            st.pyplot(animation_fig)
                            plt.close(animation_fig)

                        time.sleep(1)

                round_index = st.slider(
                    "Explore simulation round",
                    min_value=0,
                    max_value=len(saved_rounds) - 1,
                    value=0,
                    key="benchmark_diffusion_step"
                )

                current_active = set(saved_rounds[round_index])
                total_nodes = active_graph.number_of_nodes()
                active_count = len(current_active)

                result_col1, result_col2 = st.columns(2)

                with result_col1:
                    st.metric(
                        "Activated Nodes",
                        active_count
                    )

                with result_col2:
                    st.metric(
                        "Activation Rate",
                        f"{(active_count / total_nodes * 100):.1f}%"
                        if total_nodes else "0%"
                    )

                # Draw the network at the selected round
                diffusion_fig, diffusion_ax = plt.subplots(
                    figsize=(10, 6)
                )

                diffusion_fig.patch.set_facecolor("#0B1120")
                diffusion_ax.set_facecolor("#0B1120")

                diffusion_pos = nx.spring_layout(
                    active_graph,
                    seed=42,
                    k=0.8
                )

                nx.draw_networkx_edges(
                    active_graph,
                    diffusion_pos,
                    ax=diffusion_ax,
                    edge_color="#475569",
                    alpha=0.4,
                    width=1.3
                )

                diffusion_colors = [
                    "#22C55E" if node in current_active else "#64748B"
                    for node in active_graph.nodes()
                ]

                nx.draw_networkx_nodes(
                    active_graph,
                    diffusion_pos,
                    ax=diffusion_ax,
                    node_color=diffusion_colors,
                    node_size=750,
                    edgecolors="white",
                    linewidths=1
                )

                nx.draw_networkx_labels(
                    active_graph,
                    diffusion_pos,
                    ax=diffusion_ax,
                    font_color="white",
                    font_size=9,
                    font_weight="bold"
                )

                diffusion_ax.set_title(
                    f"Diffusion - Round {round_index}",
                    color="white",
                    fontsize=15
                )

                diffusion_ax.axis("off")

                st.pyplot(diffusion_fig)
                plt.close(diffusion_fig)

                # Plot activation over time
                activation_counts = [
                    len(nodes) for nodes in saved_rounds
                ]

                history_fig, history_ax = plt.subplots(
                    figsize=(9, 3.5)
                )

                history_fig.patch.set_facecolor("#0B1120")
                history_ax.set_facecolor("#0B1120")

                history_ax.plot(
                    range(len(activation_counts)),
                    activation_counts,
                    marker="o",
                    linewidth=2
                )

                history_ax.set_xlabel(
                    "Simulation Round",
                    color="white"
                )
                history_ax.set_ylabel(
                    "Activated Nodes",
                    color="white"
                )
                history_ax.tick_params(colors="white")
                history_ax.grid(alpha=0.2)
                history_ax.set_ylim(bottom=0)

                st.pyplot(history_fig)
                plt.close(history_fig)

                st.caption(
                    "🟢 Activated nodes   ⚫ Inactive nodes"
                )

            else:
                st.info(
                    "Set your simulation parameters and click "
                    "'Run Diffusion Simulation' to begin."
                )

        except Exception as error:
            st.error(f"Could not compare the datasets: {error}")

    else:
        st.info(
            "Upload both CSV files to begin network benchmarking."
        )