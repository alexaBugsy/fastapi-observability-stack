import os 
import logging 
from fastapi import FastAPI, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST 
from opentelemetry import trace  
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
#from opentelemetry.exporter.jaeger.thrift import JaegerExporter
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor


#1. Logging setup
log_dir = "C:/temp/fastapi_logs"
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

logging.basicConfig(
    level=logging.INFO, 
    format="%(asctime)s %(levelname)s %(message)s", 
    handlers=[
        logging.FileHandler(os.path.join(log_dir, "app.log")), 
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

#2. Tracing setup
trace.set_tracer_provider(TracerProvider())
#jaeger_exporter = JaegerExporter(agent_host_name='127.0.0.1', agent_port=6831)
#trace.get_tracer_provider() .add_span_processor(BatchSpanProcessor(jaeger_exporter))
#tracer = trace.get_tracer(__name__)
otlp_exporter = OTLPSpanExporter(endpoint="http://host.docker.internal:4317", insecure=True)
trace.get_tracer_provider().add_span_processor(BatchSpanProcessor(otlp_exporter))
tracer = trace.get_tracer(__name__)

#3. Metrics setup
#this is the counter for the "Welcome" page 
REQUEST_COUNT = Counter('app_requests_total', 'Total number of requests to the main page')
HELLO_COUNTER = Counter("hello_requests_total", "Total number of hello requests")

#4. FastAPI app
app = FastAPI()
FastAPIInstrumentor.instrument_app(app)

@app.get("/")
def read_root():
    REQUEST_COUNT.inc()
    return "Tutorial complete! Check Grafana for the data."

@app.get("/hello")
def hello_endpoint():
    HELLO_COUNTER.inc()
    logger.info("Hello endpoint called")
    with tracer.start_as_current_span("hello-handler"): 
        return {"message": "Hello, observability!"}
    
@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

@app.get("/health")
def health():
    return {"status": "ok"}
import os 
import logging 
from fastapi import FastAPI, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST 
from opentelemetry import trace  
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
#from opentelemetry.exporter.jaeger.thrift import JaegerExporter
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor


#1. Logging setup
log_dir = "C:/temp/fastapi_logs"
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

logging.basicConfig(
    level=logging.INFO, 
    format="%(asctime)s %(levelname)s %(message)s", 
    handlers=[
        logging.FileHandler(os.path.join(log_dir, "app.log")), 
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

#2. Tracing setup
trace.set_tracer_provider(TracerProvider())
#jaeger_exporter = JaegerExporter(agent_host_name='127.0.0.1', agent_port=6831)
#trace.get_tracer_provider() .add_span_processor(BatchSpanProcessor(jaeger_exporter))
#tracer = trace.get_tracer(__name__)
otlp_exporter = OTLPSpanExporter(endpoint="http://host.docker.internal:4317", insecure=True)
trace.get_tracer_provider().add_span_processor(BatchSpanProcessor(otlp_exporter))
tracer = trace.get_tracer(__name__)

#3. Metrics setup
#this is the counter for the "Welcome" page 
REQUEST_COUNT = Counter('app_requests_total', 'Total number of requests to the main page')
HELLO_COUNTER = Counter("hello_requests_total", "Total number of hello requests")

#4. FastAPI app
app = FastAPI()
FastAPIInstrumentor.instrument_app(app)

@app.get("/")
def read_root():
    REQUEST_COUNT.inc()
    return "Tutorial complete! Check Grafana for the data."

@app.get("/hello")
def hello_endpoint():
    HELLO_COUNTER.inc()
    logger.info("Hello endpoint called")
    with tracer.start_as_current_span("hello-handler"): 
        return {"message": "Hello, observability!"}
    
@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

@app.get("/health")
def health():
    return {"status": "ok"}


