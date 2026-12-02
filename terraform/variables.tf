variable "tenancy_ocid" {
  description = "OCI Tenancy OCID"
  type        = string
}

variable "region" {
  description = "OCI Region"
  type        = string
  default     = "ap-mumbai-1"
}

variable "project_name" {
  description = "Project identifier"
  type        = string
  default     = "oci-automation"
}