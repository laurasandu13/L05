def is_valid_email(s):
  # Require both symbols for a valid email
  return "@" in s and "." in s
