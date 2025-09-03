import re

def remove_xml_tags(text):
  """Removes XML tags from a string.

  Args:
    text: The string to remove XML tags from.

  Returns:
    The string with XML tags removed.
  """
  cleaned_text = re.sub(r"<[^>]+>", "", text)
  return cleaned_text