#!/usr/bin/env python3

import json
import time
import logging
from datetime import datetime, timezone

import paho.mqtt.client as mqtt
from frappy.client import SecopClient

# ------------------------------------------------------------------
# Configuration
# ------------------------------------------------------------------

SECOP_HOST = "lakeshore"
SECOP_PORT = 10767

MQTT_HOST = "mosquitto"
MQTT_PORT = 1883

TOPIC_ROOT = "ics1-sample/cf17"

POLL_INTERVAL = 5

# ------------------------------------------------------------------
# Logging
# ------------------------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

# ------------------------------------------------------------------
# MQTT
# ------------------------------------------------------------------

mqtt_client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2
)

time.sleep(5)

while True:
    try:
        mqtt_client.connect(MQTT_HOST, MQTT_PORT, 60)
        print("Connected to MQTT")
        break

    except Exception as e:
        print("MQTT not ready:", e)
        time.sleep(5)

mqtt_client.loop_start()

# ------------------------------------------------------------------
# SECOP
# ------------------------------------------------------------------

logging.info(
    f"Connecting to SECOP node {SECOP_HOST}:{SECOP_PORT}"
)

sec = SecopClient(f"{SECOP_HOST}:{SECOP_PORT}")
sec.connect()

logging.info("Connected")


def publish_json(topic, payload):
    mqtt_client.publish(
        topic,
        json.dumps(payload, default=str),
        qos=1,
        retain=True
    )


def publish_value(module_name, parameter_name, value):
    topic = f"{TOPIC_ROOT}/{module_name}/{parameter_name}"
    
    if parameter_name == "status":
        payload = {
            "timestamp": datetime.fromtimestamp(value.timestamp, tz=timezone.utc).isoformat(),
            "module": module_name,
            "parameter": parameter_name,
            "status_code": value.value[0],
            "status_message": value.value[1],
            
        }
    else:
        payload = {
            "timestamp": datetime.fromtimestamp(value.timestamp, tz=timezone.utc).isoformat(),
            "module": module_name,
            "parameter": parameter_name,
            "value": float(value.value)
        }
        
    publish_json(topic, payload)


def publish_metadata(module_name, description):

    topic = f"{TOPIC_ROOT}/{module_name}/meta"

    payload = {
        "timestamp": datetime.utcnow().isoformat(),
        "description": description
    }

    publish_json(topic, payload)


# ------------------------------------------------------------------
# Publish node description once
# ------------------------------------------------------------------

logging.info("Publishing metadata")

for module_name, module_desc in sec.modules.items():

    publish_metadata(
        module_name,
        module_desc
    )

# ------------------------------------------------------------------
# Poll forever
# ------------------------------------------------------------------

while True:

    for module_name, module_desc in sec.modules.items():

        try:

            parameters = module_desc.get(
                "parameters",
                {}
            )

            for parameter_name in parameters:

                try:

                    value = sec.getParameter(
                        module_name,
                        parameter_name
                    )

                    publish_value(
                        module_name,
                        parameter_name,
                        value
                    )

                except Exception as ex:

                    logging.warning(
                        f"{module_name}:{parameter_name} "
                        f"{ex}"
                    )

                    publish_value(
                        module_name,
                        parameter_name,
                        {
                            "error": str(ex)
                        }
                    )

        except Exception as ex:

            logging.error(
                f"Module {module_name}: {ex}"
            )

    time.sleep(POLL_INTERVAL)
