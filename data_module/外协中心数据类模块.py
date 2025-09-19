from data_module import *
from dataclasses import dataclass


@dataclass
class 外协中心数据类_订单信息(As_dict):
    外协单号: str = "auto外协单_时间戳"
    设置紧急度: str = ""
    订单类型: str = ""


@dataclass
class 外协中心数据类_新建外协单明细(As_dict):
    物料编码: str = "auto物料编码"
    产品名称: str = "auto产品名称"
    规格型号: str = "auto规格型号"
    批号: str = "auto批号"
    单位: str = "个"
    数量: str = "10"
    交货日期: str = "30"
    备注: str = "auto备注"
    后缀: int = ""






