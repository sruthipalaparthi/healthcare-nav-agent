resource "aws_dynamodb_table" "providers" {
  name         = "hna-providers"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "provider_id"

  attribute {
    name = "provider_id"
    type = "S"
  }
  attribute {
    name = "specialty"
    type = "S"
  }
  attribute {
    name = "zip"
    type = "S"
  }

  global_secondary_index {
    name            = "specialty-zip-index"
    hash_key        = "specialty"
    range_key       = "zip"
    projection_type = "ALL"
  }

  tags = { project = "healthcare-nav-agent" }
}