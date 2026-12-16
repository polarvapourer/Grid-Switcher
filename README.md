# Grid-Switcher

A toy that reduces line overload on a made-up 5-point power grid by switching
lines off, and compares trying every setting with a one-step-at-a-time shortcut.
It uses the direct-current approximation and is not suitable for real grids.

## Download

[Download Grid-Switcher.exe](https://github.com/polarvapourer/Grid-Switcher/releases/download/v1.0.0/Grid-Switcher.exe) · [View the latest release](https://github.com/polarvapourer/Grid-Switcher/releases/latest)

Needs Python 3 and no extra packages.

    python main.py          results for the example grid
    python experiment.py    how often the shortcut misses
    python pst.py           two phase-shifting transformer version
    python -m unittest -v   checks

Inspired by Google DeepMind's December 2026 work on grid congestion.
This project is independent of it.

## References

The Energy Grids Team (2026). Easing power grid congestion. [online] Google DeepMind. Available at: https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/

## License

MIT, see the [LICENSE](https://github.com/polarvapourer/Grid-Switcher/blob/main/LICENSE).
