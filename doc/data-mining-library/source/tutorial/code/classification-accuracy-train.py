import jinfubrain
import numpy as np

data = jinfubrain.data.Table("voting")
learner = jinfubrain.classification.LogisticRegressionLearner()
classifier = learner(data)
x = np.sum(data.Y != classifier(data))
