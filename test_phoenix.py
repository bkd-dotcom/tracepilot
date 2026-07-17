import os
from phoenix.client import Client

os.environ.pop("PHOENIX_COLLECTOR_ENDPOINT", None)

client = Client()
print(client.spans.get_spans_dataframe(project_name="tracepilot"))
