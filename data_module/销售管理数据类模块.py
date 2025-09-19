from data_module import *
from dataclasses import dataclass


@dataclass
class 销售管理数据类_新建手工销售单(As_dict):
    销售订单号: str = "auto销售单号_时间戳"
    销售内容: str = "auto销售内容_时间戳"
    销售类型: str = ""
    客户名称: str = ""
    合同号: str = ""


@dataclass
class 销售管理数据类_明细(As_dict):
    交货日期: str = "30"
    客户物料编码: str = "auto_客户物料编码"
    客户物料名称: str = "auto_客户物料名称"
    客户规格型号: str = "auto_客户规格型号"
    订单数量: str = "100"
    后缀: int = ""








