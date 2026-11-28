#!/usr/bin/python3
# -*- coding: utf-8 -*-
__author__ = 'rendier'

from math import *
from enum import Enum
from Archimedes.UniMath import Symbol
from PIL import Image
import numpy as np
import pandas as pd
from random import randint

total_cost_func_str = "1/2n(Σₓ║y(x) - aᴸ(x)║²"
total_cost_func = (1/2) * sum([])
single_cost_func_str = "║ (y(x) - aˡ(x))² ║"
weight_func_str = "σ(║(w⁰₀ + w⁰₁ + ... + w⁰ₙ)║)"
transfer_func_str = "1 / 1 + e⁻ˣ" # find 'reighlou' function as well TODO
gradient_func_str = "∇f(x, y, ...) = ║ ∂f/∂x, ∂f/∂y, ... ║"
correct_answers = pd.DataFrame(np.identity(10))

class GUI(): # build backwards
	
	def __init__(self):
		
		pass


class Neuron():
	
	def __init__(self, position, layer, bias=0):
		self.position = position
		self.layer = layer
		self.bias = bias
		self.activation = 0
		
		self.desired_output = 0
		self.weight = 0 # self.weight_function()
		self.cost = 0.253 # self.cost_function()
		self.weight_matrix = []
		self.weight_function = None
		self.cost_function = None
		self.transfer_function = None
		
		self.w_data = []
		self.z_data = []
		self.a_data = []
		
		
		pass
	
	def show(self): # TODO
		"""
		create circle place in position
		:return:
		"""
		pass
	
	def create_connections(self, next_layer):# for GUI FIXME
		for neuron in next_layer:
			self.connections.append(neuron)

		pass
	
	def add_data(self, data):
		print(f"{data} is added to neuron {self.layer}, {self.position}")
		self.weight_data.append(data)
	
	def __str__(self):
		return self.__repr__()
	
	def __repr__(self):
		# print("LAYER STR", self.layer)
		self.layer_sup = ""
		if self.layer < 10:
			# print("Layer", self.layer)
			self.layer_sup = Symbol.supd[str(self.layer)]
		elif self.layer >= 10:
			# print("More Layer", self.layer)
			for i in range(len(str(self.layer))):
				self.layer_sup += Symbol.supd[str(self.layer)[i]]
				# print("SUPER LAYER", self.layer_sup)
		
		self.pos_sub = ""
		if self.position < 10:
			# print("Position", self.position)
			self.pos_sub = Symbol.subd[str(self.position)]
		elif self.position >= 10:
			# print("More Position", self.position)
			for i in range(len(str(self.position))):
				self.pos_sub += Symbol.subd[str(self.position)[i]]
				# print("SUB POSITION", self.pos_sub)
				
		
		return f"{self.__class__.__name__}(" \
			f"a{self.layer_sup}{self.pos_sub}, " \
			f"w{self.layer_sup}{self.pos_sub}={self.weight}, " \
			f"b{self.layer_sup}{self.pos_sub}={self.bias})"#", " \
			#f"C{self.layer_sup}{self.pos_sub}={self.cost})"#," \
			#f"func={self.weight_function})"
		pass
	
	def get_position(self):
		return self.position
	
	def get_layer(self):
		return self.layer
	
	def set_desired_output(self, wanted):
		self.desired_output = wanted
		return self.desired_output
	
	def set_weight_function(self, func):
		self.weight_function = func
	
	def set_cost_function(self, func):
		self.cost_function = func
		
	def set_transfer_function(self, func):
		self.transfer_function = func
		
	def process_weight(self):
		# if self.layer == 1:
		# 	self.weight = self.weight_function(1, 255)/1000
		# elif self.layer == 2:
		# 	print("Layer 2 weight function", self.weight_function)
		# 	self.weight = self.weight_function(sum(self.weight_data))
		# elif self.layer == 3:
		# 	data = np.array(self.weight_data)
		# 	data2 = np.array([[1], [2], [3], [4]])
		# 	self.weight = np.array(self.weight_function(data, data2))
		# 	print("THESE:", self.weight)
		pass
	
	def get_weight(self):
		return self.weight
	
	def get_cost(self):
		return self.cost

	def rwf(self):
		return str(self.weight_function)
	
	
		
		
class Layer():
	
	def __init__(self, layer, length, prev_layer=None):
		self.neuron_list = []
		self.layer = layer
		self.length = length
		self.prev_layer = prev_layer
		
		self.functions = []
		
		print("Adding Neurons")
		self.add_neurons()
		
		print("Adding function : TODO")
		# if self.layer == 1:
		# 	self.weight_func = randint
		# 	for neuron in self.neuron_list:
		# 		neuron.set_weight_function(self.weight_func)
		# 		# print(neuron, neuron.rwf())
		# elif self.layer == 2:
		# 	for neuron in self.neuron_list:
		# 		neuron.set_weight_function(self.layer2_func_list[self.neuron_list.index(neuron)])
		#
		# elif self.layer == 3:
		# 	for neuron in self.neuron_list:
		# 		neuron.set_weight_function(self.layer3_func_list[self.neuron_list.index(neuron)])
		
		pass
	
	def add_neurons(self):
		for i in range(1, self.length + 1):
			self.neuron_list.append(Neuron(i, self.layer))
			
			# self.neuron_list[-1].set_weight_function()
		pass
	
	def add_function(self, func):
		self.function_list.append(func)
	
	def run(self):
		# if self.layer == 1:
		# 	for neuron in self.neuron_list:
		# 		neuron.process_weight()
		#
		# elif self.layer == 2:
		# 	for neuron in self.neuron_list:
		# 		for last_neuron in self.prev_layer.neuron_list:
		# 			neuron.add_data(last_neuron.get_weight())
		# 		neuron.process_weight(neuron.weight_data)
		#
		# elif self.layer == 3:
		# 	for neuron in self.neuron_list:
		# 		for last_neuron in self.prev_layer.neuron_list:
		# 			neuron.add_data(last_neuron.get_weight())
		# 		neuron.process_weight(neuron.weight_data)
		pass
	
class Network():
	
	def __init__(self):
		
		self.layers_list = []
		pass
	
	def functions(self, layer):
		if layer == 1:
			functions = [randint(1, 255)/1000]
		if layer == 2:
			functions = [lambda x: x + 1, lambda x: x + 2, lambda x: x + 3]
		if layer == 4:
			functions = [lambda x, y: x.dot(y), lambda x, y: x.dot(y)]
		pass

	
class Matrix():
	
	def __init__(self):
		
		pass
	
	

	

	



# Symbol = Symbol()
node = Neuron(1, 3, -10)
print(node)

First_Layer = Layer(1, 4)
# print("First Layer Neuron List")
# print(First_Layer.neuron_list)
print("First Layer Neurons")
for i in First_Layer.neuron_list: print(i)
print("Running First Layer")
First_Layer.run()
print("First Layer After Run Neurons")
for neuron in First_Layer.neuron_list: print(neuron)

# Second_layer = Layer(2, 3, First_Layer)
# print("Second Layer", Second_layer.neuron_list)
# Second_layer.run()
# print("Second Layer After Run Neurons")
# for neuron in Second_layer.neuron_list: print(neuron)
#
# Third_Layer = Layer(3, 2, Second_layer)
# print("Third Layer", Third_Layer.neuron_list)
# Third_Layer.run()
# print("Third Layer After Run Neurons")
# for neuron in Third_Layer.neuron_list: print(neuron)