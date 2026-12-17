import jinfubrain

iris = jinfubrain.data.Table("iris.tab")
disc = jinfubrain.preprocess.Discretize()
disc.method = jinfubrain.preprocess.discretize.EqualFreq(n=2)
d_disc_iris = disc(iris)
disc_iris = jinfubrain.data.Table(d_disc_iris, iris)

print("Original dataset:")
for e in iris[:3]:
    print(e)

print("Discretized dataset:")
for e in disc_iris[:3]:
    print(e)
