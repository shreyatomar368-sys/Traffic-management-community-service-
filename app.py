

# import streamlit as st
# import pandas as pd
# import numpy as np
# import time
# from datetime import datetime
# from sklearn.tree import DecisionTreeClassifier

# # =====================================================
# # PAGE CONFIGURATION
# # =====================================================

# st.set_page_config(
#     page_title="Smart Traffic Management System",
#     page_icon="🚦",
#     layout="wide"
# )

# LANES = ["North", "South", "East", "West"]
# COLORS = {
#     "North": "#38bdf8",
#     "South": "#a78bfa",
#     "East": "#f59e0b",
#     "West": "#34d399"
# }

# # =====================================================
# # SESSION STATE
# # =====================================================

# defaults = {
#     "counts": {"North": 8, "South": 3, "East": 15, "West": 5},
#     "traffic_history": [],
#     "active_lane": "North",
#     "last_lane": None,
#     "signal_phase": "GREEN",
#     "phase_started": time.time(),
#     "green_duration": 15,
#     "yellow_duration": 3,
#     "emergency_lane": None,
#     "emergency_type": "Ambulance",
#     "simulation_running": False,
#     "last_decision": "No signal decision yet"
# }

# for key, value in defaults.items():
#     if key not in st.session_state:
#         st.session_state[key] = value

# # =====================================================
# # DESIGN
# # =====================================================

# st.markdown("""
# <style>
# .stApp {
#     background: #0b1220;
#     color: #f8fafc;
# }
# .block-container {
#     padding-top: 1.5rem;
#     padding-bottom: 2rem;
# }
# h1, h2, h3, p, label {
#     color: #f8fafc;
# }
# [data-testid="stMetric"] {
#     background: #172338;
#     border: 1px solid #263751;
#     padding: 16px;
#     border-radius: 12px;
# }
# div.stButton > button {
#     border-radius: 9px;
#     font-weight: 600;
#     min-height: 42px;
# }
# section[data-testid="stSidebar"] {
#     background: #111c2e;
# }
# .signal-card {
#     background: #172338;
#     border: 1px solid #30435e;
#     border-radius: 14px;
#     padding: 16px;
#     text-align: center;
# }
# .small-note {
#     color: #aabbd0;
#     font-size: 13px;
# }
# </style>
# """, unsafe_allow_html=True)

# # =====================================================
# # TRAFFIC FUNCTIONS
# # =====================================================

# def classify_traffic(count, low_limit, medium_limit):
#     if count <= low_limit:
#         return "LOW"
#     elif count <= medium_limit:
#         return "MEDIUM"
#     return "HIGH"


# def calculate_green_time(count, maximum, minimum_time, maximum_time):
#     if maximum <= 0:
#         return minimum_time
#     duration = minimum_time + (count / maximum) * (
#         maximum_time - minimum_time
#     )
#     return int(round(max(minimum_time, min(duration, maximum_time))))


# def choose_busiest_lane(counts):
#     highest = max(counts.values())
#     tied = [lane for lane in LANES if counts[lane] == highest]

#     previous = st.session_state.last_lane
#     if previous in LANES and len(tied) > 1:
#         start = (LANES.index(previous) + 1) % len(LANES)
#         rotation = LANES[start:] + LANES[:start]
#         for lane in rotation:
#             if lane in tied:
#                 return lane

#     return tied[0]


# def add_history(lane, count, density, green_time, reason):
#     st.session_state.traffic_history.insert(0, {
#         "Date & Time": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
#         "Selected Road": lane,
#         "Vehicle Count": count,
#         "Density": density,
#         "Green Time (seconds)": green_time,
#         "Reason": reason
#     })


# # =====================================================
# # MACHINE LEARNING MODEL
# # Demonstration model trained on generated sample data
# # =====================================================

# @st.cache_resource
# def train_prediction_model():
#     rng = np.random.default_rng(42)
#     vehicle_counts = rng.integers(0, 81, size=600)
#     waiting_times = rng.integers(0, 181, size=600)
#     previous_counts = rng.integers(0, 81, size=600)

#     labels = []
#     for vehicles, waiting, previous in zip(
#         vehicle_counts, waiting_times, previous_counts
#     ):
#         score = vehicles + (waiting * 0.18) + (previous * 0.15)
#         if score <= 20:
#             labels.append("LOW")
#         elif score <= 65:
#             labels.append("MEDIUM")
#         else:
#             labels.append("HIGH")

#     features = np.column_stack((
#         vehicle_counts, waiting_times, previous_counts
#     ))

#     model = DecisionTreeClassifier(
#         max_depth=5,
#         random_state=42
#     )
#     model.fit(features, labels)
#     return model


# model = train_prediction_model()


# def predict_density(vehicles, waiting, previous):
#     result = model.predict(
#         np.array([[vehicles, waiting, previous]])
#     )
#     return result[0]


# # =====================================================
# # HEADER
# # =====================================================

# st.title("🚦 SMART TRAFFIC MANAGEMENT SYSTEM")
# st.markdown(
#     "### Intelligent Traffic Monitoring • Adaptive Signals • Congestion Analytics"
# )

# st.caption(
#     "Academic prototype | Four-way intersection | Simulated traffic environment"
# )

# st.info(
#     "DEMO MODE: Vehicle counts are entered manually or loaded from sample "
#     "scenarios. Signal operation and emergency priority are simulated."
# )

# # =====================================================
# # SIDEBAR SETTINGS
# # =====================================================

# st.sidebar.title("⚙️ System Settings")

# st.sidebar.subheader("Traffic thresholds")
# low_limit = st.sidebar.number_input(
#     "LOW traffic maximum",
#     min_value=0,
#     max_value=100,
#     value=5
# )

# medium_limit = st.sidebar.number_input(
#     "MEDIUM traffic maximum",
#     min_value=int(low_limit),
#     max_value=150,
#     value=max(12, int(low_limit))
# )

