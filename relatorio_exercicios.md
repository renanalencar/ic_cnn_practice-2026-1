# Relatório Final - Exercícios CIFAR-10 (MLP vs CNN)

Este relatório sintetiza os resultados observados em `CIFAR10_MLP_vs_CNN_PyTorch_presentable.ipynb`. Os experimentos consistem em duas etapas principais: testar uma nova configuração de treinamento com mais épocas e comparar a performance entre uma rede MLP e uma CNN, e em seguida aplicar técnicas de regularização (Dropout e L2) na CNN para mitigar o *overfitting*.

---

## Exercício 1: Alteração da Configuração de Treinamento

> [!NOTE]
> **Configurações Utilizadas**
> - **Número de Épocas (`NUM_EPOCHS_EX`)**: 15
> - **Taxa de Aprendizado (`LEARNING_RATE_EX`)**: $5 \times 10^{-4}$

Neste experimento, ambas as arquiteturas originais (Multilayer Perceptron e Convolutional Neural Network) foram treinadas novamente, permitindo observar a convergência dos modelos ao longo de mais iterações (épocas).

### Resultados Observados (Época 15)

| Modelo | Acurácia de Treino | Acurácia de Validação |
| :--- | :---: | :---: |
| **MLP** | ~59.71% | ~54.26% |
| **CNN** | ~83.44% | ~75.54% |

### Análise e Conclusões
- **Superioridade da CNN**: Como esperado para imagens do CIFAR-10 (compostas por objetos de 3 canais RGB), a rede neural convolucional provou ser vastamente superior, ultrapassando 75% de acurácia de validação, enquanto o MLP estacionou em torno de 54%. A preservação das relações espaciais através dos filtros convolucionais provou-se essencial.
- **Evidência de *Overfitting* na CNN**: Ao final da época 15, a CNN apresentou uma acurácia de treino de ~83.4%, enquanto a de validação ficou em ~75.5%. Esse "gap" de quase 8 pontos percentuais (e o fato de o *train loss* continuar caindo enquanto o *val loss* parece estabilizar) sugere que a CNN começou a decorar (*overfit*) os dados de treinamento, o que motiva o uso de regularização no próximo exercício.

---

## Exercício 2: Adição de Regularização e Dropout à CNN

> [!TIP]
> **Técnicas de Regularização Adicionadas**
> - Camadas **`Dropout2d(p=0.25)`** após os blocos convolucionais e max-pooling.
> - Camada **`Dropout(p=0.50)`** na camada totalmente conectada (*classifier*).
> - **Regularização L2** no otimizador Adam: `weight_decay = 1e-3`.

### Resultados Observados (Época 15)

| Modelo | Acurácia de Treino | Acurácia de Validação |
| :--- | :---: | :---: |
| **CNN com Dropout** | ~66.08% | ~71.30% |

### Análise e Conclusões
- **Mitigação do *Overfitting***: O uso conjunto de Dropout e L2 mudou consideravelmente o comportamento da rede. A acurácia de treinamento caiu drasticamente (de 83.4% no modelo original para 66%), o que é uma característica esperada do Dropout, já que durante o treino uma parcela significativa dos neurônios (e *feature maps*) é "desligada" aleatoriamente, dificultando o aprendizado memorizado.
- **Acurácia de Validação > Treino**: Notou-se que a acurácia de validação (71.3%) superou a de treino (66%). Isso ocorre porque o Dropout atua apenas durante o treino (`model.train()`); na fase de validação (`model.eval()`), todos os neurônios ficam ativos atuando como um *ensemble*, o que eleva a performance preditiva.
- **Convergência Mais Lenta**: Apesar de combater o *overfitting*, a CNN regularizada obteve uma validação final (71.3%) um pouco inferior ao pico do modelo sem regularização (~75%). Isso indica que modelos altamente regularizados demoram mais para convergir, portanto, um número maior de épocas (ex: 30 a 50) e talvez a inclusão de *Data Augmentation* seriam necessários para extrair o máximo potencial deste modelo regularizado, ultrapassando os resultados do modelo original de forma consistente.
