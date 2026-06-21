# Advanced ML Laboratory Suite

## Overview

Advanced ML Laboratory Suite is a Python-based desktop application developed using Tkinter that integrates ten Advanced Machine Learning laboratory experiments into a single menu-driven graphical interface.

The project was developed as a mini-project for the Advanced Machine Learning Laboratory course and demonstrates the implementation of various machine learning algorithms, classification methods, clustering techniques, neural networks, and probabilistic models.

---

## Features

* Menu-driven graphical interface
* Interactive experiment execution
* Real-time output console
* Modular project structure
* Docker containerization support
* Dataset management using CSV files
* Easy-to-use educational dashboard

---

## Technologies Used

### Programming Language

* Python 3.12

### GUI Framework

* Tkinter

### Machine Learning Libraries

* NumPy
* Pandas
* Scikit-Learn
* PGMPY
* NetworkX
* Matplotlib

### DevOps Tools

* Docker
* Git
* GitHub

---

## Implemented Experiments

1. Find-S Algorithm
2. Candidate Elimination Algorithm
3. ID3 Decision Tree
4. Artificial Neural Network
5. Naive Bayes Classification
6. Document Classification
7. Bayesian Network
8. EM & K-Means Clustering
9. K-Nearest Neighbors
10. Locally Weighted Regression

---

## Project Structure

AML_LAB_MINI_PROJECT

├── algorithms/

├── datasets/

├── app.py

├── requirements.txt

├── Dockerfile

├── README.md

├── .gitignore

└── .dockerignore

---

## Installation

### Clone Repository

git clone <repository-url>

cd advanced-ml-laboratory-suite

### Create Virtual Environment

python -m venv venv

### Activate Virtual Environment

Windows:

venv\Scripts\activate

Linux/Mac:

source venv/bin/activate

### Install Dependencies

python -m pip install -r requirements.txt

---

## Running the Application

Execute:

python app.py

The AML Laboratory Suite Dashboard will launch.

Select any experiment from the left panel to execute it and review the output in the console area.

---

## Docker Support

### Build Image

docker build -t aml-lab-project .

### Verify Image

docker images

### Run Container

docker run aml-lab-project

Note: Since this project uses a Tkinter desktop GUI, additional display-forwarding configuration may be required when running inside Docker containers.

---

## Learning Outcomes

This project demonstrates:

* Concept Learning
* Decision Trees
* Neural Networks
* Probabilistic Learning
* Bayesian Networks
* Clustering Algorithms
* Instance-Based Learning
* Regression Techniques
* GUI Development
* Docker Containerization
* GitHub Project Management

---

## Author

Ryan S George

Computer Science and Engineering (Artificial Intelligence)

Advanced Machine Learning Laboratory Mini Project

## Docker Notes

This project has been successfully containerized using Docker.

The Docker image can be built using:

docker build -t aml-lab-project .

Since the application uses a Tkinter-based desktop graphical interface, running the GUI inside a standard Linux container may result in:

_tkinter.TclError: no display name and no $DISPLAY environment variable

This occurs because Docker containers do not have direct access to the host graphical display server by default.

The application is therefore intended to be executed on the host operating system while Docker is used for dependency management, packaging, and deployment demonstration purposes.
