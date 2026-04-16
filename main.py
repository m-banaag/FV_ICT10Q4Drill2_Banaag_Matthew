from pyscript import display, document
import numpy as np 
import matplotlib.pyplot as plt 

def samplenumpy(e):
    document.getElementById("output").innerHTML = ""

    boxes = np.array(['Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat', 'Sun'])
    sold_boxes = np.array([4, 2, 3, 4, 7, 3, 1])
    samplegraph = plt.plot(boxes, sold_boxes)
    plt.show()

    plt.title("Donuts Sold")