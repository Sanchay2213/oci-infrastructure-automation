
import streamlit as st
import oci
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="OCI Automation Dashboard",
    page_icon="☁️",
    layout="wide"
)

st.title("☁️ OCI Infrastructure Dashboard")
st.caption("Automated OCI environment monitoring and inventory")

@st.cache_resource
def get_oci_client():
    config = oci.config.from_file()
    return oci.core.VirtualNetworkClient(config)

try:
    client = get_oci_client()
    st.success("OCI connection successful")

    config = oci.config.from_file()
    compartment_id = config["tenancy"]

    vcn_response = client.list_vcns(
        compartment_id=compartment_id
    )

    vcns = vcn_response.data

    subnet_data = []

    for vcn in vcns:
        response = client.list_subnets(
            compartment_id=compartment_id,
            vcn_id=vcn.id
        )

        for subnet in response.data:
            subnet_data.append({
                "Subnet Name": subnet.display_name,
                "CIDR": subnet.cidr_block,
                "State": subnet.lifecycle_state,
                "Type": "Public" if not subnet.prohibit_public_ip_on_vnic else "Private"
            })

    col1, col2, col3 = st.columns(3)

    col1.metric("Total VCNs", len(vcns))
    col2.metric("Total Subnets", len(subnet_data))
    col3.metric(
        "Available Subnets",
        sum(1 for s in subnet_data if s["State"] == "AVAILABLE")
    )

    st.subheader("VCN Inventory")

    vcn_data = [{
        "VCN Name": vcn.display_name,
        "CIDR": vcn.cidr_block,
        "State": vcn.lifecycle_state
    } for vcn in vcns]

    st.dataframe(
        pd.DataFrame(vcn_data),
        use_container_width=True
    )

    st.subheader("Subnet Inventory")

    subnet_df = pd.DataFrame(subnet_data)
    st.dataframe(subnet_df, use_container_width=True)

    if not subnet_df.empty:
        st.download_button(
            "Download Subnet Report (CSV)",
            subnet_df.to_csv(index=False),
            file_name="oci_subnet_inventory.csv",
            mime="text/csv"
        )

    st.caption(
        f"Last refreshed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )

except Exception as error:
    st.error("OCI connection or inventory retrieval failed.")
    st.exception(error)
