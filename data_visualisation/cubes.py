import matplotlib.pyplot as plt

x_small = list(range(1, 6))
y_small = [x**3 for x in x_small]

plt.figure(figsize=(8, 4))
plt.plot(x_small, y_small, marker='o')
plt.title("First 5 Cubic Numbers")
plt.xlabel("Value")
plt.ylabel("Cube")
plt.grid(True)
plt.show()

x_big = list(range(1, 5001))
y_big = [x**3 for x in x_big]

plt.figure(figsize=(10, 6))
plt.scatter(x_big, y_big, s=1)
plt.title("First 5000 Cubic Numbers")
plt.xlabel("Value")
plt.ylabel("Cube")
plt.grid(True)
plt.show()

plt.figure(figsize=(10, 6))
plt.scatter(x_big, y_big, c=y_big, cmap=plt.cm.plasma, s=1)
plt.title("First 5000 Cubic Numbers (Colormap)")
plt.xlabel("Value")
plt.ylabel("Cube")
plt.colorbar(label='Cube Value')
plt.grid(True)
plt.show()
