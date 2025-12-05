def linear(m, x, b):
    y = m*x+b
    return y
def slope_units(x_units, y_units):
    x_units = x_units.rstrip('s')
    y_units = y_units.rstrip('s')
    return x_units + "/" + y_units
def print_equation(m, b, x_units, y_units):
    print("The equation of the line is: y =", m , slope_units(x_units, y_units),"x",b,y_units)
    
def convert_pressure(pressure):
    return pressure*100
def convert_velocity(velocity):
    return velocity/1.944
    
