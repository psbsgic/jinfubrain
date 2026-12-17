import jinfubrain

data = jinfubrain.data.Table("housing.tab")

lin = jinfubrain.regression.linear.LinearRegressionLearner()
rf = jinfubrain.regression.random_forest.RandomForestRegressionLearner()
rf.name = "rf"
ridge = jinfubrain.regression.RidgeRegressionLearner()
mean = jinfubrain.regression.MeanLearner()

learners = [lin, rf, ridge, mean]

res = jinfubrain.evaluation.CrossValidation(data, learners, k=5)
rmse = jinfubrain.evaluation.RMSE(res)
r2 = jinfubrain.evaluation.R2(res)

print("Learner  RMSE  R2")
for i in range(len(learners)):
    print("{:8s} {:.2f} {:5.2f}".format(learners[i].name, rmse[i], r2[i]))
