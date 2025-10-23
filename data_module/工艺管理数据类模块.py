from data_module import *
from dataclasses import dataclass


@dataclass
class 工艺管理数据类_订单信息(As_dict):
    订单单号: str = "auto_时间戳"
    订单类型: str = "零件"
    订单来源: str = "来源1"
    订单紧急度: str = ""
    设置工艺流程1: str = ""
    设置工艺流程2: str = ""
    设置工艺流程3: str = ""


@dataclass
class 工艺管理数据类_新建工艺单明细(As_dict):
    物料编码: str = "auto物料编码"
    产品名称: str = "auto产品名称"
    规格型号: str = "auto规格型号"
    批号: str = "auto批号"
    单位: str = "个"
    数量: str = "10"
    交货日期: str = "30"
    备注: str = "auto备注"
    后缀: int = ""


@dataclass
class 工艺管理数据类_新建备料明细(As_dict):
    交期: str = "30"
    材料编码: str = "auto材料编码"
    料号: str = "auto料号"
    材料名称: str = "auto材料名称"
    材料类别: str = "原材料"
    规格型号: str = "auto规格型号"
    单位: str = "个"
    数量: str = "10"
    后缀: int = ""

@dataclass
class 工艺管理数据类_新建备料明细_新(As_dict):
    长: str = "100"
    宽: str = "200"
    高: str = "300"
    单位: str = ""
    后缀: int = ""






