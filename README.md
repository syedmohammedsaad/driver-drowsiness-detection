🚗 Driver Drowsiness Detection System Using Facial Detection Landmarks

A Real-Time Driver Safety Monitoring System Using Computer Vision, Deep Learning and ESP32

---

📌 About the Project

Driver drowsiness is one of the major causes of road accidents. Fatigue and lack of alertness can affect a driver's ability to react to unexpected situations, increasing the risk of accidents.

The Driver Drowsiness Detection System is a real-time monitoring solution developed using Computer Vision, Deep Learning, and Embedded Systems. The system monitors the driver's facial features through a webcam and identifies signs of drowsiness by analysing eye closure and yawning patterns.

OpenCV and Haar Cascade classifiers are used for facial and eye detection, while a Convolutional Neural Network (CNN) classifies the driver's eye state as open or closed.

When prolonged eye closure is detected beyond a predefined threshold, the system activates an audio alarm using the Pygame library. Additionally, an ESP32 microcontroller communicates with the system through Bluetooth and activates a vibration motor to provide a physical alert.

The main goal is to develop an affordable, efficient, and real-time driver safety system that helps prevent accidents caused by drowsiness.

---

🎯 Project Objectives

- Develop a real-time driver drowsiness detection system.
- Monitor eye closure and yawning patterns using facial features.
- Implement CNN-based eye-state classification.
- Detect prolonged eye closure and identify signs of drowsiness.
- Generate immediate audio alerts using a buzzer.
- Integrate an ESP32 microcontroller for physical alerts.
- Activate a vibration motor to provide additional warnings.
- Improve driver awareness and contribute to road safety.

---

🛠️ Technologies Used

<table>
  <tr>
    <th>Category</th>
    <th>Technology 1</th>
    <th>Technology 2</th>
  </tr>
  <tr><td>Programming Languages</td><td>Python 3.7.9</td><td>Embedded C</td></tr>
  <tr><td>Computer Vision</td><td>OpenCV</td><td>Haar Cascade</td></tr>
  <tr><td>Deep Learning</td><td>CNN</td><td>Facial Landmarks</td></tr>
  <tr><td>Data Processing</td><td>NumPy</td><td>—</td></tr>
  <tr><td>Audio Alert</td><td>Pygame</td><td>Buzzer</td></tr>
  <tr><td>Hardware</td><td>ESP32</td><td>Vibration Motor</td></tr>
  <tr><td>Image Acquisition</td><td>Webcam</td><td>—</td></tr>
  <tr><td>Communication</td><td>Bluetooth</td><td>—</td></tr>
  <tr><td>Development Tools</td><td>VS Code</td><td>Arduino IDE</td></tr>
  <tr><td>Version Control</td><td>Git</td><td>GitHub</td></tr>
</table>---

🏗️ System Architecture

The proposed system consists of the following stages:

1. Image Acquisition: A webcam captures the driver's face continuously.
2. Face Detection: OpenCV with Haar Cascade identifies the driver's face.
3. Eye Detection: The eye regions are extracted from the detected face.
4. Eye-State Classification: A CNN model classifies the eyes as open or closed.
5. Drowsiness Analysis: The system checks whether eye closure continues beyond a predefined time threshold and monitors yawning patterns.
6. Audio Alert: An alarm is generated through Pygame when drowsiness is detected.
7. ESP32 Communication: A Bluetooth signal is transmitted to the ESP32.
8. Physical Alert: The ESP32 activates the vibration motor and buzzer to alert the driver.

---

🔄 Working Principle

The system continuously analyses the driver's facial expressions using a webcam.

- Normal Condition: When the driver's eyes are open, the system continues monitoring.
- Drowsiness Detection: When the eyes remain closed for a prolonged period, the system identifies a possible drowsiness condition.
- Audio Warning: An alarm is activated to immediately alert the driver.
- Wireless Communication: A signal is sent to the ESP32 through Bluetooth.
- Physical Warning: The vibration motor is activated to provide an additional physical alert.

This combination of computer vision and embedded hardware provides both auditory and physical warnings.

---

⭐ Key Features

- Real-time driver monitoring.
- Face and eye detection using Haar Cascade.
- CNN-based eye-state classification.
- Detection of prolonged eye closure.
- Yawning pattern monitoring.
- Audio alert mechanism.
- ESP32-based physical alert mechanism.
- Bluetooth communication.
- Cost-effective hardware implementation.


🔧 Hardware Requirements

<table>
  <tr>
    <th>Component</th>
    <th>Specification</th>
  </tr>
  <tr><td>Microcontroller</td><td>ESP32</td></tr>
  <tr><td>Camera</td><td>Built-in Webcam</td></tr>
  <tr><td>Vibration Motor</td><td>1</td></tr>
  <tr><td>RAM</td><td>Minimum 4 GB</td></tr>
  <tr><td>Storage</td><td>Minimum 20 GB</td></tr>
  <tr><td>Computer</td><td>Laptop or Desktop</td></tr>
</table>---

💻 Software Requirements

<table>
  <tr>
    <th>Software</th>
    <th>Version / Details</th>
  </tr>
  <tr><td>Python</td><td>3.7.9</td></tr>
  <tr><td>Visual Studio Code</td><td>Code Editor</td></tr>
  <tr><td>Arduino IDE</td><td>ESP32 Programming</td></tr>
  <tr><td>OpenCV</td><td>Image Processing</td></tr>
  <tr><td>Pygame</td><td>Audio Alert</td></tr>
  <tr><td>NumPy</td><td>Numerical Operations</td></tr>
  <tr><td>Embedded C</td><td>ESP32 Development</td></tr>
