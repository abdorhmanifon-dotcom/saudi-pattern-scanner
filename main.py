import inspect
import chart_generator

print(chart_generator.__file__)

with open(chart_generator.__file__, "r") as f:
    print(f.read()[:500])

print(inspect.signature(chart_generator.create_stock_chart))
