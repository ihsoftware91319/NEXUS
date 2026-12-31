from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    width: int = 40
    height: int = 25
    obstacle_fraction: float = 0.12
    episodes: int = 250
    packets_per_episode: int = 8
    max_hops: int = 180
    learning_rate: float = 0.22
    discount: float = 0.92
    exploration_start: float = 0.06
    exploration_end: float = 0.01
    connection_add_probability: float = 0.025
    prune_threshold: float = -0.8
    max_degree: int = 8
    seed: int = 17

    @property
    def units(self) -> int:
        return self.width * self.height
