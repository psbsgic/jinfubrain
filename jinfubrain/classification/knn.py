import sklearn.neighbors as skl_neighbors
from jinfubrain.base import KNNBase
from jinfubrain.classification import SklLearner

__all__ = ["KNNLearner"]


class KNNLearner(KNNBase, SklLearner):
    __wraps__ = skl_neighbors.KNeighborsClassifier
    supports_weights = False
