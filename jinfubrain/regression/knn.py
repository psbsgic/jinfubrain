import sklearn.neighbors as skl_neighbors
from jinfubrain.base import KNNBase
from jinfubrain.regression import SklLearner

__all__ = ["KNNRegressionLearner"]


class KNNRegressionLearner(KNNBase, SklLearner):
    __wraps__ = skl_neighbors.KNeighborsRegressor
    supports_weights = False
