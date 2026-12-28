import numpy as np
import random

class NeuralNetwork:
    def __init__(self):
        self.input_layer = Layer(8, 4)
        self.hidden_layer = Layer(4, 8)

    def forward_pass(self, sensors):
        hidden = self.input_layer.forward(sensors)
        outputs = self.hidden_layer.forward(hidden)

        movIDX = np.argmax(outputs)

        return movIDX

    def mutate(self):
        self.input_layer.mutate_weights()
        self.input_layer.mutate_biases()
        self.hidden_layer.mutate_weights()
        self.hidden_layer.mutate_biases()

class Layer:
    def __init__(self, input_size, output_size):
        self.weights = np.random.randn(output_size, input_size)

        self.bias = np.zeros(output_size)

    def forward(self, inputs):
        Z = inputs @ self.weights.T + self.bias

        return np.tanh(Z) # activation function

    def mutate_weights(self):
        for weight in self.weights:
            weight = weight + random.gauss(0, 0.1)

    def mutate_biases(self):
            for bias in self.bias:
                bias = bias + random.gauss(0, 0.1)