
import streamlit as st

from aws_scanner import get_ec2_instances
from analyzer import analyze_instances

st.set_page_config(
    page_title="AWS Lab Watchdog",
    page_icon="☁️",
    layout="wide"
)

st.title("AWS Lab Watchdog")

instances = get_ec2_instances()

warnings = analyze_instances(instances)

col1, col2, col3 = st.columns(3)

col1.metric("EC2 Instances", len(instances))

col2.metric(
    "Running Instances",
    sum(1 for i in instances if i["status"] == "running")
)

col3.metric("Warnings", len(warnings))

st.subheader("EC2 Instances")

st.write(instances)

st.subheader("Recommendations")

for warning in warnings:
    st.warning(warning)
