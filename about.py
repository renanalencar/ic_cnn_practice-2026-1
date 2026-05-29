import sys
import torch

print("Python executável:", sys.executable)
print("Python versão:", sys.version)
print("PyTorch versão:", torch.__version__)
print("PyTorch CUDA versão:", torch.version.cuda)
