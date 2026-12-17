import jinfubrain

data = jinfubrain.data.Table("voting")
lr = jinfubrain.classification.LogisticRegressionLearner()
rf = jinfubrain.classification.RandomForestLearner(n_estimators=100)
res = jinfubrain.evaluation.CrossValidation(data, [lr, rf], k=5)

print("Accuracy:", jinfubrain.evaluation.scoring.CA(res))
print("AUC:", jinfubrain.evaluation.scoring.AUC(res))