# st.sidebar.subheader("Signal timings")
# minimum_time = st.sidebar.slider(
#     "Minimum green duration (seconds)", 5, 30, 10
# )
# maximum_time = st.sidebar.slider(
#     "Maximum green duration (seconds)",
#     min_value=max(20, minimum_time),
#     max_value=90,
#     value=max(60, minimum_time)
# )
# yellow_duration = st.sidebar.slider(
#     "Yellow duration (seconds)", 2, 8, 3
# )

# st.sidebar.divider()
# st.sidebar.subheader("Fog computing demonstration")
# fog_enabled = st.sidebar.toggle(
#     "Enable simulated local processing",
#     value=True
# )

# if fog_enabled:
#     st.sidebar.success("Local fog node: ACTIVE")
# else:
#     st.sidebar.warning("Local fog node: INACTIVE")


# # =====================================================
# # TRAFFIC INPUT
# # =====================================================

# st.header("1. Traffic Monitoring")

# scenarios = {
#     "Heavy Traffic on East Road": {
#         "North": 4, "South": 7, "East": 28, "West": 3
#     },
#     "Medium Traffic on All Roads": {
#         "North": 9, "South": 11, "East": 8, "West": 10
#     },
#     "Empty North Road": {
#         "North": 0, "South": 18, "East": 6, "West": 3
#     },
#     "Low Traffic on All Roads": {
#         "North": 2, "South": 3, "East": 1, "West": 4
#     },
#     "Rush Hour": {
#         "North": 35, "South": 42, "East": 58, "West": 31
#     }
# }

# scenario = st.selectbox(
#     "Load a sample traffic scenario",
#     ["Custom Traffic"] + list(scenarios.keys())
# )

# if st.button("Load Selected Scenario"):
#     if scenario != "Custom Traffic":
#         st.session_state.counts = scenarios[scenario].copy()
#         st.rerun()

# input_columns = st.columns(4)

# for index, lane in enumerate(LANES):
#     with input_columns[index]:
#         st.markdown(f"### {lane} Road")
#         new_count = st.number_input(
#             "Waiting vehicles",
#             min_value=0,
#             max_value=200,
#             value=int(st.session_state.counts[lane]),
#             key=f"vehicle_input_{lane}"
#         )
#         st.session_state.counts[lane] = new_count

# counts = st.session_state.counts
# total_vehicles = sum(counts.values())
# maximum_count = max(counts.values())

# st.divider()

# # =====================================================
# # TRAFFIC ANALYSIS
# # =====================================================

# st.header("2. Traffic Density Analysis")

# busy_lane = max(counts, key=counts.get)
# highest_density = classify_traffic(
#     maximum_count, low_limit, medium_limit
# )

# metric1, metric2, metric3, metric4 = st.columns(4)
# metric1.metric("Total Vehicles", total_vehicles)
# metric2.metric("Busiest Road", busy_lane)
# metric3.metric("Highest Density", highest_density)
# metric4.metric("Roads Monitored", "4")

# analysis_rows = []

# for lane in LANES:
#     count = counts[lane]
#     density = classify_traffic(count, low_limit, medium_limit)
#     green = calculate_green_time(
#         count, maximum_count, minimum_time, maximum_time
#     )

#     analysis_rows.append({
#         "Road": lane,
#         "Vehicles": count,
#         "Traffic Density": density,
#         "Suggested Green Time (seconds)": green
#     })

# analysis_df = pd.DataFrame(analysis_rows)

# st.subheader("Road-wise traffic report")
# st.dataframe(
#     analysis_df,
#     width="stretch",
#     hide_index=True
# )

# chart_col1, chart_col2 = st.columns(2)

# with chart_col1:
#     st.subheader("Vehicle count by road")
#     st.bar_chart(
#         pd.DataFrame({
#             "Vehicles": counts
#         })
#     )

# with chart_col2:
#     st.subheader("Traffic density distribution")
#     density_counts = analysis_df["Traffic Density"].value_counts()
#     st.bar_chart(density_counts)


# # =====================================================
# # EMERGENCY VEHICLE PRIORITY
# # =====================================================

# st.divider()
# st.header("3. Emergency Vehicle Priority")

# st.write(
#     "Select an emergency vehicle and the road it is approaching from. "
#     "The simulation will give that road priority."
# )

# emergency_col1, emergency_col2 = st.columns(2)

# with emergency_col1:
#     emergency_type = st.selectbox(
#         "Emergency vehicle",
#         ["Ambulance", "Fire Engine"]
#     )

# with emergency_col2:
#     emergency_lane = st.selectbox(
#         "Emergency vehicle approaching from",
#         LANES
#     )

# emergency_button_col1, emergency_button_col2 = st.columns(2)

# with emergency_button_col1:
#     if st.button("🚑 Activate Emergency Priority", width="stretch"):
#         st.session_state.emergency_type = emergency_type
#         st.session_state.emergency_lane = emergency_lane
#         st.session_state.active_lane = emergency_lane
#         st.session_state.signal_phase = "GREEN"
#         st.session_state.green_duration = max(
#             minimum_time, 15
#         )
#         st.session_state.phase_started = time.time()
#         st.session_state.simulation_running = True
#         st.session_state.last_lane = emergency_lane
#         st.session_state.last_decision = (
#             f"{emergency_type} priority activated for {emergency_lane} Road"
#         )

#         add_history(
#             emergency_lane,
#             counts[emergency_lane],
#             classify_traffic(
#                 counts[emergency_lane], low_limit, medium_limit
#             ),
#             st.session_state.green_duration,
#             f"Emergency priority: {emergency_type}"
#         )
#         st.rerun()

# with emergency_button_col2:
#     if st.button("Cancel Emergency", width="stretch"):
#         st.session_state.emergency_lane = None
#         st.session_state.simulation_running = False
#         st.session_state.signal_phase = "GREEN"
#         st.session_state.last_decision = "Emergency priority cancelled"
#         st.rerun()

