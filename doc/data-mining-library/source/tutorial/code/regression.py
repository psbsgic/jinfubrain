import jinfubrain

data = jinfubrain.data.Table("housing")
learner = jinfubrain.regression.LinearRegressionLearner()
model = learner(data)

print("predicted, observed:")
for d in data[:3]:
    print("%.1f, %.1f" % (model(d), d.get_class()))
