from jinfubrain.data import Table
from jinfubrain.preprocess import Impute

data = Table("heart-disease.tab")
imputer = Impute()

impute_heart = imputer(data)