# if st.session_state.emergency_lane:
#     st.warning(
#         f"Emergency simulation active: "
#         f"{st.session_state.emergency_type} on "
#         f"{st.session_state.emergency_lane} Road."
#     )


# # =====================================================
# # ADAPTIVE SIGNAL DECISION
# # =====================================================

# st.divider()
# st.header("4. Adaptive Traffic Signal Control")

# st.write(
#     "The system identifies the busiest road and calculates a recommended "
#     "green duration. The signal simulation then runs through its phases."
# )

# if st.button("🚦 RUN ADAPTIVE SIGNAL SYSTEM", width="stretch"):
#     if st.session_state.emergency_lane:
#         selected_lane = st.session_state.emergency_lane
#         reason = f"Emergency priority: {st.session_state.emergency_type}"
#     else:
#         selected_lane = choose_busiest_lane(counts)
#         reason = "Highest vehicle count"

#     green_time = calculate_green_time(
#         counts[selected_lane],
#         maximum_count,
#         minimum_time,
#         maximum_time
#     )

#     st.session_state.active_lane = selected_lane
#     st.session_state.last_lane = selected_lane
#     st.session_state.signal_phase = "GREEN"
#     st.session_state.green_duration = green_time
#     st.session_state.yellow_duration = yellow_duration
#     st.session_state.phase_started = time.time()
#     st.session_state.simulation_running = True
#     st.session_state.last_decision = (
#         f"{selected_lane} Road selected: {reason}"
#     )

#     add_history(
#         selected_lane,
#         counts[selected_lane],
#         classify_traffic(
#             counts[selected_lane], low_limit, medium_limit
#         ),
#         green_time,
#         reason
#     )
#     st.rerun()

# if st.session_state.active_lane:
#     st.success(st.session_state.last_decision)
#     st.metric(
#         "Recommended Green Duration",
#         f"{st.session_state.green_duration} seconds"
#     )

# # =====================================================
# # SIGNAL SIMULATION
# # =====================================================

# st.subheader("Four-way intersection signal display")

# def signal_light(color, active):
#     if active:
#         return f"""
#         <div style="
#             width:28px;height:28px;border-radius:50%;
#             background:{color};
#             margin:6px auto;
#             box-shadow:0 0 12px {color};
#         "></div>
#         """
#     return """
#     <div style="
#         width:28px;height:28px;border-radius:50%;
#         background:#303b4d;
#         margin:6px auto;
#     "></div>
#     """


# def signal_card(lane, phase, remaining):
#     red = phase == "RED"
#     yellow = phase == "YELLOW"
#     green = phase == "GREEN"

#     red_light = signal_light("#ef4444", red)
#     yellow_light = signal_light("#facc15", yellow)
#     green_light = signal_light("#22c55e", green)

#     phase_color = {
#         "RED": "#ef4444",
#         "YELLOW": "#facc15",
#         "GREEN": "#22c55e"
#     }[phase]

#     st.markdown(
#         f"""
#         <div class="signal-card">
#             <h3>{lane} Road</h3>
#             <div style="
#                 background:#080d16;
#                 width:64px;
#                 margin:auto;
#                 padding:5px;
#                 border-radius:18px;
#             ">
#                 {red_light}
#                 {yellow_light}
#                 {green_light}
#             </div>
#             <h4 style="color:{phase_color};">{phase}</h4>
#             <p class="small-note">Time remaining: {remaining}s</p>
#         </div>
#         """,
#         unsafe_allow_html=True
#     )


# def run_signal_display():
#     if not st.session_state.active_lane:
#         st.info("Run the adaptive signal system to start the simulation.")
#         return

#     now = time.time()
#     elapsed = int(now - st.session_state.phase_started)

#     phase = st.session_state.signal_phase
#     active_lane = st.session_state.active_lane

#     if phase == "GREEN":
#         duration = st.session_state.green_duration
#         remaining = max(0, duration - elapsed)

#         if elapsed >= duration:
#             st.session_state.signal_phase = "YELLOW"
#             st.session_state.phase_started = now
#             phase = "YELLOW"
#             remaining = st.session_state.yellow_duration

#     elif phase == "YELLOW":
#         duration = st.session_state.yellow_duration
#         remaining = max(0, duration - elapsed)

#         if elapsed >= duration:
#             st.session_state.signal_phase = "GREEN"
#             st.session_state.active_lane = choose_busiest_lane(counts)
#             st.session_state.last_lane = st.session_state.active_lane
#             st.session_state.green_duration = calculate_green_time(
#                 counts[st.session_state.active_lane],
#                 max(counts.values()),
#                 minimum_time,
#                 maximum_time
#             )
#             st.session_state.phase_started = now
#             phase = "GREEN"
#             active_lane = st.session_state.active_lane
#             remaining = st.session_state.green_duration

#     signal_columns = st.columns(4)

#     for index, lane in enumerate(LANES):
#         if lane == active_lane:
#             lane_phase = phase
#             lane_remaining = remaining
#         else:
#             lane_phase = "RED"
#             lane_remaining = "—"

#         with signal_columns[index]:
#             signal_card(lane, lane_phase, lane_remaining)

#     if st.session_state.simulation_running:
#         st.caption(
#             "Automatic signal simulation is active. "
#             "The display refreshes once per second."
#         )
#     else:
#         st.caption("Signal simulation is paused.")

#     if st.session_state.simulation_running:
#         st.progress(
#             min(1.0, elapsed / max(1, duration))
#         )


# # Use Streamlit's periodic fragment refresh for the countdown.
# if hasattr(st, "fragment"):
#     @st.fragment(run_every="1s")
#     def live_signal_fragment():
#         run_signal_display()

