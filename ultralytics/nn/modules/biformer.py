import torch
import torch.nn as nn
from .conv import Conv

class BiFormer(nn.Module):
    def __init__(self, c1, c2=None, n=1): # c1: input channels, c2: output channels
        super().__init__()
        # Handle case where only one channel argument is passed (like [1024])
        if c2 is None:
            c2 = c1
        self.conv = Conv(c1, c2, 3) # Một lớp Conv đệm
        # Đây là nơi chứa logic Bi-Level Routing Attention
        # Trong đồ án, cậu sẽ khai triển chi tiết lớp Attention ở đây
        self.routing_layer = nn.Sequential(
            nn.AdaptiveAvgPool2d(1),
            nn.Conv2d(c2, c2 // 4, 1),
            nn.ReLU(),
            nn.Conv2d(c2 // 4, c2, 1),
            nn.Sigmoid()
        )

    def forward(self, x):
        x = self.conv(x)
        return x * self.routing_layer(x)