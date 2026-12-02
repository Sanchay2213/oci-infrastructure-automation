
import oci
from datetime import datetime

# Load OCI configuration
config = oci.config.from_file(
    "~/.oci/config",
    "DEFAULT"
)

# Initialize OCI clients
virtual_network_client = oci.core.VirtualNetworkClient(config)

compartment_id = config["tenancy"]

print("=" * 60)
print("          OCI INFRASTRUCTURE HEALTH MONITOR")
print("=" * 60)

print("Check Time:", datetime.now())
print()

healthy = 0
unhealthy = 0

# Retrieve VCNs
vcns = virtual_network_client.list_vcns(
    compartment_id=compartment_id
).data

print("VCN HEALTH")
print("-" * 60)

for vcn in vcns:
    print(f"VCN Name : {vcn.display_name}")
    print(f"State    : {vcn.lifecycle_state}")

    if vcn.lifecycle_state == "AVAILABLE":
        healthy += 1
        print("Health   : HEALTHY")
    else:
        unhealthy += 1
        print("Health   : WARNING")

    print()

# Retrieve subnets
subnets = virtual_network_client.list_subnets(
    compartment_id=compartment_id
).data

print("SUBNET HEALTH")
print("-" * 60)

for subnet in subnets:
    print(f"Subnet   : {subnet.display_name}")
    print(f"CIDR     : {subnet.cidr_block}")
    print(f"State    : {subnet.lifecycle_state}")

    if subnet.lifecycle_state == "AVAILABLE":
        healthy += 1
        print("Health   : HEALTHY")
    else:
        unhealthy += 1
        print("Health   : WARNING")

    print()

# Summary
print("=" * 60)
print("INFRASTRUCTURE HEALTH SUMMARY")
print("=" * 60)

print("Total VCNs and Subnets :", len(vcns) + len(subnets))
print("Healthy Resources      :", healthy)
print("Unhealthy Resources    :", unhealthy)

if unhealthy == 0:
    print("Overall Status         : HEALTHY")
else:
    print("Overall Status         : WARNING")

print()
print("Health monitoring completed.")
