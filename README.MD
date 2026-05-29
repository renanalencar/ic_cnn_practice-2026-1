# Classificação de Objetos com PyTorch: MLP vs CNN no CIFAR-10

Este repositório contém uma prática que demonstra as diferenças de desempenho entre um Perceptron Multicamadas (MLP) simples e uma Rede Neural Convolucional (CNN) para a classificação de imagens.

## Visão Geral

Nesta prática, utilizamos o conjunto de dados **CIFAR-10** para ilustrar uma limitação importante dos MLPs simples:
> Um MLP achata a imagem em um vetor, perdendo sua estrutura espacial explícita, enquanto uma Rede Neural Convolucional (CNN) processa padrões visuais locais, como bordas, texturas e formas.

O notebook treina e compara:
1. Um **MLP simples** que recebe pixels RGB achatados.
2. Uma **pequena CNN** que preserva a estrutura espacial através de camadas convolucionais.

Ambos os modelos são treinados sob condições comparáveis para manter a comparação focada nas diferenças arquiteturais.

## Objetivos de Aprendizagem

- Carregar e inspecionar imagens do CIFAR-10 usando `torchvision`.
- Explicar por que o achatamento de uma imagem é uma limitação para a classificação de objetos.
- Implementar um MLP e uma CNN em PyTorch.
- Treinar ambos os modelos sob condições comparáveis.
- Avaliar ambos os modelos usando acurácia de teste, relatórios de classificação e matrizes de confusão.
- Interpretar por que uma CNN geralmente tem um desempenho melhor em imagens naturais.

## Estrutura do Repositório

- `notebooks/CIFAR10_MLP_vs_CNN_PyTorch_presentable.ipynb`: O Jupyter Notebook principal contendo o código, explicações e visualizações do experimento.
