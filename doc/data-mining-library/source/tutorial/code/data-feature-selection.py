import jinfubrain

data = jinfubrain.data.Table("iris.tab")
new_domain = jinfubrain.data.Domain(
    list(data.domain.attributes[:2]),
    data.domain.class_var
)
new_data = jinfubrain.data.Table(new_domain, data)

print(data[0])
print(new_data[0])
