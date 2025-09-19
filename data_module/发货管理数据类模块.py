from data_module import *
from dataclasses import dataclass


@dataclass
class 发货管理数据类_新建发货单(As_dict):
    发货单号: str = "auto发货单_时间戳"
    本次发货无需关联仓库: str = "本次发货无需关联仓库"







