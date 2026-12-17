import jinfubrain

data = jinfubrain.data.Table("titanic")
lr = jinfubrain.classification.LogisticRegressionLearner()
res = jinfubrain.evaluation.CrossValidation(data, [lr], k=5)
print("Accuracy: %.3f" % jinfubrain.evaluation.scoring.CA(res)[0])
print("AUC:      %.3f" % jinfubrain.evaluation.scoring.AUC(res)[0])
