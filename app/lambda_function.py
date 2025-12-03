import time
from app.kafka_client import get_consumer


def lambda_handler(event, context):
    """
    Handler compatível com AWS Lambda para demonstração.

    Observação importante:
    Criar e manter um KafkaConsumer dentro de uma Lambda não é recomendado em produção,
    porque exige execução contínua. Aqui é utilizado apenas para fins didáticos.

    Funcionamento:
      - Inicializa o consumer
      - Consome mensagens por até 5 segundos
      - Exibe cada mensagem no console
      - Retorna a quantidade total consumida
    """

    consumer = get_consumer()
    start_time = time.time()
    consumed_count = 0
    execution_limit = 5  

    try:
        for msg in consumer:

            try:
                if isinstance(msg.value, (bytes, bytearray)):
                    value = msg.value.decode("utf-8")
                else:
                    value = str(msg.value)
            except Exception:
                value = str(msg.value)

            print("A mensagem chegou:", value)
            consumed_count += 1

            if time.time() - start_time > execution_limit:
                break

    except Exception as e:
        print("Erro ao consumir:", e)

    finally:
        try:
            consumer.close()
        except Exception:
            pass

    return {"consumed": consumed_count}
