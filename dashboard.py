import streamlit as st
import pandas as pd
from datetime import datetime

from aws_scanner import get_ec2_instances
from analyzer import analyze_instances

st.set_page_config(
    page_title="AWS Lab Watchdog",
    page_icon="☁️",
    layout="wide"
)

st.title("☁️ AWS Lab Watchdog")
st.caption("AWS Infrastructure Monitoring Dashboard")

if st.button("🔄 Refresh AWS Data"):
    st.rerun()

try:
    with st.spinner("Scanning AWS regions..."):
        instances = get_ec2_instances()

    warnings = analyze_instances(instances)

    running = sum(
        1 for instance in instances
        if instance["status"] == "running"
    )

    stopped = sum(
        1 for instance in instances
        if instance["status"] == "stopped"
    )

    st.caption(
        f"Last refreshed: {datetime.now().strftime('%d %b %Y, %I:%M:%S %p')}"
    )

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total EC2 Instances", len(instances))
    col2.metric("Running", running)
    col3.metric("Stopped", stopped)
    col4.metric("Warnings", len(warnings))

    st.divider()

    st.subheader("🖥️ EC2 Infrastructure")

    if instances:
        df = pd.DataFrame(instances)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No EC2 instances found in your enabled AWS regions.")

    st.subheader("⚠️ Resource Recommendations")

    if warnings:
        for warning in warnings:
            st.warning(warning)
    else:
        st.success("No EC2 resource warnings detected.")

except Exception as error:
    st.error(f"Unable to load AWS data: {error}")
    st.info(
        "Check your AWS CLI credentials and IAM permissions."
    )
