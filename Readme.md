# Kafka Food Delivery Demo

A simple beginner-friendly Apache Kafka project that simulates a food delivery order system.

The project includes:

- A Kafka broker running with Docker Compose
- A Python producer that sends food orders to Kafka
- A Python consumer that reads and tracks food orders from Kafka

---

# Project Structure

```text
kafka-food-del/
│
├── docker-compose.yaml
├── producer.py
├── tracker.py
├── requirements.txt
└── README.md
```

---

# How to Run the Project

## 1. Start Kafka

Start the Kafka broker using Docker Compose.

```bash
docker compose up -d
```

Verify that the Kafka container is running.

```bash
docker ps
```

You should see a container named:

```text
kafka
```

---

## 2. Create and Activate a Virtual Environment

Create a Python virtual environment.

```bash
python -m venv .venv
```

Activate it on macOS.

```bash
source .venv/bin/activate
```

---

## 3. Install Dependencies

Install the required Python packages.

```bash
pip3 install -r requirements.txt
```

---

## 4. Run the Consumer

Open a new terminal and start the consumer.

```bash
python tracker.py
```

You should see:

```text
Consumer is running and subscribed to orders topic
```

Leave this terminal running.

---

## 5. Run the Producer

Open another terminal and run the producer.

```bash
python producer.py
```

The producer sends one food order every three seconds.

Example output:

```text
Delivered {"order_id":"...","user":"Shouq","item":"Beef Burger","quantity":3}
Delivered to orders : partition 0 : at offset 20
```

---

## 6. View the Consumer Output

As messages are published, the consumer receives them immediately.

Example output:

```text
Received order: 3 x Beef Burger from Shouq
Received order: 6 x Green Salad from Lama
Received order: 4 x Ice Cream from Asma
Received order: 2 x Pizza from Sarah
Received order: 5 x Pasta from Shouq
Received order: 1 x Acai from Shahad
```

---

# Project Workflow

```text
               +--------------------+
               |   producer.py      |
               |  Creates Orders    |
               +---------+----------+
                         |
                         |
                         v
              +----------------------+
              |   Kafka Broker       |
              |   Topic: orders      |
              +----------+-----------+
                         |
                         |
                         v
               +--------------------+
               |   tracker.py       |
               | Reads New Orders   |
               +--------------------+
```

---

# Technologies Used

- Python
- Apache Kafka
- Docker
- Docker Compose
- confluent-kafka

---

# Stop the Project

Stop the consumer by pressing:

```text
Ctrl + C
```

Stop Kafka:

```bash
docker compose down
```

To remove the Kafka volume as well:

```bash
docker compose down -v
```