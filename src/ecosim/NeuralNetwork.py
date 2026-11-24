import numpy as np

class NeuralNetwork:
    def __init__(self):
        self.input_layer = Layer(3, 4)
        self.hidden_layer = Layer(4, 2)

    def forward_pass(self, sensors):
        hidden = self.input_layer.forward(sensors)
        outputs = self.hidden_layer.forward(hidden)

        return outputs # 2D vector output

class Layer:
    def __init__(self, input_size, output_size):
        self.weights = np.random.randn(output_size, input_size)

        self.bias = np.zeros(output_size)

    def forward(self, inputs):
        Z = inputs @ self.weights.T + self.bias

        return np.tanh(Z) # activation function