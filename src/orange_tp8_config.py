"""Orange Canvas config that registers Orange3 Explain 0.6.11 widgets."""
import pickle
from pathlib import Path

from Orange.canvas.config import Config as OrangeConfig
from orangecanvas.registry.description import (
    InputSignal,
    OutputSignal,
    WidgetDescription,
)
from orangecanvas.registry.discovery import WidgetDiscovery
from orangewidget.utils.signals import Input, Output


_EXPLAIN_CLASSES = {
    "owpermutationimportance": "OWPermutationImportance",
    "owexplainmodel": "OWExplainModel",
    "owice": "OWICE",
    "owexplainprediction": "OWExplainPrediction",
}


class ExplainWidgetDiscovery(WidgetDiscovery):
    def widget_description(
        self, module, widget_name=None, category_name=None, distribution=None
    ):
        module_name = module.__name__.rsplit(".", 1)[-1]
        class_name = _EXPLAIN_CLASSES.get(module_name)
        if not module.__name__.startswith("orangecontrib.explain.widgets.") or not class_name:
            return super().widget_description(
                module, widget_name, category_name, distribution
            )

        cls = getattr(module, class_name)
        inputs = [
            InputSignal(v.name, v.type, v.handler, v.flags, id=v.id, doc=v.doc)
            for name in dir(cls.Inputs)
            if isinstance((v := getattr(cls.Inputs, name)), Input)
        ]
        outputs = [
            OutputSignal(v.name, v.type, v.flags, id=v.id, doc=v.doc)
            for name in dir(cls.Outputs)
            if isinstance((v := getattr(cls.Outputs, name)), Output)
        ]
        return WidgetDescription(
            name=cls.name,
            id=module.__name__ + "." + class_name,
            category="Explain",
            version="0.6.11",
            description=cls.description,
            qualified_name=module.__name__ + "." + class_name,
            package=module.__package__,
            project_name="Orange3-Explain",
            inputs=inputs,
            outputs=outputs,
            priority=cls.priority,
        )


class Config(OrangeConfig):
    # Keep this UI separate from any Orange window the user already has open.
    ApplicationName = "Orange TP8"

    def widget_discovery(self, handler, cached_descriptions=None):
        if not cached_descriptions:
            cache_file = (
                Path.home()
                / "AppData/Local/Orange/cache/3.40.0/registry-cache.pck"
            )
            try:
                with cache_file.open("rb") as stream:
                    cached_descriptions = pickle.load(stream)
            except (OSError, pickle.PickleError):
                cached_descriptions = {}
        return ExplainWidgetDiscovery(
            handler, cached_descriptions=cached_descriptions
        )
