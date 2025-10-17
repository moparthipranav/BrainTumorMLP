{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "1ee52910-2617-4ca9-bac0-5cc95b2c354d",
   "metadata": {},
   "outputs": [],
   "source": [
    "import numpy as np"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "91969b87-d283-47dd-8c4c-58f5b6ef9766",
   "metadata": {},
   "outputs": [],
   "source": [
    "# Defining a class Neuron:\n",
    "\n",
    "class Neuron :\n",
    "\n",
    "    def __init__(self, n_input):\n",
    "        self.weights = np.random.randn(n_input) * 0.01\n",
    "        self.bias = 0.0\n",
    "\n",
    "    def forward(self, inputs):\n",
    "        self.inputs = inputs\n",
    "        self.output = np.dot(self.weights, self.inputs) + self.bias\n",
    "        return self.output\n",
    "\n",
    "    def backward(self, d_output, learning_rate):\n",
    "        d_inputs = d_output * self.weights\n",
    "        d_weights = d_output * self.inputs\n",
    "        d_bias = d_output\n",
    "        \n",
    "        self.weights -= learning_rate * d_weights\n",
    "        self.bias -= learning_rate * d_output\n",
    "        return d_inputs"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "2b929c2b-ae05-4139-8761-88519f0dfaa4",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python (MLP Environment)",
   "language": "python",
   "name": "braintumormlp"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.7"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
