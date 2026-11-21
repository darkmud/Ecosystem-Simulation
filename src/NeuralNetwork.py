import numpy as np

class NeuralNetwork:
    def __init__(self, sensors):
        self.input_layer = Layer(3, 4)
        self.hidden_layer = Layer(4, 2)
        self.sensors = sensors

    def forward_pass(self):
        hidden = self.input_layer.forward(self.sensors)
        outputs = self.hidden_layer.forward(hidden)

        return outputs

class Layer:
    def __init__(self, input_size, output_size):
        self.weights = np.random.randn(output_size, input_size)

        self.bias = np.zeros(output_size)

    def forward(self, inputs):
        Z = inputs @ self.weights.T + self.bias

        return np.tanh(Z) # activation function

if __name__ == "__main__":
    sensors = np.array([0.2, 0.5, 0.9])

    network = NeuralNetwork(sensors)
    
    outputs = network.forward_pass()

    print(outputs)