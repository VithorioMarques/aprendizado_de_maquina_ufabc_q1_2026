# Projeto

Código criado como demonstração de um algoritmo de visão computacional para a disciplina de Aprendizado de Máquina ministrada na UFABC Q1_2026

# Detecção e Contagem de Pessoas com YOLOv8

Este projeto utiliza o modelo **YOLOv8** para realizar **detecção e contagem de pessoas em tempo real** utilizando a webcam.

---

## Funcionalidades

-  Captura de vídeo em tempo real via webcam  
-  Detecção de pessoas usando YOLOv8  
-  Contagem automática de pessoas por frame  
-  Desenho de bounding boxes nas detecções  
-  Otimizações para execução em tempo real  

---

## Como executar

1. Clone o repositório

2. Crie um ambiente virtual (Linux)
    - python3 -m venv venv
    - source venv/bin/activate

3. Instale as dependências
   - pip install ultralytics opencv-python

4. Abra o terminal na pasta em que o projeto se encontra e execute o comando
    - python3 projeto_yolov8.py