#     live_signal_fragment()
# else:
#     run_signal_display()
#     st.caption(
#         "Your Streamlit version does not support automatic refresh. "
#         "Use the browser refresh button to update the signal display."
#     )

# signal_controls1, signal_controls2 = st.columns(2)

# with signal_controls1:
#     if st.button("Pause Signal Simulation", width="stretch"):
#         st.session_state.simulation_running = False
#         st.rerun()

# with signal_controls2:
#     if st.button("Resume Signal Simulation", width="stretch"):
#         if st.session_state.active_lane:
#             st.session_state.simulation_running = True
#             st.session_state.phase_started = time.time()
#         st.rerun()


# # =====================================================
# # MACHINE LEARNING PREDICTION
# # =====================================================

# st.divider()
# st.header("5. Machine Learning Traffic Prediction")

# st.write(
#     "A demonstration Decision Tree model estimates congestion from "
#     "vehicle count, estimated waiting time and a previous traffic count."
# )

# prediction_columns = st.columns(3)

# with prediction_columns[0]:
#     prediction_vehicles = st.number_input(
#         "Vehicles for prediction",
#         min_value=0,
#         max_value=200,
#         value=int(maximum_count),
#         key="prediction_vehicles"
#     )

# with prediction_columns[1]:
#     waiting_time = st.number_input(
#         "Estimated waiting time (seconds)",
#         min_value=0,
#         max_value=600,
#         value=30
#     )

# with prediction_columns[2]:
#     previous_count = st.number_input(
#         "Previous vehicle count",
#         min_value=0,
#         max_value=200,
#         value=int(maximum_count),
#         key="previous_prediction_count"
#     )

# if st.button("🔍 Predict Traffic Congestion"):
#     prediction = predict_density(
#         prediction_vehicles,
#         waiting_time,
#         previous_count
#     )
#     st.session_state.prediction_result = prediction

# if "prediction_result" in st.session_state:
#     prediction = st.session_state.prediction_result

#     if prediction == "HIGH":
#         st.error(f"Predicted congestion: {prediction}")
#     elif prediction == "MEDIUM":
#         st.warning(f"Predicted congestion: {prediction}")
#     else:
#         st.success(f"Predicted congestion: {prediction}")

#     st.caption(
#         "This is a demonstration model trained on generated sample data. "
#         "Its predictions are not validated against real traffic."
#     )


# # =====================================================
# # ANALYTICS
# # =====================================================

# st.divider()
# st.header("6. Traffic Analytics")

# st.subheader("Traffic distribution")
# st.bar_chart(
#     pd.DataFrame.from_dict(
#         counts, orient="index", columns=["Vehicles"]
#     )
# )

# st.subheader("Estimated congestion by road")
# density_chart = pd.DataFrame({
#     "Road": LANES,
#     "Vehicles": [counts[lane] for lane in LANES]
# }).set_index("Road")

# st.line_chart(density_chart)

# average_vehicles = total_vehicles / len(LANES)
# analytics1, analytics2, analytics3 = st.columns(3)

# analytics1.metric(
#     "Average vehicles per road",
#     f"{average_vehicles:.1f}"
# )
# analytics2.metric(
#     "Maximum road count",
#     maximum_count
# )
# analytics3.metric(
#     "Minimum road count",
#     min(counts.values())
# )


# # =====================================================
# # FOG COMPUTING DEMONSTRATION
# # =====================================================

# st.divider()
# st.header("7. Fog Computing Architecture Demonstration")

# st.write(
#     "This diagram explains how a future deployment could process traffic "
#     "information close to the road intersection."
# )

# fog_col1, fog_col2, fog_col3 = st.columns(3)

# with fog_col1:
#     st.markdown("### 🚗 Traffic Sensors")
#     st.info("Collect vehicle counts and traffic information.")

# with fog_col2:
#     st.markdown("### 🖥️ Fog Node")
#     st.success(
#         "Local processing, density analysis and quick signal decisions."
#     )

# with fog_col3:
#     st.markdown("### ☁️ Cloud Server")
#     st.info(
#         "Long-term storage, reports and central traffic analysis."
#     )

# st.caption(
#     "Architecture demonstration only. No physical fog node or cloud "
#     "infrastructure is connected in this prototype."
# )


# # =====================================================
# # TRAFFIC HISTORY AND DOWNLOAD
# # =====================================================

# st.divider()
# st.header("8. Traffic Signal History & Reports")

# if st.session_state.traffic_history:
#     history_df = pd.DataFrame(
#         st.session_state.traffic_history
#     )

#     st.dataframe(
#         history_df,
#         width="stretch",
#         hide_index=True
#     )

#     csv_data = history_df.to_csv(index=False).encode("utf-8")

#     st.download_button(
#         "📥 Download Traffic History CSV",
#         data=csv_data,
#         file_name="smart_traffic_report.csv",
#         mime="text/csv"
#     )

#     if st.button("Clear Traffic History"):
#         st.session_state.traffic_history = []
#         st.session_state.last_lane = None
#         st.session_state.last_decision = "No signal decision yet"
#         st.rerun()
# else:
#     st.info("No traffic signal decisions have been recorded yet.")


# # =====================================================
# # FOOTER
# # =====================================================

# st.divider()

# st.markdown("""
# <div style="text-align:center; color:#9aabc1; padding:15px;">
#     <h3>SMART TRAFFIC MANAGEMENT SYSTEM</h3>
#     Academic Project Prototype<br>
#     Traffic Monitoring • Adaptive Signal Simulation • Analytics
# </div>
# """, unsafe_allow_html=True)




import time
import numpy as np
import pandas as pd
import streamlit as st
import altair as alt

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Smart Traffic Management System",
    page_icon="🚦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# PREMIUM DARK THEME
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 85% 5%, #172b49 0%, transparent 30%),
        linear-gradient(135deg, #080f1d 0%, #0c1728 55%, #101d31 100%);
    color: #edf4ff;
}

