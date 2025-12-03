import os
import logging
from kafka import KafkaConsumer

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)


def get_consumer(group_id: str = "modulo3-group"):
    """
    Cria e retorna um KafkaConsumer configurado a partir de variáveis de ambiente.
    Nenhuma lógica de consumo foi alterada — apenas organização e clareza.
    """

    bootstrap = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "kafka:9092")
    topic = os.getenv("KAFKA_TOPIC", "modulo3-topic")
    username = os.getenv("KAFKA_USERNAME")
    password = os.getenv("KAFKA_PASSWORD")

    consumer_config = {
        "bootstrap_servers": bootstrap.split(","),
        "auto_offset_reset": "earliest",
        "enable_auto_commit": True,
        "group_id": group_id,
        "consumer_timeout_ms": 1000,  
    }
    if username and password:
        logger.info("Autenticação SASL/PLAIN detectada. Aplicando credenciais...")
        consumer_config.update({
            "security_protocol": "SASL_PLAINTEXT",
            "sasl_mechanism": "PLAIN",
            "sasl_plain_username": username,
            "sasl_plain_password": password,
        })
    else:
        logger.info("Nenhuma credencial SASL encontrada. Conectando sem autenticação.")
    logger.info(f"Conectando ao Kafka → servidores={bootstrap} | tópico={topic}")
    consumer = KafkaConsumer(topic, **consumer_config)
    return consumer
