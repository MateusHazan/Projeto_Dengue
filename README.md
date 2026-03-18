# Projeto de Detecção de Focos de Dengue com IA

Este projeto usa YOLOv8 para identificar objetos que indicam possíveis focos de dengue, como pneus, vasos de planta e água parada. Os resultados são exibidos em um mapa interativo.

## Estrutura do Projeto
```
projeto_dengue/
│
├── data/
│   ├── images/train
│   ├── images/val
│   ├── labels/train
│   └── labels/val
│
├── data.yaml
├── requisitos.txt
├── dengue_detector.py
├── map_generator.py
└── README.md
```

## Instalação
```bash
pip install -r requisitos.txt
```

## Treinamento
```bash
python dengue_detector.py
```

## Detectar focos em uma imagem
```python
from dengue_detector import detectar_focos

detectar_focos('imagem_teste.jpg')
```

## Gerar Mapa
```bash
python map_generator.py
```