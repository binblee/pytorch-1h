# pytorch-1h

main.ipynb: code from [https://sebastianraschka.com/teaching/pytorch-1h](https://sebastianraschka.com/teaching/pytorch-1h).

## Install

```bash
uv sync
```

## DDP

```bash
uv run torchrun --nproc_per_node=2 ddp-mps.py
```

## MPS Information

Check MPS GPU information on macOS:

```bash
uv run python mps_info.py
```