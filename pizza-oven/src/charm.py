#!/usr/bin/env python3
import logging
from ops.charm import CharmBase
from ops.main import main
from ops.model import ActiveStatus, WaitingStatus

logger = logging.getLogger(__name__)

class PizzaOvenCharm(CharmBase):
    def __init__(self, *args):
        super().__init__(*args)
        self.framework.observe(self.on.install, self._on_install)
        self.framework.observe(self.on.pizza_order_relation_changed, self._on_pizza_order_changed)

    def _on_install(self, event):
        self.unit.status = WaitingStatus("Oven is cold. Waiting for orders...")

    def _on_pizza_order_changed(self, event):
        remote_unit = event.unit
        pizza_type = event.relation.data[remote_unit].get("requested-pizza")
        if pizza_type:
            logger.info(f"🔥 [OVEN] Baking a delicious {pizza_type} pizza! 🔥")
            self.unit.status = ActiveStatus(f"Baking {pizza_type}")
        else:
            self.unit.status = WaitingStatus("Connected to shop, but no pizza requested yet.")

if __name__ == "__main__":
    main(PizzaOvenCharm)