#!/usr/bin/env python3
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import torch
from torch import nn


IMAGE_SHAPE = (56, 56, 3)
ACTION_COUNT = 7


@dataclass(frozen=True)
class WorldArch:
    latent_dim: int = 64
    feature_dim: int = 4
    action_count: int = 7
    action_dim: int = 12
    mode_count: int = 9
    mode_dim: int = 12
    hidden_dim: int = 96
    rollout_steps: int = 96

    @classmethod
    def from_dict(cls, data: dict) -> "WorldArch":
        mode_count = int(data.get("mode_count", 0))
        if mode_count <= 0:
            mode_count = len(data.get("stochastic_modes", [])) + (1 if data.get("mean_mode") is not None else 0)
        return cls(
            latent_dim=int(data["latent_dim"]),
            feature_dim=int(data.get("feature_dim", 4)),
            action_count=int(data.get("action_count", 7)),
            action_dim=int(data.get("action_dim", 12)),
            mode_count=mode_count,
            mode_dim=int(data.get("mode_dim", 12)),
            hidden_dim=int(data.get("hidden_dim", 96)),
            rollout_steps=int(data.get("rollout_steps", 96)),
        )


class ContextEncoder(nn.Module):
    def __init__(self, arch: WorldArch) -> None:
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(arch.feature_dim, arch.hidden_dim),
            nn.ReLU(),
            nn.Linear(arch.hidden_dim, arch.hidden_dim),
            nn.ReLU(),
            nn.Linear(arch.hidden_dim, arch.latent_dim),
            nn.Tanh(),
        )

    def forward(self, features: torch.Tensor) -> torch.Tensor:
        return self.net(features.float())


class RecurrentTransition(nn.Module):
    def __init__(self, arch: WorldArch) -> None:
        super().__init__()
        self.action = nn.Embedding(arch.action_count, arch.action_dim)
        self.mode = nn.Embedding(arch.mode_count, arch.mode_dim)
        self.net = nn.Sequential(
            nn.Linear(arch.latent_dim + arch.action_dim + arch.mode_dim, arch.hidden_dim * 2),
            nn.ReLU(),
            nn.Linear(arch.hidden_dim * 2, arch.hidden_dim),
            nn.ReLU(),
            nn.Linear(arch.hidden_dim, arch.latent_dim),
        )

    def forward(self, latent: torch.Tensor, action: torch.Tensor, mode: torch.Tensor) -> torch.Tensor:
        action_emb = self.action(action.long())
        mode_emb = self.mode(mode.long())
        delta = self.net(torch.cat([latent.float(), action_emb, mode_emb], dim=-1))
        return torch.tanh(latent.float() + 0.45 * delta)


class ImageDecoder(nn.Module):
    def __init__(self, arch: WorldArch) -> None:
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(arch.latent_dim, arch.hidden_dim),
            nn.ReLU(),
            nn.Linear(arch.hidden_dim, arch.hidden_dim * 2),
            nn.ReLU(),
            nn.Linear(arch.hidden_dim * 2, 56 * 56 * 3),
            nn.Sigmoid(),
        )

    def forward(self, latent: torch.Tensor) -> torch.Tensor:
        return self.net(latent.float()).reshape(-1, 3, 56, 56)


