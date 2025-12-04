import os

os.environ["GRPC_VERBOSITY"] = "info"
os.environ["GRPC_TRACE"] = "http_keepalive"


SERVER_ADDRESS = "localhost"
HOST = "localhost"
PORT = 8081
FEDERATED_PORT = 8082
REPOSITORY_ADDRESS = "http://localhost:9013"
CONTROLLER_ADDRESS = "http://fl-controller-app:5000"
JSON_FILE = "jobs.json"
HM_SECRET_FILE = "secret.txt"
HM_PUBLIC_FILE = "public.txt"
