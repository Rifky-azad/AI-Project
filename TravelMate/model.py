import torch
import torch.nn as nn

class NeuralNet(nn.Module):
    def __init__(self, input_size, hidden_size, num_classes):
        """
        Initialize the neural network with input size, hidden layer size, and number of output classes.
        
        Args:
        input_size (int): The size of the input layer.
        hidden_size (int): The size of the hidden layer.
        num_classes (int): The number of output classes.
        """
        super(NeuralNet, self).__init__()
        self.l1 = nn.Linear(input_size, hidden_size)  # First linear layer
        self.l2 = nn.Linear(hidden_size, hidden_size)  # Second linear layer
        self.l3 = nn.Linear(hidden_size, num_classes)  # Output layer
        self.relu = nn.ReLU()  # Activation function
    
    def forward(self, x):
        """
        Forward pass through the network.
        
        Args:
        x (torch.Tensor): The input tensor.
        
        Returns:
        torch.Tensor: The output tensor.
        """
        out = self.l1(x)  # Pass through first linear layer
        out = self.relu(out)  # Apply ReLU activation
        out = self.l2(out)  # Pass through second linear layer
        out = self.relu(out)  # Apply ReLU activation
        out = self.l3(out)  # Pass through output layer
        # No activation and no softmax at the end
        return out