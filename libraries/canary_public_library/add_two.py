from koios_component_builder import (
    Component,
    ComponentCategory,
    ComponentIcon,
    Input,
    Output,
)


class AddTwo(Component):
    """Adds two numbers."""

    class Meta:
        icon = ComponentIcon.SUM
        category = ComponentCategory.MATH

    first: Input[float] = Input(default=0.0)
    second: Input[float] = Input(default=0.0)
    total: Output[float] = Output(default=0.0)

    def execute(self) -> None:
        self.total = self.first + self.second
