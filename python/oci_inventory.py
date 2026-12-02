
import oci
from oci.exceptions import ConfigFileNotFound, ServiceError


def main():
    try:
        # Load the existing OCI CLI configuration
        config = oci.config.from_file()

        # Validate configuration and API signing key
        oci.config.validate_config(config)

        compartment_id = config["tenancy"]

        # Connect to OCI Networking service
        network_client = oci.core.VirtualNetworkClient(config)

        print("\nConnecting to Oracle Cloud Infrastructure...")
        print(f"Region: {config['region']}")

        # Retrieve all VCNs in the tenancy
        vcn_response = oci.pagination.list_call_get_all_results(
            network_client.list_vcns,
            compartment_id
        )

        vcns = vcn_response.data

        if not vcns:
            print("\nNo VCNs found.")
            return

        print(f"\nFound {len(vcns)} VCN(s)\n")

        for vcn in vcns:
            print("=" * 55)
            print(f"VCN Name : {vcn.display_name}")
            print(f"CIDR     : {vcn.cidr_block}")
            print(f"State    : {vcn.lifecycle_state}")

            # Retrieve subnets belonging to this VCN
            subnet_response = oci.pagination.list_call_get_all_results(
                network_client.list_subnets,
                compartment_id,
                vcn_id=vcn.id
            )

            subnets = subnet_response.data

            if not subnets:
                print("Subnets  : None found")
                continue

            print(f"\nSubnets ({len(subnets)}):")

            for subnet in subnets:
                print(
                    f"  - {subnet.display_name} | "
                    f"CIDR: {subnet.cidr_block} | "
                    f"State: {subnet.lifecycle_state}"
                )

        print("\nOCI inventory completed successfully.")

    except ConfigFileNotFound:
        print("ERROR: OCI configuration file was not found.")

    except ServiceError as error:
        print(f"OCI API ERROR: {error.status} - {error.message}")
        print(f"Request ID: {error.request_id}")

    except Exception as error:
        print(f"UNEXPECTED ERROR: {error}")


if __name__ == "__main__":
    main()
