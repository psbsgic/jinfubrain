import jinfubrain
from collections import Counter

data = jinfubrain.data.Table("lenses")
print(Counter(str(d.get_class()) for d in data))