class ScalarHead(nn.Module):
    def __init__(self, arch: WorldArch, output_activation: str | None = None) -> None:
        super().__init__()
        self.output_activation = output_activation
        self.net = nn.Sequential(
            nn.Linear(arch.latent_dim, arch.hidden_dim // 2),
            nn.ReLU(),
            nn.Linear(arch.hidden_dim // 2, 1),
        )

    def forward(self, latent: torch.Tensor) -> torch.Tensor:
        out = self.net(latent.float()).squeeze(-1)
        if self.output_activation == "sigmoid":
            return torch.sigmoid(out)
        return out


def modules_for_arch(arch: WorldArch) -> dict[str, nn.Module]:
    return {
        "encoder": ContextEncoder(arch),
        "rssm": RecurrentTransition(arch),
        "decoder": ImageDecoder(arch),
        "reward": ScalarHead(arch),
        "continue": ScalarHead(arch, output_activation="sigmoid"),
        "value": ScalarHead(arch),
    }


def load_modules(model_dir) -> dict[str, nn.Module]:
    checkpoints = {
        "encoder": torch.load(model_dir / "encoder.pt", map_location="cpu", weights_only=False),
        "rssm": torch.load(model_dir / "rssm.pt", map_location="cpu", weights_only=False),
        "decoder": torch.load(model_dir / "decoder.pt", map_location="cpu", weights_only=False),
        "reward": torch.load(model_dir / "reward_head.pt", map_location="cpu", weights_only=False),
        "continue": torch.load(model_dir / "continue_head.pt", map_location="cpu", weights_only=False),
        "value": torch.load(model_dir / "value_head.pt", map_location="cpu", weights_only=False),
    }
    arch = WorldArch.from_dict(checkpoints["rssm"]["arch"])
    modules = modules_for_arch(arch)
    for name, module in modules.items():
        module.load_state_dict(checkpoints[name]["state_dict"])
        module.eval()
    return modules


def tensor_frame(tensor: torch.Tensor) -> np.ndarray:
    bounded = torch.minimum(torch.maximum(tensor.detach().cpu(), torch.tensor(0.0)), torch.tensor(1.0))
    arr = bounded[0].permute(1, 2, 0).numpy()
    return np.rint(arr * 255.0).astype(np.uint8)


@dataclass(frozen=True)
class PolicyArch:
    tile_grid: tuple[int, int] = (7, 7)
    tile_size: int = 8
    tile_feature_dim: int = 16
    embedding_dim: int = 160
    hidden_dim: int = 192
    action_count: int = ACTION_COUNT
    auxiliary_outputs: int = 4

    @classmethod
    def from_dict(cls, data: dict) -> "PolicyArch":
        grid = data.get("tile_grid", [7, 7])
        return cls(
            tile_grid=(int(grid[0]), int(grid[1])),
            tile_size=int(data.get("tile_size", 8)),
            embedding_dim=int(data.get("embedding_dim", 160)),
            hidden_dim=int(data.get("hidden_dim", 192)),
            action_count=int(data.get("action_count", ACTION_COUNT)),
            auxiliary_outputs=int(data.get("auxiliary_outputs", 4)),
        )


class LockedRoomPolicy(nn.Module):
    def __init__(self, arch: PolicyArch = PolicyArch()) -> None:
        super().__init__()
        tile_pixels = arch.tile_size * arch.tile_size * 3
        tile_count = arch.tile_grid[0] * arch.tile_grid[1]
        self.arch = arch
        self.tile_encoder = nn.Sequential(
            nn.Linear(tile_pixels, 32),
            nn.ReLU(),
            nn.Linear(32, arch.tile_feature_dim),
            nn.ReLU(),
        )
        self.encoder = nn.Sequential(
            nn.Linear(tile_count * arch.tile_feature_dim, arch.embedding_dim),
            nn.ReLU(),
            nn.Linear(arch.embedding_dim, arch.embedding_dim),
            nn.ReLU(),
        )
        self.memory = nn.GRU(arch.embedding_dim + arch.action_count, arch.hidden_dim, batch_first=True)
        self.policy = nn.Linear(arch.hidden_dim, arch.action_count)
        self.value = nn.Linear(arch.hidden_dim, 1)
        self.auxiliary = nn.Linear(arch.hidden_dim, arch.auxiliary_outputs)

    def rgb_to_tiles(self, obs: torch.Tensor) -> torch.Tensor:
        grid_h, grid_w = self.arch.tile_grid
        tile = self.arch.tile_size
        batch_shape = obs.shape[:-3]
        flat = obs.float().reshape(-1, grid_h * tile, grid_w * tile, 3)
        tiles = flat.reshape(-1, grid_h, tile, grid_w, tile, 3).permute(0, 1, 3, 2, 4, 5)
        return tiles.reshape(*batch_shape, grid_h, grid_w, tile, tile, 3)

    def encode_tiles(self, tiles: torch.Tensor) -> torch.Tensor:
        batch, steps = tiles.shape[:2]
        grid_h, grid_w = self.arch.tile_grid
        tile = self.arch.tile_size
        patches = (tiles.float() / 255.0).reshape(batch * steps * grid_h * grid_w, tile * tile * 3)
        tile_features = self.tile_encoder(patches).reshape(batch, steps, grid_h * grid_w * self.arch.tile_feature_dim)
        return self.encoder(tile_features)

    def forward_tiles(
        self,
        tiles: torch.Tensor,
        previous_actions: torch.Tensor,
        hidden: torch.Tensor | None = None,
    ) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
        encoded = self.encode_tiles(tiles)
        memory_in = torch.cat([encoded, previous_actions.float()], dim=-1)
        memory, hidden = self.memory(memory_in, hidden)
        logits = self.policy(memory)
        value = self.value(memory).squeeze(-1)
        aux = self.auxiliary(memory)
        return logits, value, aux, hidden

    def forward(
        self,
        obs: torch.Tensor,
        previous_actions: torch.Tensor,
        hidden: torch.Tensor | None = None,
    ) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
        return self.forward_tiles(self.rgb_to_tiles(obs), previous_actions, hidden)


def load_policy(model_dir) -> LockedRoomPolicy:
    checkpoint = torch.load(model_dir / "policy.pt", map_location="cpu", weights_only=False)
    arch = PolicyArch.from_dict(checkpoint["architecture"])
    policy = LockedRoomPolicy(arch)
    policy.load_state_dict(checkpoint["state_dict"])
    policy.eval()
    return policy
