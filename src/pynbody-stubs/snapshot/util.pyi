__all__: list[str] = ["ContainerWithPhysicalUnitsOption"]

class ContainerWithPhysicalUnitsOption:
    def physical_units(
        self,
        distance: str = "kpc",
        velocity: str = "km s^-1",
        mass: str = "Msol",
        persistent: bool = True,
        convert_parent: bool = True,
    ) -> None: ...
