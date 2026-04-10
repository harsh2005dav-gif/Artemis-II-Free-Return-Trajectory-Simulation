import matplotlib.pyplot as plt

# 1. Constants (The Laws of the Universe)
G = 6.674e-11		# Gravity Constant
M_EARTH = 5.972e24	# Mass of Earth
M_MOON = 7.348e22	# Mass of Moon
MOON_DIST = 3.844e8	# Distance between Earth and Moon (meters)

# 2. Orion Spacecraft Initial Data
x, y = 7000000, 0	# Start 7000km from Earth center
vx, vy = 1500, 10650	# Launch velocity (10.8 km/s)
dt = 60			# Calculate every 60 seconds (1 minute)

#Storage for the path
path_x, path_y = [], []

# 3. The Physics Loop (The Slingshot)
for i in range(25000): # Simulate for ~8 days
	# Distance to Earth and Moon
	r_earth = (x**2 + y**2)**0.5
	r_moon = ((x - MOON_DIST)**2 + y**2)**0.5

	# Gravitational Pull (Acceleration)
	a_earth = -G * M_EARTH / r_earth**2
	a_moon = -G * M_MOON / r_moon**2

	# Update Velocity (Acceleration * Time)
	vx += (a_earth * (x / r_earth) + a_moon * ((x - MOON_DIST) / r_moon)) * dt

	vy += (a_earth * (y / r_earth) + a_moon * (y / r_moon)) * dt

	# Update Position (Velocity * Time)
	x += vx * dt
	y += vy * dt

	path_x.append(x)
	path_y.append(y)

#4. Show the Mission
plt.figure(figsize=(10, 5))
plt.plot(path_x, path_y, label="Orion Path", color="lime")
plt.scatter(0, 0, color="blue", label="Earth")
plt.scatter(MOON_DIST, 0, color="gray", label="Moon")
plt.legend()
plt.title("Artemis II: Free Return Trajectory Simulation")
plt.show()