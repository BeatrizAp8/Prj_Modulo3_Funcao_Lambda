import os
import sys
import time
import signal
from app.kafka_client import get_consumer

running = True


def _handle_signal(sig, frame):
    """Handler para capturar sinais do sistema (SIGINT / SIGTERM)."""
    global running
    print("Sinal recebido. Encerrando o consumidor com segurança...")
    running = False


def consume_loop():
    """Loop contínuo para consumir mensagens do Kafka."""
    consumer = get_consumer()
    print("Consumidor iniciado com sucesso.")
    print("Aguardando mensagens... (Pressione CTRL+C para encerrar)")

    try:
        while running:
            for msg in consumer:
                try:
                    if isinstance(msg.value, (bytes, bytearray)):
                        value = msg.value.decode("utf-8")
                    else:
                        value = str(msg.value)
                except Exception:
                    value = str(msg.value)

                print(f"Mensagem recebida: {value}")

                if not running:
                    break

            time.sleep(0.5)

    except KeyboardInterrupt:
        print("Interrupção via teclado detectada. Encerrando...")

    finally:
        try:
            consumer.close()
        except Exception:
            pass

        print("Consumidor finalizado com sucesso.")


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, _handle_signal)
    signal.signal(signal.SIGINT, _handle_signal)

    consume_loop()

