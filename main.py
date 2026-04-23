from pyscript import display, document 
import numpy as np
import matplotlib.pyplot as plt


def sample_numpy(e):
   document.getElementById('output').innerHTML = " "


   decades = np.array(['1960', '1970', '1980', '1990', '2000', '2010', '2020'])
   howmany_babies = np.array([2000, 5076, 10000, 13475, 15082, 16925, 17092])
   sample_graph = plt.plot(decades, howmany_babies)  # creating the graph
   plt.show(sample_graph)

 
   plt.title("babies named Atticus in America after the release of To Kill A Mocking Bird")  # adding the graph title
   plt.xlabel("decades")  # adding the x label
   plt.ylabel("number f babies")  # adding the y label