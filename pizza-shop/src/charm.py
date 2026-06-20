#!/usr/bin/env python3
import logging
from ops.charm import CharmBase
from ops.main import main
from ops.model import ActiveStatus

logger = logging.getLogger(__name__)

class PizzaShopCharm(CharmBase):
    def __init__(self, *args):
        super().__init__(*args)
        self.framework.observe(self.on.install, self._on_install)
        self.framework.observe(self.on.config_changed, self._on_config_changed)
        self.framework.observe(self.on.pizza_order_relation_joined, self._on_pizza_order_relation_joined)

    def _on_install(self, event):
        self.unit.status = ActiveStatus("Shop opened!")

    def _on_config_changed(self, event):
        special = self.config.get("daily-special")
        logger.info(f"Daily special updated to: {special}")
        if self.model.relations['pizza-order']:
            for relation in self.model.relations['pizza-order']:
                relation.data[self.unit]["requested-pizza"] = special
        self.unit.status = ActiveStatus(f"Serving {special}")

    def _on_pizza_order_relation_joined(self, event):
        special = self.config.get("daily-special")
        event.relation.data[self.unit]["requested-pizza"] = special
        logger.info(f"Sent order for {special} to the oven!")

if __name__ == "__main__":
    main(PizzaShopCharm)