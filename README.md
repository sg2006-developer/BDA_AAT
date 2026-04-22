# Food Tracking System - Setup & Execution Guide

This project is a real-time data streaming pipeline using Apache Kafka 4.2 (KRaft Mode) and Python. It simulates food orders being generated, processed through Kafka, and visualized on a dashboard.

## What is Happening Behind the Scenes?

The system consists of four main components interacting with each other:
1. **Kafka Server (Broker - KRaft Mode)**: The message broker running in KRaft mode (no Zookeeper needed). It receives messages from producers and serves them to consumers.
2. **Producer (`producer.py`)**: A Python script simulating a food ordering system. Every 2 seconds, it randomly generates an order (food item, restaurant, quantity) and sends (publishes) it to the Kafka server under the topic `food_orders`.
3. **Consumer (`consumer.py`)**: A Python script that constantly listens to the `food_orders` topic on the Kafka server. It receives the data published by the producer and appends it to a local CSV file (`food_orders.csv`).
4. **Dashboard (`dashboard.py`)**: A Python script that reads the aggregated data from `food_orders.csv` and uses the `matplotlib` library to plot a bar chart of the most ordered food items.

---

## Quick Start (Automated)

Simply double-click **`run_project.bat`** in the project folder. It will automatically:
1. Format Kafka storage (if needed)
2. Start the Kafka Server (KRaft mode)
3. Start the Consumer and Producer

Then open a new terminal and run `python dashboard.py` to view the chart.

---

## Step-by-Step Procedure (Manual)

To start this project manually, follow these exact steps in order. **You will need three separate terminal/command prompt windows** open.

### Step 1: Format Kafka Storage (First Time Only)
1. Open Terminal 1.
2. Navigate to your Kafka installation folder:
   ```bash
   cd C:\Users\saish\Documents\kafka
   ```
3. Generate a cluster ID and format the storage:
   ```bash
   .\bin\windows\kafka-storage.bat format -t <CLUSTER_UUID> -c .\config\server.properties --standalone
   ```
   Replace `<CLUSTER_UUID>` with any valid UUID (you can generate one in PowerShell with `[guid]::NewGuid()`).

### Step 2: Start the Kafka Server
1. In the same Terminal 1, run:
   ```bash
   .\bin\windows\kafka-server-start.bat .\config\server.properties
   ```
2. *Leave this terminal open and running.* Wait ~25 seconds until Kafka is fully started.

### Step 3: Start the Consumer
The consumer needs to be ready to receive data before the producer starts sending it.
1. Open Terminal 2.
2. Navigate to the project folder:
   ```bash
   cd "C:\Users\saish\Documents\Food Tracking System"
   ```
3. Run the consumer script:
   ```bash
   python consumer.py
   ```
4. *Leave this terminal open. It will wait for incoming data.*

### Step 4: Start the Producer
Now we generate the data.
1. Open Terminal 3.
2. Navigate to the project folder:
   ```bash
   cd "C:\Users\saish\Documents\Food Tracking System"
   ```
3. Run the producer script:
   ```bash
   python producer.py
   ```
4. *Leave this terminal open. You will start seeing "Order Sent" messages.* Once it starts, check Terminal 2—it should start showing "Order Received."

### Step 5: View the Dashboard
With data flowing and being saved to `food_orders.csv`, you can view the analytics dashboard at any time.
1. Open a **new terminal** (or stop the producer/consumer with `Ctrl + C`).
2. Navigate to the project folder:
   ```bash
   cd "C:\Users\saish\Documents\Food Tracking System"
   ```
3. Run the dashboard:
   ```bash
   python dashboard.py
   ```
4. A window will pop up showing the bar chart of food orders.

---

### Prerequisites / Troubleshooting

**Required Software:**
- Java (JDK 17 or higher) — required by Kafka
- Python 3.x
- Apache Kafka 4.2 (installed at `C:\Users\saish\Documents\kafka`)

**Required Python Libraries:**
```bash
pip install kafka-python-ng pandas matplotlib
```
*(Note: Use `kafka-python-ng`, not `kafka-python`, to avoid compatibility issues with modern Python versions).*

**Common Issues:**
- **`NoBrokersAvailable` error**: Kafka server is not running. Make sure Step 2 is complete and wait 25 seconds before starting consumer/producer.
- **Port already in use**: A previous Kafka instance may still be running. Kill all Java processes (`taskkill /F /IM java.exe`) and try again.
- **Storage format errors**: Delete the `kraft-combined-logs` folder inside the kafka directory and re-run the format command from Step 1.
