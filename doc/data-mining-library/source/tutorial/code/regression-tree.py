import jinfubrain

data = jinfubrain.data.Table("housing")
tree_learner = jinfubrain.regression.SimpleTreeLearner(max_depth=2)
tree = tree_learner(data)
print(tree.to_string())
