resource "aws_security_group" "insecure_demo" {
  name        = "configsentinel-demo"
  description = "Security audit training example"

  ingress {
    description = "Insecure SSH access"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_s3_bucket" "demo" {
  bucket = "configsentinel-training-example"
}

resource "aws_s3_bucket_public_access_block" "demo" {
  bucket = aws_s3_bucket.demo.id

  block_public_acls       = false
  block_public_policy     = false
  ignore_public_acls      = false
  restrict_public_buckets = false
}
