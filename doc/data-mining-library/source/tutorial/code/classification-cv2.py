import jinfubrain

data = jinfubrain.data.Table("titanic")
tree = jinfubrain.classification.tree.TreeLearner(max_depth=3)
knn = jinfubrain.classification.knn.KNNLearner(n_neighbors=3)
lr = jinfubrain.classification.LogisticRegressionLearner(C=0.1)
learners = [tree, knn, lr]

print(" " * 9 + " ".join("%-4s" % learner.name for learner in learners))
res = jinfubrain.evaluation.CrossValidation(data, learners, k=5)
print("Accuracy %s" % " ".join("%.2f" % s for s in jinfubrain.evaluation.CA(res)))
print("AUC      %s" % " ".join("%.2f" % s for s in jinfubrain.evaluation.AUC(res)))
