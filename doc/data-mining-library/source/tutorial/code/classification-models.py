import jinfubrain

data = jinfubrain.data.Table("titanic")
lr = jinfubrain.classification.LogisticRegressionLearner(data)

tree = jinfubrain.classification.tree.TreeLearner(data)