[data-testid="stSidebar"] {
    background: #0a1424;
    border-right: 1px solid #243650;
}

[data-testid="stSidebar"] * {
    color: #e8f0fc;
}

.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #f4f8ff;
    margin-bottom: 2px;
}

.subtitle {
    color: #91a7c4;
    font-size: 14px;
    margin-bottom: 24px;
}

.section-title {
    color: #f3f7ff;
    font-size: 21px;
    font-weight: 700;
    margin: 12px 0 14px 0;
}

.traffic-card {
    background: linear-gradient(145deg, #172943, #101e32);
    border: 1px solid #2a405d;
    border-radius: 16px;
    padding: 19px;
    min-height: 145px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.18);
}

.traffic-card .road {
    color: #9db2ce;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
}

.traffic-card .count {
    color: #ffffff;
    font-size: 35px;
    font-weight: 800;
    margin: 8px 0 4px 0;
}

.traffic-card .unit {
    color: #91a7c4;
    font-size: 12px;
}

.status-pill {
    display: inline-block;
    padding: 5px 10px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: .5px;
}

.low { background: #123d35; color: #62e6b4; }
.medium { background: #49391b; color: #ffd16a; }
.high { background: #4a242d; color: #ff8795; }

.panel {
    background: #122239;
    border: 1px solid #2a405d;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 14px;
}

.metric-box {
    background: #142740;
    border: 1px solid #2a405d;
    padding: 15px;
    border-radius: 13px;
}

.metric-label {
    color: #94aac6;
    font-size: 12px;
    font-weight: 600;
}

.metric-value {
    color: #ffffff;
    font-size: 26px;
    font-weight: 800;
    margin-top: 5px;
}

.signal-light {
    width: 25px;
    height: 25px;
    border-radius: 50%;
    margin: 7px auto;
    border: 2px solid rgba(255,255,255,.15);
}

.signal-red { background: #ff4355; box-shadow: 0 0 14px #ff4355; }
.signal-yellow { background: #ffc247; box-shadow: 0 0 14px #ffc247; }
.signal-green { background: #36df9b; box-shadow: 0 0 14px #36df9b; }
.signal-off { background: #34445a; }

div.stButton > button {
    border-radius: 10px;
    font-weight: 700;
    min-height: 43px;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(90deg, #2677ef, #4d9cff);
    border: none;
    color: white;
}

[data-testid="stMetric"] {
    background: #142740;
    border: 1px solid #2a405d;
    border-radius: 13px;
    padding: 14px;
}

[data-testid="stMetricLabel"] { color: #9db2ce; }
[data-testid="stMetricValue"] { color: #ffffff; }

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background: #142740;
}

hr {
    border-color: #263b56;
}

footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# =========================================================
# CONSTANTS AND SESSION STATE
# =========================================================

LANES = ["North", "South", "East", "West"]

DEFAULT_COUNTS = {
    "North": 12,
    "South": 28,
    "East": 5,
    "West": 18
}

for key, value in {
    "counts": DEFAULT_COUNTS.copy(),
    "history": [],
    "active_lane": "South",
    "signal_phase": "RED",
    "simulation_running": False,
    "phase_end": 0.0,
    "emergency_lane": None,
    "emergency_type": None,
    "prediction_result": None,
    "last_recommendation": "Select a traffic scenario to begin."
}.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =========================================================
# TRAFFIC LOGIC
# =========================================================

def classify_traffic(count, low_limit=5, medium_limit=12):
    if count <= low_limit:
        return "LOW"
    elif count <= medium_limit:
        return "MEDIUM"
    return "HIGH"


def calculate_green_time(count, maximum=60):
    """Calculate green time based on the vehicle count."""
    return int(np.clip(10 + (count / 200) * maximum, 10, maximum))


def select_lane(counts, current_lane=None):
    """Select the busiest road, rotating ties when possible."""
    highest = max(counts.values())
    tied = [lane for lane in LANES if counts[lane] == highest]

    if current_lane in tied and len(tied) > 1:
        index = tied.index(current_lane)
        return tied[(index + 1) % len(tied)]

    return tied[0]


def get_traffic_color(level):
    return {
        "LOW": "#36df9b",
        "MEDIUM": "#ffc247",
        "HIGH": "#ff6578"
    }.get(level, "#ffffff")


def add_history(lane, counts, green_time, event="Adaptive signal"):
    st.session_state.history.append({
        "Time": time.strftime("%Y-%m-%d %H:%M:%S"),
        "Event": event,
        "Selected Road": lane,
        "North": counts["North"],
        "South": counts["South"],
        "East": counts["East"],
        "West": counts["West"],
        "Green Time (sec)": green_time
    })


# =========================================================
# MACHINE LEARNING MODEL
# =========================================================

@st.cache_resource
def train_model():
    rng = np.random.default_rng(42)

    vehicle_count = rng.integers(0, 201, 1200)
    waiting_time = rng.integers(0, 181, 1200)
    previous_count = rng.integers(0, 201, 1200)

    features = pd.DataFrame({
        "vehicle_count": vehicle_count,
        "waiting_time": waiting_time,
        "previous_count": previous_count
    })

    labels = []
    for vehicles, waiting in zip(vehicle_count, waiting_time):
        if vehicles > 70 or waiting > 100:
            labels.append("HIGH")
        elif vehicles > 25 or waiting > 35:
            labels.append("MEDIUM")
        else:
            labels.append("LOW")

    x_train, x_test, y_train, y_test = train_test_split(
        features, labels, test_size=0.2, random_state=42
    )

    model = DecisionTreeClassifier(max_depth=5, random_state=42)
    model.fit(x_train, y_train)

    accuracy = accuracy_score(y_test, model.predict(x_test))
    return model, accuracy


model, model_accuracy = train_model()


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:
    st.markdown("## 🚦 SMART TRAFFIC")
    st.caption("INTELLIGENT CONTROL SYSTEM")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Overview",
            "🚦 Traffic Control",
            "🧠 ML Prediction",
            "📊 Analytics",
            "☁️ Fog Architecture"
        ],
        label_visibility="visible"
    )

    st.divider()

    st.markdown("### ⚙️ Signal Settings")

    low_limit = st.number_input(
        "Low traffic maximum",
        min_value=0,
        max_value=100,
        value=5
    )

    medium_limit = st.number_input(
        "Medium traffic maximum",
        min_value=int(low_limit),
        max_value=150,
        value=max(12, int(low_limit))
    )

    maximum_green = st.slider(
        "Maximum green time (seconds)",
        min_value=20,
        max_value=120,
        value=60
    )

    st.divider()
    st.markdown("**System status**")
    st.success("Dashboard is running")
    st.caption("Prototype • Simulated traffic data")


# =========================================================
# HEADER
# =========================================================

st.markdown(
    '<div class="main-title">TRAFFIC CONTROL CENTER</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Smart Traffic Management System | '
    'Fog Computing + Machine Learning</div>',
    unsafe_allow_html=True
)


# =========================================================
# OVERVIEW PAGE
# =========================================================

if page == "🏠 Overview":

    st.markdown('<div class="section-title">Live Traffic Overview</div>',
                unsafe_allow_html=True)

    total_vehicles = sum(st.session_state.counts.values())
    high_roads = sum(
        classify_traffic(v, low_limit, medium_limit) == "HIGH"
        for v in st.session_state.counts.values()
    )

    metric1, metric2, metric3 = st.columns(3)
    metric1.metric("Total Vehicles", total_vehicles)
    metric2.metric("Roads Monitored", 4)
    metric3.metric("High Congestion Roads", high_roads)

    st.markdown("### Road-wise Traffic Density")

    columns = st.columns(4)

    for column, lane in zip(columns, LANES):
        count = st.session_state.counts[lane]
        level = classify_traffic(count, low_limit, medium_limit)
        color = get_traffic_color(level)
        css_class = level.lower()

        with column:
            st.markdown(f"""
            <div class="traffic-card">
                <div class="road">{lane.upper()} ROAD</div>
                <div class="count">{count}</div>
                <div class="unit">vehicles detected</div>
                <br>
                <span class="status-pill {css_class}">{level} TRAFFIC</span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Signal Control Status</div>',
                unsafe_allow_html=True)

    left, right = st.columns([1, 1.5])

    with left:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown("**Current priority road**")
        st.markdown(f"### {st.session_state.active_lane} Road")
        st.markdown(f"**Signal phase:** {st.session_state.signal_phase}")
        if st.session_state.simulation_running:
            st.success("Signal simulation active")
        else:
            st.info("Signal simulation paused")
        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        busiest = select_lane(st.session_state.counts)
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown("**System recommendation**")
        st.markdown(
            f"Give priority to **{busiest} Road** based on its "
            f"current vehicle count of **{st.session_state.counts[busiest]}**."
        )
        st.caption(
            "Recommendation is based on the entered or sample vehicle counts."
        )
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("### Traffic Distribution")

    chart_df = pd.DataFrame({
        "Road": LANES,
        "Vehicles": [st.session_state.counts[lane] for lane in LANES]
    })

    chart = alt.Chart(chart_df).mark_bar(
        cornerRadiusTopLeft=7,
        cornerRadiusTopRight=7
    ).encode(
        x=alt.X("Road:N", sort=LANES, axis=alt.Axis(labelColor="#dbe7f7")),
        y=alt.Y("Vehicles:Q", axis=alt.Axis(labelColor="#dbe7f7")),
        color=alt.Color(
            "Road:N",
            scale=alt.Scale(
                domain=LANES,
                range=["#4b9cff", "#36dfb0", "#a78bfa", "#ffc247"]
            ),
            legend=None
        ),
        tooltip=["Road", "Vehicles"]
    ).properties(height=260).configure_view(
        strokeOpacity=0
    ).configure_axis(
        gridColor="#2a405d",
        domainColor="#2a405d"
    )

    st.altair_chart(chart, use_container_width=True)

    st.info("Go to Traffic Control to enter vehicle counts and manage signals.")


# =========================================================
# TRAFFIC CONTROL PAGE
# =========================================================

elif page == "🚦 Traffic Control":

    st.markdown('<div class="section-title">Traffic Input & Control</div>',
                unsafe_allow_html=True)

    st.write("Enter the number of vehicles on each road, or load a sample scenario.")

    scenarios = {
        "Custom": {"North": 12, "South": 28, "East": 5, "West": 18},
        "Rush Hour": {"North": 75, "South": 120, "East": 95, "West": 60},
        "Heavy Traffic on East Road": {"North": 4, "South": 7, "East": 28, "West": 3},
        "Medium Traffic on All Roads": {"North": 10, "South": 11, "East": 9, "West": 12},
        "Empty North Road": {"North": 0, "South": 20, "East": 15, "West": 10},
        "Low Traffic on All Roads": {"North": 2, "South": 3, "East": 4, "West": 1}
    }

    scenario = st.selectbox("Choose a traffic scenario", list(scenarios.keys()))

    if st.button("Load Selected Scenario", use_container_width=True):
        st.session_state.counts = scenarios[scenario].copy()
        st.success(f"{scenario} scenario loaded.")
        st.rerun()

    st.divider()
    st.markdown("### Enter Vehicle Counts")

    input_columns = st.columns(4)
    new_counts = {}

    for column, lane in zip(input_columns, LANES):
        with column:
            new_counts[lane] = st.number_input(
                f"{lane} Road",
                min_value=0,
                max_value=500,
                value=int(st.session_state.counts[lane]),
                step=1,
                key=f"input_{lane}"
            )

    if st.button("Update Traffic Counts", type="primary", use_container_width=True):
        st.session_state.counts = new_counts.copy()
        st.success("Traffic counts updated successfully.")
        st.rerun()

    st.divider()
    st.markdown("### Adaptive Signal Management")

    busiest_lane = select_lane(st.session_state.counts)
    busiest_count = st.session_state.counts[busiest_lane]
    recommended_time = calculate_green_time(busiest_count, maximum_green)

    st.markdown(
        f"**Recommended priority:** {busiest_lane} Road "
        f"({busiest_count} vehicles)"
    )
    st.markdown(f"**Suggested green duration:** {recommended_time} seconds")

    start_col, pause_col = st.columns(2)

    with start_col:
        if st.button("▶ Activate Adaptive Signal", type="primary",
                     use_container_width=True):
            if st.session_state.emergency_lane:
                chosen_lane = st.session_state.emergency_lane
                green_time = maximum_green
                event = f"{st.session_state.emergency_type} priority"
            else:
                chosen_lane = busiest_lane
                green_time = recommended_time
                event = "Adaptive signal"

            st.session_state.active_lane = chosen_lane
            st.session_state.signal_phase = "GREEN"
            st.session_state.simulation_running = True
            st.session_state.phase_end = time.time() + green_time
            st.session_state.last_recommendation = (
                f"{chosen_lane} Road selected for {green_time} seconds."
            )

            add_history(
                chosen_lane,
                st.session_state.counts,
                green_time,
                event
            )
            st.rerun()

    with pause_col:
        if st.button("⏸ Pause Signal", use_container_width=True):
            st.session_state.simulation_running = False
            st.session_state.signal_phase = "RED"
            st.rerun()

    st.markdown("### Signal Display")

    # Signal cycle refreshes once per second on supported Streamlit versions.
    def signal_panel():
        if st.session_state.simulation_running:
            remaining = max(
                0,
                int(st.session_state.phase_end - time.time())
            )

            if remaining <= 0:
                if st.session_state.signal_phase == "GREEN":
                    st.session_state.signal_phase = "YELLOW"
                    st.session_state.phase_end = time.time() + 3
                    remaining = 3
                else:
                    next_lane = select_lane(
                        st.session_state.counts,
                        st.session_state.active_lane
                    )
                    st.session_state.active_lane = next_lane
                    st.session_state.signal_phase = "GREEN"
                    next_time = calculate_green_time(
                        st.session_state.counts[next_lane],
                        maximum_green
                    )
                    st.session_state.phase_end = time.time() + next_time
                    remaining = next_time
        else:
            remaining = 0

        active = st.session_state.active_lane
        phase = st.session_state.signal_phase

        signal_columns = st.columns(4)

        for column, lane in zip(signal_columns, LANES):
            with column:
                is_active = lane == active and st.session_state.simulation_running

                red_class = "signal-red" if (not is_active or phase == "RED") else "signal-off"
                yellow_class = "signal-yellow" if (is_active and phase == "YELLOW") else "signal-off"
                green_class = "signal-green" if (is_active and phase == "GREEN") else "signal-off"

                st.markdown(f"""
                <div class="panel" style="text-align:center;">
                    <b>{lane.upper()} ROAD</b>
                    <div class="signal-light {red_class}"></div>
                    <div class="signal-light {yellow_class}"></div>
                    <div class="signal-light {green_class}"></div>
                    <small style="color:#9db2ce;">
                        {"ACTIVE" if is_active else "WAITING"}
                    </small>
                </div>
                """, unsafe_allow_html=True)

        if st.session_state.simulation_running:
            st.success(
                f"{active} Road: {phase} — {remaining} seconds remaining"
            )
            st.progress(min(1.0, remaining / max(1, maximum_green)))
        else:
            st.info("Signal simulation is paused. Activate the adaptive signal to begin.")

    if hasattr(st, "fragment"):
        @st.fragment(run_every="1s")
        def live_signal_panel():
            signal_panel()

        live_signal_panel()
    else:
        signal_panel()
        st.caption("Automatic one-second refresh requires a recent Streamlit version.")

    st.caption(
        "This is a software simulation of traffic signals, not a connection to real road lights."
    )

    st.divider()
    st.markdown("### Emergency Vehicle Priority")

    emergency_col1, emergency_col2 = st.columns(2)

    with emergency_col1:
        emergency_type = st.selectbox(
            "Emergency vehicle",
            ["Ambulance", "Fire Engine"]
        )

    with emergency_col2:
        emergency_lane = st.selectbox(
            "Road requiring priority",
            LANES
        )

    emergency_button, clear_button = st.columns(2)

    with emergency_button:
        if st.button("🚨 Activate Emergency Priority",
                     type="primary", use_container_width=True):
            st.session_state.emergency_type = emergency_type
            st.session_state.emergency_lane = emergency_lane
            st.session_state.active_lane = emergency_lane
            st.session_state.signal_phase = "GREEN"
            st.session_state.simulation_running = True
            st.session_state.phase_end = time.time() + maximum_green

            add_history(
                emergency_lane,
                st.session_state.counts,
                maximum_green,
                f"{emergency_type} priority"
            )
            st.success(f"{emergency_type} priority activated for {emergency_lane} Road.")
            st.rerun()

    with clear_button:
        if st.button("Clear Emergency Priority", use_container_width=True):
            st.session_state.emergency_lane = None
            st.session_state.emergency_type = None
            st.info("Emergency priority cleared.")
            st.rerun()


# =========================================================
# MACHINE LEARNING PAGE
# =========================================================

elif page == "🧠 ML Prediction":

    st.markdown('<div class="section-title">Machine Learning Congestion Prediction</div>',
                unsafe_allow_html=True)

    st.write(
        "Enter traffic information to predict whether congestion is LOW, MEDIUM or HIGH."
    )

    st.markdown('<div class="panel">', unsafe_allow_html=True)

    ml_col1, ml_col2, ml_col3 = st.columns(3)

    with ml_col1:
        vehicle_count = st.number_input(
            "Current vehicle count",
            min_value=0,
            max_value=500,
            value=35
        )

    with ml_col2:
        waiting_time = st.number_input(
            "Average waiting time (seconds)",
            min_value=0,
            max_value=600,
            value=40
        )

    with ml_col3:
        previous_count = st.number_input(
            "Previous vehicle count",
            min_value=0,
            max_value=500,
            value=25
        )

    if st.button("Predict Congestion", type="primary", use_container_width=True):
        input_data = pd.DataFrame([{
            "vehicle_count": vehicle_count,
            "waiting_time": waiting_time,
            "previous_count": previous_count
        }])

        prediction = model.predict(input_data)[0]
        st.session_state.prediction_result = prediction

    st.markdown('</div>', unsafe_allow_html=True)

    if st.session_state.prediction_result:
        result = st.session_state.prediction_result
        color = get_traffic_color(result)

        st.markdown(f"""
        <div class="panel">
            <div style="color:#9db2ce;font-size:13px;font-weight:700;">
                MACHINE LEARNING RESULT
            </div>
            <div style="font-size:34px;font-weight:800;color:{color};margin-top:8px;">
                {result} CONGESTION
            </div>
            <div style="color:#9db2ce;">
                Predicted category based on the entered traffic information.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.metric("Model test accuracy", f"{model_accuracy * 100:.1f}%")

    st.info(
        "Project limitation: This Decision Tree model is trained on generated "
        "sample data for demonstration. Its test accuracy is not evidence of "
        "real-world traffic prediction performance."
    )


# =========================================================
# ANALYTICS PAGE
# =========================================================

elif page == "📊 Analytics":

    st.markdown('<div class="section-title">Traffic Analytics & Reports</div>',
                unsafe_allow_html=True)

    chart_df = pd.DataFrame({
        "Road": LANES,
        "Vehicles": [st.session_state.counts[lane] for lane in LANES],
        "Density": [
            classify_traffic(
                st.session_state.counts[lane],
                low_limit,
                medium_limit
            )
            for lane in LANES
        ]
    })

    st.markdown("### Current Traffic Comparison")
    st.dataframe(chart_df, hide_index=True, use_container_width=True)

    bar_chart = alt.Chart(chart_df).mark_bar(
        cornerRadiusTopLeft=7,
        cornerRadiusTopRight=7
    ).encode(
        x=alt.X("Road:N", sort=LANES),
        y="Vehicles:Q",
        color=alt.Color(
            "Density:N",
            scale=alt.Scale(
                domain=["LOW", "MEDIUM", "HIGH"],
                range=["#36df9b", "#ffc247", "#ff6578"]
            )
        ),
        tooltip=["Road", "Vehicles", "Density"]
    ).properties(height=300)

    st.altair_chart(bar_chart, use_container_width=True)

    st.divider()
    st.markdown("### Signal Activity History")

    if st.session_state.history:
        history_df = pd.DataFrame(st.session_state.history)
        st.dataframe(
            history_df,
            hide_index=True,
            use_container_width=True
        )

        csv_data = history_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇ Download Traffic History (CSV)",
            data=csv_data,
            file_name="traffic_management_history.csv",
            mime="text/csv",
            use_container_width=True
        )

        if st.button("Clear Activity History"):
            st.session_state.history = []
            st.rerun()
    else:
        st.info("No signal activity recorded yet. Activate a signal in Traffic Control first.")


# =========================================================
# FOG COMPUTING PAGE
# =========================================================

elif page == "☁️ Fog Architecture":

    st.markdown('<div class="section-title">Fog Computing Architecture</div>',
                unsafe_allow_html=True)

    st.write(
        "This project demonstrates how traffic information can be processed "
        "near the road instead of sending every decision to a distant cloud."
    )

    architecture = [
        ("🚗", "Road / Sensor Layer", "Vehicle counts are entered as sample sensor readings."),
        ("📡", "Fog Processing Layer", "Nearby processing analyses traffic density and selects a priority road."),
        ("🧠", "Machine Learning Layer", "A Decision Tree model demonstrates congestion classification."),
        ("🚦", "Traffic Signal Layer", "The application simulates a signal decision and green-time allocation."),
        ("☁️", "Cloud / Monitoring Layer", "Traffic history and reports can be stored and reviewed.")
    ]

    for emoji, heading, description in architecture:
        st.markdown(f"""
        <div class="panel" style="display:flex;gap:18px;align-items:center;">
            <div style="font-size:30px;">{emoji}</div>
            <div>
                <div style="font-weight:800;color:#f3f7ff;font-size:16px;">
                    {heading}
                </div>
                <div style="color:#9db2ce;font-size:13px;margin-top:4px;">
                    {description}
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.warning(
        "Architecture demonstration only: this prototype does not connect "
        "to physical fog nodes, live cameras, cloud servers or real traffic lights."
    )

    st.markdown("### Benefits of the Proposed Approach")

    benefit1, benefit2, benefit3 = st.columns(3)

    with benefit1:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown("**⚡ Faster response**")
        st.caption("Local processing can reduce dependence on distant servers.")
        st.markdown('</div>', unsafe_allow_html=True)

    with benefit2:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown("**🚦 Adaptive signals**")
        st.caption("Signal time can be adjusted based on traffic density.")
        st.markdown('</div>', unsafe_allow_html=True)

    with benefit3:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown("**📊 Better monitoring**")
        st.caption("Traffic information can support analysis and planning.")
        st.markdown('</div>', unsafe_allow_html=True)


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.markdown(
    "<div style='text-align:center;color:#8298b5;font-size:12px;'>"
    "SMART TRAFFIC MANAGEMENT SYSTEM | Fog Computing + Machine Learning"
    "<br>Academic demonstration prototype"
    "</div>",
    unsafe_allow_html=True
)

