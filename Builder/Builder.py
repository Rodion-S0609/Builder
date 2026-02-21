from abc import ABC, abstractmethod


# ===== Product =====
class Watch:
    def __init__(self):
        self.brand = None
        self.movement = None
        self.case_material = None
        self.strap_type = None
        self.water_resistance = None
        self.has_chronograph = None

    def __str__(self):
        return (
            f"Watch(brand={self.brand}, "
            f"movement={self.movement}, "
            f"case_material={self.case_material}, "
            f"strap_type={self.strap_type}, "
            f"water_resistance={self.water_resistance}m, "
            f"has_chronograph={self.has_chronograph})"
        )


# ===== Builder Interface =====
class WatchBuilder(ABC):

    @abstractmethod
    def build_brand(self):
        pass

    @abstractmethod
    def build_movement(self):
        pass

    @abstractmethod
    def build_case(self):
        pass

    @abstractmethod
    def build_strap(self):
        pass

    @abstractmethod
    def build_water_resistance(self):
        pass

    @abstractmethod
    def build_chronograph(self):
        pass

    @abstractmethod
    def get_result(self):
        pass


# ===== Concrete Builder 1: Sport =====
class SportWatchBuilder(WatchBuilder):

    def __init__(self):
        self.watch = Watch()

    def build_brand(self):
        self.watch.brand = "SpeedMaster"

    def build_movement(self):
        self.watch.movement = "Quartz"

    def build_case(self):
        self.watch.case_material = "Titanium"

    def build_strap(self):
        self.watch.strap_type = "Rubber"

    def build_water_resistance(self):
        self.watch.water_resistance = 200

    def build_chronograph(self):
        self.watch.has_chronograph = True

    def get_result(self):
        return self.watch


# ===== Concrete Builder 2: Classic =====
class ClassicWatchBuilder(WatchBuilder):

    def __init__(self):
        self.watch = Watch()

    def build_brand(self):
        self.watch.brand = "Elegance"

    def build_movement(self):
        self.watch.movement = "Automatic"

    def build_case(self):
        self.watch.case_material = "Stainless Steel"

    def build_strap(self):
        self.watch.strap_type = "Leather"

    def build_water_resistance(self):
        self.watch.water_resistance = 50

    def build_chronograph(self):
        self.watch.has_chronograph = False

    def get_result(self):
        return self.watch


# ===== Director =====
class WatchDirector:

    def construct(self, builder: WatchBuilder):
        builder.build_brand()
        builder.build_movement()
        builder.build_case()
        builder.build_strap()
        builder.build_water_resistance()
        builder.build_chronograph()
        return builder.get_result()


# ===== Usage =====
if __name__ == "__main__":
    director = WatchDirector()

    sport_watch = director.construct(SportWatchBuilder())
    classic_watch = director.construct(ClassicWatchBuilder())

    print("Sport watch:", sport_watch)
    print("Classic watch:", classic_watch)
