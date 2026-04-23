# 🚀 Path Tracing Tool using SDN (POX + Mininet)

## 📌 Project Objective

The objective of this project is to **identify and display the path taken by packets** in a Software Defined Network (SDN) using a POX controller and Mininet emulator.

This project demonstrates how SDN enables centralized monitoring of packet flow using OpenFlow.

---

## 🧰 Tools & Technologies Used

* **Mininet** – Network emulator
* **POX Controller** – SDN controller
* **OpenFlow Protocol** – Communication between switch and controller
* **Ubuntu (WSL/Linux)** – Environment

##

---

# ⚙️ How to Run the Project

## 🔹 Step 1: Start POX Controller

```bash
cd ~/pox
./pox.py log.level --DEBUG misc.path_trace
```

### ✅ Output:

* Controller starts
* Listening on port 6633

### 📸 Screenshot:
![POX_CONTROLLER](screenshots/pox_controller.jpeg)

### 📝 Explanation:

This shows that the POX controller is successfully running and ready to communicate with switches.

---

## 🔹 Step 2: Create Network Topology

```bash
sudo mn --topo single,3 --controller remote
```

### 📸 Screenshot:
![NETWORK_TOPOLOGY](screenshots/network_topology.jpeg)

### 📝 Explanation:

* A topology is created with:

  * 3 Hosts → h1, h2, h3
  * 1 Switch → s1
* The switch connects to the remote controller

---

## 🔹 Step 3: Network Setup (Hosts & Links)

### 📸 Screenshot:
![NETWORK_SETUP](screenshots/network_setup.jpeg)

### 📝 Explanation:

* Hosts are connected to switch s1
* Links are established:

  * h1 ↔ s1
  * h2 ↔ s1
  * h3 ↔ s1

---

## 🔹 Step 4: Connectivity Test

```bash
pingall
```

### 📸 Screenshot:
![CONNECTIVITY_TEST](screenshots/connectivity_test.jpeg)

### ✅ Output:

```
0% packet loss (6/6 received)
```

### 📝 Explanation:

* All hosts can communicate successfully
* Confirms network is working correctly

---

## 🔹 Step 5: Path Tracing (Core Functionality)

### 📸 Screenshot:
![PATH_TRACING](screenshots/network_topology.jpeg)

### ✅ Output:

```
Packet received at Switch 1 from port 1
Packet received at Switch 1 from port 2
Packet received at Switch 1 from port 3
```

### 📝 Explanation:

* Each packet entering the switch is logged
* The **port number represents the source host**
* This allows us to **trace the packet path**

👉 Example:

* Port 1 → h1
* Port 2 → h2
* Port 3 → h3

So we can identify:

```
h1 → s1 → h2
```

---

# 📊 Result

* SDN network successfully created
* Controller connected to switch
* Packet flow monitored using controller logs
* Path of packets identified using port number
