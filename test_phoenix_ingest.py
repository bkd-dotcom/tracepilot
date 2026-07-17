import os
from phoenix.otel import register

tp = register(project_name="tracepilot")
print("Tracer Provider configured successfully:", tp)
