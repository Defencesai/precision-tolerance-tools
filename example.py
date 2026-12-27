"""Three plates in a slot. Made-up numbers, not a real part."""
from tolerance_tools import Dimension, conformance, simulate, statistical, worst_case

stack = [
    Dimension("slot width", 30.30, 0.10),
    Dimension("plate A", 10.00, 0.10, -1),
    Dimension("plate B", 10.00, 0.10, -1),
    Dimension("plate C", 10.00, 0.10, -1),
]
low, high = statistical(stack)
print("Worst case gap       %.3f to %.3f mm" % worst_case(stack))
print("Statistical gap      %.3f to %.3f mm" % (low, high))
print("Outside that range, normal parts    %.2f%%" % (100 * simulate(stack, low, high, "normal")))
print("Outside that range, uniform parts   %.2f%%" % (100 * simulate(stack, low, high, "uniform")))
print("Plate measured 10.095, uncertainty 0.010:", conformance(10.095, 9.90, 10.10, 0.010))
