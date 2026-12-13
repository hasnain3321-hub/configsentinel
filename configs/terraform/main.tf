variable "trusted_ssh_cidr" {
  description = "Authorized administrator network"
  type        = string
  default     = "192.0.2.10/32"
}

resource "aws_security_group" "secure_demo" {
  name        = "configsentinel-secure-demo"
  description = "Restricted administrative access"

  ingress {
    description = "Restricted SSH access"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = [var.trusted_ssh_cidr]
  }
}

resource "aws_kms_key" "storage" {
  description         = "ConfigSentinel storage encryption"
  enable_key_rotation = true
}

resource "aws_s3_bucket" "demo" {
  bucket = "configsentinel-training-example"
}

resource "aws_s3_bucket_public_access_block" "demo" {
  bucket = aws_s3_bucket.demo.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_server_side_encryption_configuration" "demo" {
  bucket = aws_s3_bucket.demo.id

  rule {
    apply_server_side_encryption_by_default {
      kms_master_key_id = aws_kms_key.storage.arn
      sse_algorithm     = "aws:kms"
    }
  }
}
