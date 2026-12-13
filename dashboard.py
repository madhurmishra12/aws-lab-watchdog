
import boto3
import streamlit as st
import pandas as pd
from datetime import datetime

from aws_scanner import get_ec2_instances
from ebs_scanner import scan_ebs
from analyzer import analyze_instances
from app_logger import log_scan, log_error


st.set_page_config(
    page_title="AWS Lab Watchdog",
    page_icon="☁️",
    layout="wide"
)


@st.cache_data(ttl=300)
def load_aws_data():
    ec2_global = boto3.client(
        "ec2",
        region_name="us-east-1"
    )

    regions_response = ec2_global.describe_regions(
        AllRegions=False
    )

    regions = [
        region["RegionName"]
        for region in regions_response["Regions"]
    ]

    instances = get_ec2_instances(regions)

    volumes = []

    for region in regions:
        region_volumes = scan_ebs(region)

        for volume in region_volumes:
            volume["region"] = region
            volumes.append(volume)

    return instances, volumes, datetime.now().strftime(
        "%d %b %Y, %I:%M:%S %p"
    )


st.title("☁️ AWS Lab Watchdog")
st.caption("AWS Infrastructure Monitoring Dashboard")

if st.button("🔄 Refresh AWS Data"):
    st.cache_data.clear()

try:
    with st.spinner("Scanning AWS regions and resources..."):
        instances, volumes, last_refresh = load_aws_data()

    log_scan("Dashboard AWS data loaded successfully.")

    ec2_warnings = analyze_instances(instances)

    unattached_volumes = [
        volume for volume in volumes
        if volume["state"] == "available"
    ]

    running = sum(
        1 for instance in instances
        if instance["status"] == "running"
    )

    stopped = sum(
        1 for instance in instances
        if instance["status"] == "stopped"
    )

    st.caption(f"Last refreshed: {last_refresh}")

    st.divider()

    # Dashboard metrics

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Total EC2", len(instances))
    col2.metric("Running", running)
    col3.metric("Stopped", stopped)
    col4.metric("Total EBS", len(volumes))
    col5.metric("Unattached EBS", len(unattached_volumes))

    st.divider()

    # EC2 infrastructure

    st.subheader("🖥️ EC2 Infrastructure")

    if instances:
        ec2_df = pd.DataFrame(instances)

        st.dataframe(
            ec2_df,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No EC2 instances found.")

    st.divider()

    # EBS infrastructure

    st.subheader("💾 EBS Infrastructure")

    if volumes:
        ebs_df = pd.DataFrame(volumes)

        st.dataframe(
            ebs_df,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No EBS volumes found.")

    st.divider()

    # Resource recommendations

    st.subheader("⚠️ Resource Recommendations")

    total_warnings = len(ec2_warnings) + len(unattached_volumes)

    if ec2_warnings:
        st.markdown("**EC2 Recommendations**")

        for warning in ec2_warnings:
            st.warning(warning)

    if unattached_volumes:
        st.markdown("**EBS Recommendations**")

        for volume in unattached_volumes:
            st.warning(
                f"EBS volume {volume['volume_id']} in "
                f"{volume['region']} is unattached. "
                "Review whether it is still required."
            )

    if total_warnings == 0:
        st.success("No EC2 or EBS resource warnings detected.")

    st.divider()

    st.caption("AWS Lab Watchdog | Infrastructure Monitoring")

except Exception as error:
    log_error(f"Dashboard error: {error}")

    st.error("Unable to load AWS monitoring data.")
    st.info(
        "Check your AWS CLI credentials, IAM permissions, "
        "and AWS service availability."
    )