</table>---
📁 Folder Description

<table>
  <tr>
    <th>Folder / File</th>
    <th>Description</th>
  </tr>
  <tr><td>dataset/</td><td>Contains open-eye and closed-eye image datasets.</td></tr>
  <tr><td>models/</td><td>Stores the trained CNN model.</td></tr>
  <tr><td>haarcascade/</td><td>Contains Haar Cascade XML files for face and eye detection.</td></tr>
  <tr><td>facial_landmarks/</td><td>Stores the 68-point facial landmark predictor.</td></tr>
  <tr><td>hardware/esp32/</td><td>Contains ESP32 programming code.</td></tr>
  <tr><td>src/</td><td>Contains the main Python application and supporting scripts.</td></tr>
  <tr><td>requirements.txt</td><td>Lists the required Python libraries.</td></tr>
  <tr><td>README.md</td><td>Contains project documentation.</td></tr>
  <tr><td>LICENSE</td><td>Defines project usage and distribution terms.</td></tr>
</table>---

🚀 Installation and Execution

Step 1: Clone the Repository

git clone https://github.com/your-username/Driver-Drowsiness-Detection.git

Step 2: Navigate to the Project Directory

cd Driver-Drowsiness-Detection

Step 3: Install Required Libraries

pip install opencv-python pygame numpy

Step 4: Hardware Setup

- Connect the ESP32 microcontroller.
- Connect the vibration motor and buzzer to the appropriate GPIO pins.
- Configure Bluetooth communication between the computer and ESP32.
- Ensure the webcam is connected and accessible.

Step 5: Run the Application

python src/main.py

---

📈 Advantages

1. Real-Time Monitoring: Continuously monitors the driver's eye condition.
2. Cost-Effective: Uses commonly available hardware and software.
3. Non-Intrusive: Monitors the driver using a webcam without requiring wearable sensors.
4. Multiple Alert Mechanisms: Combines audio and vibration alerts.
5. Easy Implementation: Uses Python, OpenCV, and an ESP32 controller.
6. Road Safety: Helps identify signs of drowsiness and provides timely warnings.

---

🔮 Future Enhancements

- Integration of head-pose estimation.
- Improved facial landmark detection.
- Lane detection for additional driving safety.
- Enhanced detection under different lighting conditions.
- Adaptive alert mechanisms based on driver behaviour.
- Improved accuracy using advanced deep learning architectures.

---

## Repository Setup and Safety Notes

1. Clone the repository and review the documentation in `docs/` before connecting hardware.
2. Use a compatible Python environment and install the dependencies required by the scripts, including OpenCV, NumPy and Pygame where used.
3. Review `withheadpos.py` and `EAR_calculator.py` to understand the camera-processing workflow and required model assets before execution.
4. Keep the facial-landmark model file and Haar cascade asset at the paths expected by the scripts, or update those paths in your local configuration.
5. Test camera, audio and ESP32/vibration-motor integration in a controlled environment before any demonstration.

This is an academic prototype, not a certified driver-monitoring or vehicle-safety system. It must not be relied on as a substitute for safe driving or certified safety equipment.

---

📚 References

1. A. Varanasi and V. Puram, "Advanced Driver Drowsiness Detection: Integrating CNN and ANN Technologies for Proactive Road Safety," International Journal of Intelligent Systems and Applications in Engineering, 2024.

2. N. Prasath, J. SreeMathy, and P. Vigneshwaran, "Driver Drowsiness Detection Using Machine Learning Algorithm," 2022 8th International Conference on Advanced Computing and Communication Systems (ICACCS), 2022.

3. M. Elham Walizad, M. Hurroo, and D. Sethia, "Driver Drowsiness Detection System using Convolutional Neural Network," 2022 6th International Conference on Trends in Electronics and Informatics (ICOEI), 2022.

4. W. Deng and R. Wu, "Real-Time Driver-Drowsiness Detection System Using Facial Features," IEEE Transactions on Intelligent Transportation Systems, 2019.

5. G. Adarsh, S. Singh, and B. Hazela, "Drowsiness Detection System in Real Time Based on Behavioural Characteristics of Driver using Machine Learning Approach," Journal of Informatics Electrical and Electronics Engineering, 2023.

---

👨‍💻 Project Contributors

- Syed Mohammed Saad
- Umme Kulsum

Institution: ATME College of Engineering

Department: Computer Science and Engineering

Project Guide: Mrs. Amitha S

Project Domain: Artificial Intelligence | Machine Learning | Computer Vision | Embedded Systems

---

🎓 Project Information

<table>
  <tr>
    <th>Detail</th>
    <th>Information</th>
  </tr>
  <tr><td>Project Title</td><td>Driver Drowsiness Detection System Using Facial Detection Landmarks</td></tr>
  <tr><td>Project Type</td><td>Major Academic Project</td></tr>
  <tr><td>Subject</td><td>Project Phase-1</td></tr>
  <tr><td>Subject Code</td><td>BCS685</td></tr>
  <tr><td>Institution</td><td>ATME College of Engineering</td></tr>
  <tr><td>Department</td><td>Computer Science and Engineering</td></tr>
</table>---

⚠️ Disclaimer

This project is developed for academic and educational purposes to demonstrate the application of computer vision, deep learning, and embedded systems in driver safety.

It is intended to assist in identifying signs of driver drowsiness and should not be considered a replacement for responsible driving practices or certified vehicle safety systems.

---

Developed by Syed Mohammed Saad and Umme Kulsum

Building Technology for Safer Roads.
