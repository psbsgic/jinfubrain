import sklearn.neural_network as skl_nn
from jinfubrain.base import NNBase
from jinfubrain.classification import SklLearner

__all__ = ["NNClassificationLearner"]


class NIterCallbackMixin:
    jinfubrain_callback = None

    @property
    def n_iter_(self):
        return self.__jinfubrain_n_iter

    @n_iter_.setter
    def n_iter_(self, v):
        self.__jinfubrain_n_iter = v
        if self.jinfubrain_callback:
            self.jinfubrain_callback(v)


class MLPClassifierWCallback(skl_nn.MLPClassifier, NIterCallbackMixin):
    pass


class NNClassificationLearner(NNBase, SklLearner):
    __wraps__ = MLPClassifierWCallback
    supports_weights = False

    def _initialize_wrapped(self):
        clf = SklLearner._initialize_wrapped(self)
        clf.jinfubrain_callback = getattr(self, "callback", None)
        return clf
