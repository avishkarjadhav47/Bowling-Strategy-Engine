import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# ── PAGE CONFIG & STYLE ──────────────────────────────────────────────────
st.set_page_config(page_title="AI Bowling Strategy Engine", page_icon="🏏", layout="wide")
st.title("🏏 AI Bowling Strategy Engine")
st.markdown("*Advanced match-up intelligence for targeting and exploiting batsman vulnerabilities.*")

# ── MOCK DATA GENERATOR (Runs if no file uploaded) ───────────────────────
# ── MOCK DATA GENERATOR (Enhanced for Multiple Batsmen) ──────────────────
def generate_mock_data():
    np.random.seed(42)
    lines = ['Outside Off', 'Stumps', 'Down Leg', 'Wide Off']
    lengths = ['Short', 'Good Length', 'Full', 'Yorker']
    bowler_types = ['Right-arm Fast', 'Left-arm Fast', 'Right-arm Legbreak', 'Left-arm Ortho']
    dismissals = ['Caught (Deep)', 'Caught (Behind/Slip)', 'LBW', 'Bowled', 'Not Out']
    
    # Define a roster of distinct batsmen types
    batsmen_profiles = [
        'Virat Kohli (Anchor)', 
        'Rohit Sharma (Puller)', 
        'Suryakumar Yadav (360°)', 
        'Rishabh Pant (Left-Hand Counter)', 
        'Hardik Pandya (Finisher)'
    ]
    
    data = []
    
    # Generate 600 records per batsman to ensure robust statistical variance
    for batsman in batsmen_profiles:
        for _ in range(600):
            ln = np.random.choice(lines, p=[0.4, 0.3, 0.2, 0.1])
            lg = np.random.choice(lengths, p=[0.25, 0.4, 0.25, 0.1])
            b_type = np.random.choice(bowler_types)
            phase = np.random.choice(['Powerplay', 'Middle Overs', 'Death Overs'], p=[0.3, 0.5, 0.2])
            
            # Default initialization
            out = False
            d_type = 'Not Out'
            runs = np.random.choice([0, 1, 2, 4, 6], p=[0.45, 0.25, 0.05, 0.15, 0.1])
            
            # 🧠 INJECT DISTINCT SYSTEMATIC VULNERABILITIES PER PLAYER
            if batsman == 'Virat Kohli (Anchor)':
                if ln == 'Outside Off' and lg == 'Full' and np.random.rand() < 0.22:
                    out, d_type, runs = True, 'Caught (Behind/Slip)', 0
                elif ln == 'Wide Off' and np.random.rand() < 0.15:
                    out, d_type, runs = True, 'Caught (Behind/Slip)', 0

            elif batsman == 'Rohit Sharma (Puller)':
                if ln == 'Outside Off' and lg == 'Short':
                    runs = np.random.choice([4, 6], p=[0.4, 0.6])
                    if np.random.rand() < 0.18:
                        out, d_type, runs = True, 'Caught (Deep)', 0
                elif ln == 'Stumps' and lg == 'Yorker' and np.random.rand() < 0.20:
                    out, d_type, runs = True, 'LBW', 0

            elif batsman == 'Suryakumar Yadav (360°)':
                if ln == 'Stumps' and lg == 'Yorker' and np.random.rand() < 0.25:
                    out, d_type, runs = True, 'Bowled', 0
                elif ln == 'Wide Off' and lg == 'Good Length' and np.random.rand() < 0.15:
                    out, d_type, runs = True, 'Caught (Deep)', 0

            elif batsman == 'Rishabh Pant (Left-Hand Counter)':
                if b_type == 'Left-arm Ortho' and ln == 'Outside Off' and np.random.rand() < 0.20:
                    out, d_type, runs = True, 'Caught (Deep)', 0
                elif ln == 'Stumps' and lg == 'Full' and np.random.rand() < 0.18:
                    out, d_type, runs = True, 'LBW', 0

            elif batsman == 'Hardik Pandya (Finisher)':
                if ln == 'Outside Off' and lg == 'Good Length' and np.random.rand() < 0.18:
                    out, d_type, runs = True, 'Caught (Behind/Slip)', 0
                elif ln == 'Stumps' and lg == 'Yorker' and np.random.rand() < 0.15:
                    out, d_type, runs = True, 'Bowled', 0
            
            # Fallback random generator
            if not out and np.random.rand() < 0.03:
                out = True
                d_type = np.random.choice(dismissals[:-1])
                runs = 0

            data.append([batsman, b_type, ln, lg, runs, out, d_type, phase])
            
    # ── CRITICAL FIX: This return statement must be indented exactly 4 spaces ──
    return pd.DataFrame(data, columns=['batsman', 'bowler_type', 'line', 'length', 'runs', 'is_out', 'dismissal_type', 'match_phase'])
    
    data = []
    for _ in range(800):  # Increased sample size for better statistical variance
        ln = np.random.choice(lines, p=[0.4, 0.3, 0.2, 0.1])
        lg = np.random.choice(lengths, p=[0.25, 0.4, 0.25, 0.1])
        b_type = np.random.choice(bowler_types)
        phase = np.random.choice(['Powerplay', 'Middle Overs', 'Death Overs'], p=[0.3, 0.5, 0.2])
        
        # Inject systematic vulnerabilities for the AI engine to discover
        if ln == 'Outside Off' and lg == 'Full' and np.random.rand() < 0.18:
            out = True
            d_type = 'Caught (Behind/Slip)'
            runs = 0
        elif ln == 'Stumps' and lg == 'Yorker' and np.random.rand() < 0.22:
            out = True
            d_type = 'Bowled'
            runs = 0
        else:
            out = np.random.choice([True, False], p=[0.04, 0.96])
            d_type = np.random.choice(dismissals[:-1]) if out else 'Not Out'
            runs = np.random.choice([0, 1, 2, 4, 6], p=[0.45, 0.25, 0.05, 0.15, 0.1])
            
        data.append(["Batsman Pro", b_type, ln, lg, runs, out, d_type, phase])
        
    return pd.DataFrame(data, columns=['batsman', 'bowler_type', 'line', 'length', 'runs', 'is_out', 'dismissal_type', 'match_phase'])

