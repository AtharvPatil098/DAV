import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from mpl_toolkits.mplot3d import Axes3D 

# STATIC DISTRIBUTION PLOTS
def static_distribution_plots():
    data = np.random.randn(1000)

    #Histogram
    plt.figure(figsize=(6, 4))
    plt.hist(data, bins=30, color='skyblue', edgecolor='black')
    plt.title("Histogram")
    plt.xlabel("Value")
    plt.ylabel("Frequency")
    plt.show()
    # Box Plot
    plt.figure(figsize=(6, 4))
    plt.boxplot(data)
    plt.title("Box Plot")
    plt.show()
    # Violin Plot
    plt.figure(figsize=(6, 4))
    plt.violinplot(data)
    plt.title("Violin Plot")
    plt.show()
static_distribution_plots()



# ADVANCED 3D PLOTS

def advanced_3d_plots():

    # 3D Scatter Plot
    fig = plt.figure(figsize=(8, 6))
    ax = fig. add_subplot(111, projection='3d')

    x = np.random.rand(100)
    y = np.random.rand(100)
    z = np.random.rand(100)

    ax.scatter(x, y, z, color='purple')
    ax.set_title('3D Scatter Plot')
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    plt.show()

    # 3D Surface Plot
    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection='3d')

    x = np.linspace(-5, 5, 100)
    y = np.linspace(-5, 5, 100)
    X, Y = np.meshgrid(x, y)
    Z = np.sin(np.sqrt(X ** 2+ Y ** 2))

    ax.plot_surface(X, Y, Z, cmap='viridis')
    ax.set_title('3D Surface Plot')
    plt. show( )

    # 3D Bar Chart
    fig = plt.figure(figsize=(8, 6))
    ax = fig. add_subplot(111, projection='3d')
    xpos = np.arange(5)
    ypos = np.arange(5)
    xpos, ypos = np.meshgrid(xpos, ypos)
    xpos = xpos.flatten()
    ypos = ypos.flatten()
    zpos = np.zeros_like(xpos)
    dx = dy = 0.5
    dz = np.random.rand(25)
    ax.bar3d(xpos, ypos, zpos, dx, dy, dz, color='cyan')
    ax.set_title('3D Bar Chart')
    plt.show()
advanced_3d_plots()

# ================================
# SPECIAL PLOTS
# ================================
def special_plots():
    # Heat Map
    data = np.random.rand(10, 12)
    plt.figure(figsize=(8, 6))
    plt.imshow(data, cmap='coolwarm', interpolation='nearest')
    plt.colorbar()
    plt.title('Heat Map')
    plt.show()
    # Polar Plot
    theta = np.linspace(0, 2 * np.pi, 100)
    r = np.abs(np.sin(theta))
    plt.figure(figsize=(6, 6))
    plt.subplot(projection='polar')
    plt.plot(theta, r)
    plt.title('Polar Plot')
    plt.show()
    # Stream Plot
    y, x = np.mgrid[-3:3:100j, -3:3:100j]
    u = -1 - x**2 + y
    v = 1 + x - y**2
    plt.figure(figsize=(8, 6))
    plt.streamplot(x, y, u, v)
    plt.title('Stream Plot')
    plt.show()
special_plots()

