from jinfubrain.base import Learner, Model, SklLearner, SklModel

__all__ = ["LearnerClassification", "ModelClassification",
           "SklModelClassification", "SklLearnerClassification"]


class LearnerClassification(Learner):
    """Base class for classification learners."""

    def incompatibility_reason(self, domain):
        """Return a string describing why the learner is incompatible with the domain, 
        or None if it is compatible."""
        
        reason = None
        if len(domain.class_vars) > 1 and not self.supports_multiclass:
            reason = "Too many target variables."
        elif not domain.has_discrete_class:
            reason = "Categorical class variable expected."
        return reason


class ModelClassification(Model):
    """Base class for classification models."""
    def predict_proba(self, data):
        """ Return the predicted class probabilities for the given data."""
        return self(data, ret=Model.Probs)


class SklModelClassification(SklModel, ModelClassification):
    """Base class for scikit-learn classification models."""
    pass


class SklLearnerClassification(SklLearner, LearnerClassification):
    """Base class for scikit-learn classification learners."""
    __returns__ = SklModelClassification
