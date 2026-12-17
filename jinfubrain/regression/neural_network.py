import sklearn.neural_network as skl_nn
from jinfubrain.base import NNBase
from jinfubrain.regression import SklLearner
from jinfubrain.classification.neural_network import NIterCallbackMixin

__all__ = ["NNRegressionLearner"]


class MLPRegressorWCallback(skl_nn.MLPRegressor, NIterCallbackMixin):
    pass


class NNRegressionLearner(NNBase, SklLearner):
    __wraps__ = MLPRegressorWCallback
    supports_weights = False

    def _initialize_wrapped(self):
        clf = SklLearner._initialize_wrapped(self)
        clf.jinfubrain_callback = getattr(self, "callback", None)
        return clf