# ── DATA LOADING ─────────────────────────────────────────────────────────
st.sidebar.title("📁 Data Ingestion")
uploaded_file = st.sidebar.file_uploader("Upload batsman_data.csv", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.sidebar.success("Custom data loaded!")
else:
    df = generate_mock_data()
    st.sidebar.info("Using simulated profile: 'Batsman Pro'")

# ── STRATEGIC FILTERS ────────────────────────────────────────────────────
st.sidebar.title("🎛️ Strategic Filters")
selected_batsman = st.sidebar.selectbox("Select Batsman", df['batsman'].unique())
df_filtered = df[df['batsman'] == selected_batsman]

# Filter by upcoming bowler asset
bowler_options = ['All Bowler Types'] + list(df_filtered['bowler_type'].unique())
selected_bowler = st.sidebar.selectbox("Our Bowler Type", bowler_options)
if selected_bowler != 'All Bowler Types':
    df_filtered = df_filtered[df_filtered['bowler_type'] == selected_bowler]

# Filter by Match Phase
phase_options = ['All Phases'] + list(df_filtered['match_phase'].unique())
selected_phase = st.sidebar.selectbox("Match Phase", phase_options)
if selected_phase != 'All Phases':
    df_filtered = df_filtered[df_filtered['match_phase'] == selected_phase]

# ── TRAP SIMULATOR INPUTS (SIDEBAR) ──────────────────────────────────────
st.sidebar.markdown("---")
st.sidebar.subheader("🎯 Trap Simulator Setup")
sim_line = st.sidebar.selectbox("Simulate Line", df_filtered['line'].unique())
sim_length = st.sidebar.selectbox("Simulate Length", df_filtered['length'].unique())

# ── PERFORMANCE SUMMARY ──────────────────────────────────────────────────
st.header("👤 Player Profile Overview")
total_balls = len(df_filtered)
total_runs = df_filtered['runs'].sum()
dismissals_count = df_filtered['is_out'].sum()
strike_rate = round((total_runs / total_balls) * 100, 1) if total_balls > 0 else 0
batting_avg = round(total_runs / dismissals_count, 1) if dismissals_count > 0 else total_runs

m1, m2, m3, m4 = st.columns(4)
m1.metric("Balls Faced", total_balls)
m2.metric("Runs Scored", total_runs)
m3.metric("Batting Average", batting_avg)
m4.metric("Strike Rate", f"{strike_rate}")

# ── AI RECOMMENDED BOWLING PLAN ─────────────────────────────────────────
st.markdown("---")
st.header("🧠 AI Recommended Bowling Plan")

# Calculate dismissal probability and economy by zone
zone_stats = (
    df_filtered.groupby(['line', 'length'])
    .agg(
        balls=('is_out', 'count'),
        dismissals=('is_out', 'sum'),
        runs=('runs', 'sum')
    )
    .reset_index()
)

zone_stats['Dismissal %'] = round(zone_stats['dismissals'] / zone_stats['balls'] * 100, 1)
zone_stats['Economy'] = round(zone_stats['runs'] / zone_stats['balls'], 2)

# Best trap = highest dismissal rate, then lowest economy
best_zone = zone_stats.sort_values(['Dismissal %', 'Economy'], ascending=[False, True]).head(1)

if not best_zone.empty:
    line = best_zone.iloc[0]['line']
    length = best_zone.iloc[0]['length']
    dismiss_pct = best_zone.iloc[0]['Dismissal %']
    economy = best_zone.iloc[0]['Economy']

    st.success(
        f"""
        🎯 **Recommended Attack Plan**
        
        Bowl **{length}** deliveries on **{line}**.
        
        • Dismissal Probability: **{dismiss_pct}%** • Expected Runs Per Ball (Economy): **{economy}**
        
        *This is currently the most statistically effective zone against the selected batsman.*
        """
    )

    st.subheader("📊 Top 5 Strategic Bowling Zones")
    st.dataframe(
        zone_stats.sort_values(['Dismissal %', 'Economy'], ascending=[False, True])
        .rename(columns={'line': 'Line', 'length': 'Length', 'balls': 'Balls Faced', 'dismissals': 'Dismissals Total'})
        .head(5),
        use_container_width=True,
        hide_index=True
    )

# ── WEAKNESS ANALYSIS (DISMISSALS VISUALS) ───────────────────────────────
st.markdown("---")
st.header("🏹 Vulnerability Heatmaps")

outs_df = df_filtered[df_filtered['is_out'] == True]

if outs_df.empty:
    st.warning("No dismissal data available for the selected filters.")
else:
    left_col, right_col = st.columns(2)
    
    with left_col:
        st.subheader("Dismissal Densities: Line vs Length")
        heatmap_data = outs_df.groupby(['length', 'line']).size().reset_index(name='Dismissals')
        fig_heat = px.density_heatmap(
            heatmap_data, 
            x='line', 
            y='length', 
            z='Dismissals',
            category_orders={"length": ["Short", "Good Length", "Full", "Yorker"],
                             "line": ["Wide Off", "Outside Off", "Stumps", "Down Leg"]},
            color_continuous_scale='Reds',
            text_auto=True
        )
        st.plotly_chart(fig_heat, use_container_width=True)
        
    with right_col:
        st.subheader("Dismissal Mechanism Distribution")
        fig_pie = px.pie(
            outs_df, 
            names='dismissal_type', 
            hole=0.4,
            color_discrete_sequence=px.colors.sequential.Oranges_r
        )
        st.plotly_chart(fig_pie, use_container_width=True)

# ── STRENGTH ANALYSIS (RUN SCORING ZONES) ────────────────────────────────
st.markdown("---")
st.header("🛡️ Boundary Mitigation & Scoring Zones")

left_col2, right_col2 = st.columns(2)

with left_col2:
    st.subheader("Total Runs Scored by Pitch Location")
    runs_grid = df_filtered.groupby(['length', 'line'])['runs'].sum().reset_index(name='Total Runs')
    fig_runs = px.bar(
        runs_grid, 
        x='line', 
        y='Total Runs', 
        color='length',
        barmode='group',
        category_orders={"line": ["Wide Off", "Outside Off", "Stumps", "Down Leg"]}
    )
    st.plotly_chart(fig_runs, use_container_width=True)

with right_col2:
    st.subheader("Dot Ball Percentage by Line")
    # Updated direct boolean matrix evaluation
    dots = (
        df_filtered.groupby('line')['runs']
        .apply(lambda x: round((x == 0).mean() * 100, 1))
        .reset_index(name='Dot %')
    )
    fig_dots = px.bar(
        dots, 
        x='line', 
        y='Dot %', 
        color='Dot %', 
        color_continuous_scale='Greens',
        category_orders={"line": ["Wide Off", "Outside Off", "Stumps", "Down Leg"]}
    )
    st.plotly_chart(fig_dots, use_container_width=True)

# ── TRAP SIMULATOR OUTPUT ────────────────────────────────────────────────
st.markdown("---")
st.header("🔬 Bowling Trap Simulator")
st.markdown("Evaluating real-time projection risk based on custom sidebar setup.")

sim_data = df_filtered[
    (df_filtered['line'] == sim_line) &
    (df_filtered['length'] == sim_length)
]

if len(sim_data) > 0:
    dismiss_prob = round(sim_data['is_out'].mean() * 100, 1)
    expected_runs = round(sim_data['runs'].mean(), 2)

    c1, c2 = st.columns(2)
    c1.metric("Simulated Dismissal Probability", f"{dismiss_prob}%")
    c2.metric("Simulated Expected Runs/Ball", expected_runs)

    if dismiss_prob > 10:
        st.success("🔥 **High-Risk Tactical Option:** High wicket probability. Ideal blueprint for structural breakthroughs.")
    elif expected_runs < 1:
        st.info("🛡️ **Containment Option:** Low boundary scoring yield. Excellent for mounting run-rate pressure.")
    else:
        st.warning("⚠️ **Volatile Danger Zone:** High yield area for the batsman. Avoid line/length deviations here.")
else:
    st.warning("Insufficient specific matchup data to simulate this explicit combination.")